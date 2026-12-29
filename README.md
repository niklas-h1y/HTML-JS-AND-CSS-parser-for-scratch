# HTML, CSS and JavaScript Parser for Scratch

Scratch 3 project, with TurboWarp as an optional faster runtime.

## Build

The original Scratch project is stored at `project/source.sb3`. GitHub Actions validates it and publishes a downloadable `.sb3` artifact on pushes to `main`.

1. Open **Actions**.
2. Select **Build Scratch project**.
3. Download the `scratch-project` artifact from the completed run.

## Compatibility

The project must remain importable in Scratch 3. TurboWarp-only opcodes are not used in the Scratch-compatible project. Warp-mode custom blocks are supported by Scratch 3 and TurboWarp.

## Development

- `project/source.sb3`: editable Scratch project.
- `scripts/build.py`: validates and packages the project.
- `.github/workflows/build.yml`: builds on pushes to `main`.

The build preserves the project archive and its assets; it does not compile JavaScript into the Scratch project.
