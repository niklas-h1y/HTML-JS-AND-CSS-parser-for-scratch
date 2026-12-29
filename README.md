# HTML, CSS and JavaScript Parser for Scratch

A Scratch 3 project for parsing and rendering HTML. CSS support is being developed in stages.

## Build

The editable project is stored as extracted Scratch files in `project/`. GitHub Actions packages `project/project.json` and its referenced assets into a standard `.sb3` archive. The original `project/source.sb3` is retained as a backup and is not used for packaging.

1. Open **Actions**.
2. Select **Build Scratch project**.
3. Download the `scratch-project` artifact from a successful run. The downloaded artifact is a ZIP containing `HTML-CSS-Parser.sb3`.

## Compatibility requirements

- The project must import and run in standard Scratch 3.
- Scratch-compatible glitched blocks are allowed.
- Built-in Scratch extensions are allowed.
- TurboWarp-specific extensions and opcodes are not allowed.
- TurboWarp may be used as an optional faster runtime, but must not be required.

## Current development status

- Existing HTML parsing/rendering, links, and scrolling are retained.
- The parser now preserves raw HTML attribute strings in a parallel `Attrs` list, as groundwork for CSS declarations.
- CSS properties are **not yet applied by the renderer**. Inline style parsing and visual styling are the next implementation steps.
- JavaScript support has not been implemented.

## Development files

- `project/project.json`: editable Scratch block graph.
- `project/*.svg`: Scratch costume assets.
- `project/source.sb3`: original archive backup.
- `scripts/build.py`: validates assets and packages the extracted project.
- `.github/workflows/build.yml`: builds on pushes to `main`.
