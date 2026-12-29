#!/usr/bin/env python3
"""Validate and package the Scratch project without altering its contents."""
from pathlib import Path
import json
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "project" / "source.sb3"
OUT = ROOT / "dist" / "HTML-CSS-Parser.sb3"

def main():
    if not SOURCE.is_file():
        raise SystemExit(f"Missing source project: {SOURCE}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(SOURCE, "r") as src:
        bad = src.testzip()
        if bad:
            raise SystemExit(f"Corrupt archive member: {bad}")
        if "project.json" not in src.namelist():
            raise SystemExit("Not a Scratch 3 project: project.json is missing")
        project = json.loads(src.read("project.json"))
        if project.get("targets") is None:
            raise SystemExit("Invalid Scratch project: targets are missing")
    OUT.write_bytes(SOURCE.read_bytes())
    with zipfile.ZipFile(OUT, "r") as built:
        if built.testzip():
            raise SystemExit("Built .sb3 failed ZIP validation")
    print(f"Built {OUT.relative_to(ROOT)} ({OUT.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
