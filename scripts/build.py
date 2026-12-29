#!/usr/bin/env python3
"""Build a Scratch .sb3 from the extracted project directory."""
from pathlib import Path
import json
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "project"
PROJECT_JSON = PROJECT / "project.json"
OUT = ROOT / "dist" / "HTML-CSS-Parser.sb3"

def main():
    if not PROJECT_JSON.is_file():
        raise SystemExit(f"Missing extracted Scratch project: {PROJECT_JSON}")
    project = json.loads(PROJECT_JSON.read_text(encoding="utf-8"))
    if not isinstance(project.get("targets"), list) or not project["targets"]:
        raise SystemExit("Invalid Scratch project: targets are missing")

    # Scratch costumes and sounds reference assets by md5ext. Ensure all are present.
    missing = []
    for target in project["targets"]:
        for item in target.get("costumes", []) + target.get("sounds", []):
            asset = item.get("md5ext")
            if asset and not (PROJECT / asset).is_file():
                missing.append(asset)
    if missing:
        raise SystemExit("Missing project assets: " + ", ".join(sorted(set(missing))))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUT, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(PROJECT.rglob("*")):
            if not path.is_file() or path.suffix.lower() == ".sb3":
                continue
            if path.name == "blank.txt":
                continue
            archive.write(path, path.relative_to(PROJECT).as_posix())

    with zipfile.ZipFile(OUT, "r") as built:
        bad = built.testzip()
        if bad:
            raise SystemExit(f"Built .sb3 failed ZIP validation at {bad}")
        if "project.json" not in built.namelist():
            raise SystemExit("Built archive does not have project.json at its root")
        packaged = json.loads(built.read("project.json"))
        if len(packaged.get("targets", [])) != len(project["targets"]):
            raise SystemExit("Packaged project target count changed unexpectedly")
    print(f"Built {OUT.relative_to(ROOT)} ({OUT.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
