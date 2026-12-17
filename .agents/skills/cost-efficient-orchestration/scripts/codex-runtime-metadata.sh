#!/bin/sh
# Read effective Codex thread metadata without exposing local paths or thread IDs.
set -eu

scope=chief
checkpoint=0
ack=

usage() {
  echo "usage: codex-runtime-metadata.sh [--checkpoint [ACK] | --children | --expect-pair MODEL/EFFORT]" >&2
  exit 2
}

valid_effort() {
  case "$1" in none|minimal|low|medium|high|xhigh|max|ultra|persistent) return 0 ;; *) return 1 ;; esac
}

if [ "$#" -ge 1 ] && [ "$1" = "--checkpoint" ]; then
  [ "$#" -le 2 ] || usage
  checkpoint=1
  ack=${2:-}
elif [ "$#" -eq 1 ] && [ "$1" = "--children" ]; then
  scope=children
elif [ "$#" -eq 2 ] && [ "$1" = "--expect-pair" ]; then
  scope=current-thread
  case "$2" in */*) ;; *) usage ;; esac
  expected_model=${2%%/*}
  expected_effort=${2#*/}
  case "$expected_model" in ''|*[!A-Za-z0-9._-]*) usage ;; esac
  valid_effort "$expected_effort" || usage
elif [ "$#" -ne 0 ]; then
  usage
fi

unknown() {
  pair_field=
  exit_status=0
  if [ "$checkpoint" = 1 ]; then
    pair_field=',"checkpoint":"unverified"'
    exit_status=1
  fi
  if [ "$scope" = current-thread ]; then
    pair_field=',"pair_check":"unknown"'
    exit_status=1
  fi
  printf '{"status":"unknown","scope":"%s","metadata_source":"runtime","policy_freshness":"unknown","policy_version":"unknown","policy_evidence":"unknown","reason":"%s"%s}\n' "$scope" "$1" "$pair_field"
  exit "$exit_status"
}

script_directory=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)
[ -r "$script_directory/policy-fingerprint.sh" ] || unknown "policy-helper-unavailable"
. "$script_directory/policy-fingerprint.sh"

thread_id=${CODEX_THREAD_ID:-${CODEX_SESSION_ID:-}}
case "$thread_id" in
  ''|*[!0-9A-Fa-f-]*) unknown "thread-id-unavailable" ;;
esac

if ! command -v sqlite3 >/dev/null 2>&1; then
  unknown "sqlite3-unavailable"
fi

if [ -n "${CODEX_HOME:-}" ]; then
  codex_state_root=$CODEX_HOME
elif [ -n "${HOME:-}" ]; then
  codex_state_root=$HOME/.codex
else
  unknown "codex-state-root-unavailable"
fi

