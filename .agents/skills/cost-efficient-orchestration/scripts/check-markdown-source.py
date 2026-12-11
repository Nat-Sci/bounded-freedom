#!/usr/bin/env python3
"""Report Markdown source anomalies without exposing content or claiming a render check."""

import json
import re
import sys
from collections import Counter
from pathlib import Path
from unicodedata import category


SPACE_ENTITY = re.compile(r"&(?:amp;)*(?:nbsp|#0*(?:32|160)|#x0*(?:20|a0));", re.IGNORECASE)
MAX_LOCATIONS = 12


def find_anomalies(source):
    findings = {}
    for number, line in enumerate(source.replace("\r\n", "\n").split("\n"), start=1):
        categories = Counter(category(character) for character in line)
        tabs = line.count("\t")
        counts = {
            "tab": tabs,
            "control_character": categories["Cc"] - tabs,
            "format_character": categories["Cf"],
            "space_entity": len(SPACE_ENTITY.findall(line)),
        }
        for kind, count in counts.items():
            if not count:
                continue
            entry = findings.setdefault(kind, {"count": 0, "lines": []})
            entry["count"] += count
            if len(entry["lines"]) < MAX_LOCATIONS:
                entry["lines"].append(number)
    return findings


def main():
    report = {"render_status": "unverified"}
    if len(sys.argv) != 2:
        print(json.dumps(dict(report, status="unavailable", reason="expected_one_file")))
        return 2
    try:
        source = Path(sys.argv[1]).read_bytes().decode("utf-8")
    except UnicodeError:
        print(json.dumps(dict(report, status="unavailable", reason="invalid_utf8")))
        return 2
    except OSError:
        print(json.dumps(dict(report, status="unavailable", reason="file_unreadable")))
        return 2

    findings = find_anomalies(source)
    print(json.dumps(dict(report, status="findings" if findings else "clean", findings=findings)))
    return int(bool(findings))


if __name__ == "__main__":
    sys.exit(main())
