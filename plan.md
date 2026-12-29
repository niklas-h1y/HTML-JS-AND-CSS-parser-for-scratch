# Development plan

This checklist tracks implementation in the standard Scratch 3 project. A checked item means the corresponding code or repository automation is present; it does not imply full in-runtime verification unless explicitly stated. The current rendering defects remain open.

## Repository and packaging
- [x] Keep the editable Scratch project extracted under `project/`.
- [x] Add a build script that packages the extracted project as an `.sb3`.
- [x] Validate project JSON, referenced assets, and ZIP integrity during packaging.
- [x] Add a GitHub Actions workflow to build and upload the packaged project.
- [x] Preserve the original `source.sb3` archive as a backup.
- [ ] Verify the latest packaged artifact in standard Scratch 3.

## Existing HTML parser and renderer
- [x] Accept HTML source through the Scratch ask/answer prompt.
- [x] Parse basic opening and closing tags into parallel Tags, Texts, Hrefs, and Attrs lists.
- [x] Render text using the project's letter costumes and Pen extension.
- [x] Render heading tags `h1`, `h2`, and `h3`.
- [x] Include basic inline formatting tags `b`, `i`, `u`, and `code`.
- [x] Include link handling for `a` elements and store their `href` values.
- [x] Include `br` and `hr` handling.
- [x] Include basic list-item marker handling for `li`.
- [ ] Fix duplicate text rendering (still reproduced in user-provided screenshots).
- [ ] Fix corrupted text around list-item boundaries (including stray characters).
- [ ] Fix horizontal wrapping, vertical spacing, and link overflow.
- [x] Add closing-tag stack-pop handling so closing elements restore the parent tag context (runtime verification pending).\n- [ ] Verify nested tags and mixed text nodes render in source order.
- [x] Change drag handling to redraw only after an actual drag; a simple green-flag tap no longer triggers an extra render. (Code change; runtime verification pending)\n- [ ] Verify parser and renderer behavior on touch devices in standard Scratch 3.

## CSS
- [x] Preserve raw opening-tag attributes in the Attrs list.
- [x] Add an initial inline color lookup for a limited set of named colors and common hex values.
- [ ] Parse only the CSS `color` declaration (avoid matching unrelated attribute text).
- [ ] Support arbitrary valid CSS hex colors.
- [ ] Verify inline text colors in standard Scratch 3.
- [ ] Implement inline `font-size`.
- [ ] Implement inline `font-weight: bold`.
- [ ] Implement inline `font-style: italic`.
- [ ] Implement reliable CSS inheritance and reset behavior between elements.
- [ ] Add broader CSS selector/rule support if feasible within Scratch constraints.

## JavaScript
- [ ] Define a safe JavaScript subset and execution model compatible with standard Scratch 3.
- [ ] Implement the agreed JavaScript subset after HTML and CSS are stable.
- [ ] Test JavaScript interactions and document unsupported language features.

## Final delivery
- [ ] Run cumulative HTML/CSS tests after each relevant change.
- [ ] Run cumulative HTML/CSS/JavaScript tests after JavaScript is implemented.
- [ ] Build and validate the final `.sb3` package.
- [ ] Commit and push the completed project directly to `main`.
