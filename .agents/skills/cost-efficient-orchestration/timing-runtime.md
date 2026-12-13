# Saved preview timings and live verification

Use [verify-timing-runtime.py](scripts/verify-timing-runtime.py) for paired per-run preview records with an independent, read-only project runtime checker. Other formats can use a project adapter inside the same execution.

Run from the Skill directory, substituting the project’s approved evidence, labels and checker. Put the checker and its arguments last.

```sh
python3 scripts/verify-timing-runtime.py \
  --source "$TIMINGS" --before "$BASELINE" --after "$CANDIDATE" \
  --metric cache_preview_s --repeats 2 --expected-build "$ACCEPTED_BUILD" \
  --probe python3 "$PROJECT_CHECKER"
```

- Record each variant as a JSON object with `variant`, `conversion_started: false` and `results`. Supply individual files, an array or a `baseline` / `candidate` object. Repeat `--source` for approved locations. Exact labels select the pair. Conflicting copies fail closed.
- Each result needs a unique `alias`, counts for `visits`, `series`, `files` and a `runs` list. Pass 0 is cold. Passes 1 through the requested repeat count are measured. Each run carries integer `pass`, positive seconds in the selected `*_s` field, stable `semantic` and `cache_id` comparison keys, and counts for `selected_series` and `selected_files`. Use anonymized keys that preserve equality. Preserve the original per-run evidence in an approved ignored file before closing the measurement milestone.
- On replay, pass the previously accepted `timing.source_sha256` as `--source-sha256` before `--probe`. The digest covers the selected baseline and candidate records in that order. Reusing a label with different records leaves timing unresolved.
- Bind the expected live build from its accepted artifact independently of the timing labels. Select the approved probe directly, never from the timing records or a historical command. It has 30 seconds to query the service and print one JSON object with `read_only: true`, `observed_build` and a `checks` object. The checks must include `artifacts` and `process`, and all checks must be true. The caller is responsible for the checker's read-only permissions.
- Accept one JSON result. `READY` (exit 0) includes the canonical pair digest, samples in baseline order, pooled means and speedup, and a separate live verdict. The historical ratio describes only the measured operation and versions. `REPAIR` (exit 1) preserves independent results and names the gaps. Exit 2 indicates an invalid invocation. Keep the receipt local and pass only the required findings to Chief.
