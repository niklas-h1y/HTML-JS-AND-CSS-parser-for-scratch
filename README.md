# HTML, CSS and JavaScript Parser for Scratch

A Scratch 3 project for parsing and rendering HTML, with CSS support being developed.

## Build

The editable Scratch project belongs at `project/source.sb3`. When that file is present, GitHub Actions validates the Scratch archive and publishes the resulting `.sb3` as a downloadable workflow artifact. If it is absent, the workflow emits a warning and skips the build rather than failing every push; no artifact is produced until the source project is added.

1. Open **Actions**.
2. Select **Build Scratch project**.
3. Download the `scratch-project` artifact from a successful run. GitHub packages workflow artifacts as ZIP downloads; the project inside remains an `.sb3` file.

## Compatibility requirements

- The project must import and run in standard Scratch 3.
- Scratch-compatible glitched blocks are allowed.
- Built-in Scratch extensions are allowed.
- TurboWarp-specific extensions and opcodes are not allowed.
- TurboWarp may be used as an optional faster runtime, but must not be required.

## Development

- `project/source.sb3`: editable Scratch project (must be added to enable build and artifact upload).
- `scripts/build.py`: validates and packages the project.
- `.github/workflows/build.yml`: builds on pushes to `main`.

The packaging step preserves the project archive and its assets. It does not itself implement CSS parsing or alter Scratch blocks.
