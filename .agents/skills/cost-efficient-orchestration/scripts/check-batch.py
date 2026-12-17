#!/usr/bin/env python3
"""Run an approved list of foreground exit-code checks. Emit one redacted receipt."""

import json
import subprocess
import sys
import time


def check(commands):
    if not (isinstance(commands, list) and commands and all(
        isinstance(argv, list) and argv and
        all(isinstance(arg, str) and "\0" not in arg for arg in argv) and argv[0]
        for argv in commands
    )):
        raise ValueError
    receipt = {"checks": len(commands), "passed": 0}
    for index, argv in enumerate(commands, 1):
        try:
            result = subprocess.run(argv, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                    stderr=subprocess.DEVNULL)
        except OSError:
            return dict(receipt, status="DECISION", check=index, reason="launch_failed")
        if result.returncode:
            return dict(receipt, status="REPAIR" if result.returncode > 0 else "DECISION",
                        check=index, returncode=result.returncode)
        receipt["passed"] += 1
    return dict(receipt, status="READY")


if __name__ == "__main__":
    start = time.monotonic()
    try:
        receipt = check(json.load(sys.stdin))
    except (ValueError, RecursionError):
        receipt = {"status": "DECISION", "reason": "invalid_checks"}
    receipt["elapsed_s"] = round(time.monotonic() - start, 3)
    print(json.dumps(receipt))
    sys.exit(0 if receipt["status"] == "READY" else 1)