# Pick exactly one highest numeric generation. Never fall back after a failed query.
state_selection=$(
  for candidate in "$codex_state_root"/state_*.sqlite; do
    [ -f "$candidate" ] || continue
    generation=${candidate##*/state_}
    generation=${generation%.sqlite}
    case "$generation" in (''|*[!0-9]*) continue ;; esac
    printf '%s|%s\n' "$generation" "$candidate"
  done | LC_ALL=C sort -t '|' -k1,1n | tail -n 1
)
[ -n "$state_selection" ] || unknown "thread-metadata-unavailable"
state_db=${state_selection#*|}
if [ "$scope" != "children" ]; then
  rows=$(sqlite3 -readonly -separator '|' "$state_db" \
    "SELECT model, reasoning_effort, created_at FROM threads WHERE id = '$thread_id' LIMIT 1;" \
    2>/dev/null) || rows=
else
  parent_rows=$(sqlite3 -readonly -separator '|' "$state_db" \
    "SELECT model, reasoning_effort, created_at FROM threads WHERE id = '$thread_id' LIMIT 1;" \
    2>/dev/null) || parent_rows=
  [ -n "$parent_rows" ] || unknown "thread-metadata-unavailable"
  rows=$(sqlite3 -readonly -separator '|' "$state_db" \
    "SELECT t.agent_role, t.model, t.reasoning_effort, e.status FROM thread_spawn_edges e JOIN threads t ON t.id = e.child_thread_id WHERE e.parent_thread_id = '$thread_id' ORDER BY t.created_at ASC;" \
    2>/dev/null) || rows=
fi
[ -n "$rows" ] || unknown "thread-metadata-unavailable"

if [ "$scope" != "children" ]; then
  model=${rows%%|*}
  remainder=${rows#*|}
  effort=${remainder%%|*}
  thread_created_at=${remainder#*|}
  case "$model" in ''|*[!A-Za-z0-9._-]*) unknown "invalid-model-metadata" ;; esac
  valid_effort "$effort" || unknown "invalid-effort-metadata"
  case "$thread_created_at" in ''|*[!0-9]*) unknown "invalid-task-start-metadata" ;; esac

  policy_freshness=unknown
  policy_version=unknown
  policy_evidence=unknown
  policy_state="$codex_state_root/bounded-freedom-policy.state"
  if [ -f "$policy_state" ] && [ ! -L "$policy_state" ] \
    && [ "$(sed -n '1p' "$policy_state")" = "# BoundedFreedom managed policy state" ] \
    && [ "$(grep -c '^schema_version=1$' "$policy_state")" -eq 1 ] \
    && [ "$(grep -Ec '^package_version=[0-9]+\.[0-9]+\.[0-9]+$' "$policy_state")" -eq 1 ] \
    && [ "$(grep -Ec '^policy_fingerprint=[0-9]+-[0-9]+$' "$policy_state")" -eq 1 ] \
    && [ "$(grep -Ec '^installed_at_epoch=[0-9]+$' "$policy_state")" -eq 1 ]; then
    policy_version=$(sed -n 's/^package_version=//p' "$policy_state")
    installed_fingerprint=$(sed -n 's/^policy_fingerprint=//p' "$policy_state")
    policy_installed_at=$(sed -n 's/^installed_at_epoch=//p' "$policy_state")
    script_repo_root=$(CDPATH= cd -- "$script_directory/../../../.." 2>/dev/null && pwd -P) || script_repo_root=
    source_version=
    if [ -n "$script_repo_root" ] && [ -f "$script_repo_root/VERSION" ]; then
      source_version=$(sed -n '1p' "$script_repo_root/VERSION")
    fi
    # Capture the entry before verifying the source. Never send changed or
    # unverified instructions, or edit the host's task/deployment metadata.
    entry= key=
    # At one-second resolution a tie cannot establish which event came first.
    if [ "$checkpoint" = 1 ] && [ "$thread_created_at" -le "$policy_installed_at" ]; then
      # An opaque replay guard for a caller's local acknowledgement, never
      # proof that Codex reloaded its instruction chain. Fail open to rereading.
      key=$(printf '%s\n' "$thread_id" "$thread_created_at" "$policy_installed_at" "$installed_fingerprint" |
        python3 -I -c 'import hashlib,sys; print(hashlib.sha256(sys.stdin.buffer.read()).hexdigest()[:24])' 2>/dev/null) || key=
      if [ -z "$key" ] || [ "$ack" != "$key" ]; then
        entry=$(cat "$script_repo_root/install/global-agents.md" "$script_directory/../SKILL.md" 2>/dev/null) || entry=
      fi
    fi
    source_fingerprint=
    if [ -n "$script_repo_root" ]; then
      source_fingerprint=$(compute_policy_fingerprint "$script_repo_root" 2>/dev/null) || source_fingerprint=
    fi
    policy_evidence=managed-install-marker+task-start
    if [ -z "$source_version" ] || [ -z "$source_fingerprint" ] \
      || [ "$policy_version" != "$source_version" ] \
      || [ "$installed_fingerprint" != "$source_fingerprint" ]; then
      policy_freshness=stale
      policy_evidence=managed-install-marker+source-mismatch
    elif [ "$thread_created_at" -gt "$policy_installed_at" ]; then
      policy_freshness=current
    else
      policy_freshness=stale
    fi
  fi

  pair_field=
  exit_status=0
  if [ "$scope" = chief ]; then
    case "$policy_freshness/$policy_evidence" in
      current/*) pair_field=',"checkpoint":"current"' ;;
      stale/managed-install-marker+task-start)
        if [ "$checkpoint" = 0 ]; then
          pair_field=',"checkpoint":"run --checkpoint at the next safe boundary"'
        elif [ -n "$key" ] && [ "$ack" = "$key" ]; then
          pair_field=',"checkpoint":"ack_matched"'
        elif [ -n "$entry" ]; then
          pair_field=',"checkpoint":"read_and_reconcile","checkpoint_key":"'"$key"'"'
        else
          pair_field=',"checkpoint":"unverified"'
          exit_status=1
        fi ;;
      *) pair_field=',"checkpoint":"unverified"'
         exit_status=$checkpoint ;;
    esac
  fi
  if [ "$scope" = current-thread ]; then
    if [ "$model" = "$expected_model" ] && [ "$effort" = "$expected_effort" ]; then
      pair_field=',"pair_check":"match"'
    else
      pair_field=',"pair_check":"mismatch"'
      exit_status=1
    fi
  fi
  printf '{"status":"observed","scope":"%s","model":"%s","reasoning_effort":"%s","metadata_source":"runtime","policy_freshness":"%s","policy_version":"%s","policy_evidence":"%s"%s}\n' "$scope" "$model" "$effort" "$policy_freshness" "$policy_version" "$policy_evidence" "$pair_field"
  if [ "$checkpoint" = 1 ] && [ "$exit_status" = 0 ] && [ -n "${entry:-}" ]; then
    printf '\n%s\n' "$entry"
  fi
  exit "$exit_status"
fi

printf '%s\n' "$rows" | while IFS='|' read -r role model effort lifecycle; do
  case "$role$model$lifecycle" in ''|*[!A-Za-z0-9._-]*) continue ;; esac
  valid_effort "$effort" || continue
  printf '{"status":"observed","scope":"child","role":"%s","model":"%s","reasoning_effort":"%s","lifecycle":"%s","metadata_source":"runtime"}\n' "$role" "$model" "$effort" "$lifecycle"
done
