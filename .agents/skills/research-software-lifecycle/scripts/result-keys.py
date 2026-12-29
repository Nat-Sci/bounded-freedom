"""Find candidate field paths in one project-relative aggregate JSON object."""
import argparse
import hashlib
import json
from pathlib import Path

MAX_BYTES = 8 * 1024 * 1024
LIMIT = 12


def unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("ambiguous keys")
    return obj


def invalid_number(value):
    raise ValueError("nonstandard JSON number")


def locate(path, terms, digest):
    if path.is_absolute() or ".." in path.parts:
        raise ValueError
    source = path.resolve(strict=True)
    source.relative_to(Path.cwd())
    if source.suffix.lower() != ".json" or not source.is_file():
        raise ValueError
    with source.open("rb") as handle:
        raw = handle.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        return {"status": "too_large"}
    if digest is not None and hashlib.sha256(raw).hexdigest() != digest.lower():
        return {"status": "digest_mismatch"}
    obj = json.loads(raw, object_pairs_hook=unique_object, parse_constant=invalid_number)
    if not isinstance(obj, dict):
        raise ValueError
    terms = [s.strip().casefold() for s in terms]
    if not all(terms):
        raise ValueError
    paths = []

    def visit(node, prefix):
        for key, child in node.items():
            if len(paths) > LIMIT:
                return
            parts = prefix + [key]
            if all(any(term in part.casefold() for part in parts) for term in terms):
                paths.append(parts)
            elif isinstance(child, dict):
                visit(child, parts)

    visit(obj, [])
    return {"status": "candidates" if paths else "no_key_match",
            "paths": paths[:LIMIT], "truncated": len(paths) > LIMIT}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("terms", nargs="+")
    parser.add_argument("--sha256")
    args = parser.parse_args()
    try:
        result = locate(args.file, args.terms, args.sha256)
    except (OSError, ValueError, RuntimeError):
        result = {"status": "unverified"}
    print(json.dumps(result))
    raise SystemExit(0 if result["status"] == "candidates" else 1)
