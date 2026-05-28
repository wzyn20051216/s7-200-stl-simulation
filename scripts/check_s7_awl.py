#!/usr/bin/env python3
"""Static checker for S7-200 AWL/STL coursework files."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


def read_text(path: Path) -> str:
    for enc in ("utf-8-sig", "gb18030", "mbcs"):
        try:
            return path.read_text(encoding=enc)
        except UnicodeDecodeError:
            continue
        except LookupError:
            continue
    return path.read_text(errors="replace")


def main() -> int:
    parser = argparse.ArgumentParser(description="Check S7-200 AWL/STL structure.")
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()

    failed = False
    for path in args.files:
        text = read_text(path)
        lines = text.splitlines()
        networks = []
        for line in lines:
            m = re.match(r"^\s*Network\s+(\d+)\s*$", line, re.I)
            if m:
                networks.append(int(m.group(1)))

        counts = {
            "EU": len(re.findall(r"(?m)^\s*EU\s*$", text)),
            "ED": len(re.findall(r"(?m)^\s*ED\s*$", text)),
            "LDW>=": len(re.findall(r"(?m)^\s*LDW>=", text)),
            "AW>=": len(re.findall(r"(?m)^\s*AW>=", text)),
            "stack": len(re.findall(r"(?m)^\s*(LPS|LRD|LPP)\s*$", text)),
            "/I": len(re.findall(r"(?m)^\s*/I\s+", text)),
            "*I": len(re.findall(r"(?m)^\s*\*I\s+", text)),
            "+I": len(re.findall(r"(?m)^\s*\+I\s+", text)),
            "-I": len(re.findall(r"(?m)^\s*-I\s+", text)),
        }

        missing = []
        duplicates = []
        if networks:
            expected = set(range(min(networks), max(networks) + 1))
            missing = sorted(expected - set(networks))
            duplicates = sorted({n for n in networks if networks.count(n) > 1})

        print(f"== {path} ==")
        print(f"networks: {len(networks)}", end="")
        if networks:
            print(f" first={networks[0]} last={networks[-1]}")
        else:
            print()
        for key, value in counts.items():
            print(f"{key}: {value}")
        if missing:
            failed = True
            print(f"WARNING missing networks: {missing}")
        if duplicates:
            failed = True
            print(f"WARNING duplicate networks: {duplicates}")
        if counts["AW>="] or counts["stack"]:
            print("NOTE: AW>= or stack instructions may be fragile in old Micro/WIN/Simulation.")
        print()

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
