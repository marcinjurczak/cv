# Markdown CV

Pure Markdown CV (`cv.md`) compiled directly to A4 PDF with [Typst](https://typst.app/).

## Files

- `cv.md` — Pure GitHub-Flavored Markdown CV (renders directly on GitHub, Obsidian, VS Code, etc.).
- `bullets.md` — Master library of active, variant, and extra experience/project bullets (plus tailorable summaries) for swapping per job application.
- `template.typ` — Small Typst styling template that renders `cv.md` via `@preview/cmarker`.
- `Makefile` — Build shortcuts (`make`, `make watch`, `make clean`).

## Usage

Requires `typst` (`sudo pacman -S typst` on Arch, `brew install typst` on macOS):

```bash
make -C markdown         # builds markdown/Marcin_Jurczak.pdf (with GDPR clause)
make -C markdown GDPR=0  # builds PDF without GDPR clause (for international roles)
make -C markdown watch   # live-rebuilds PDF on edits to cv.md or template.typ
make -C markdown clean   # removes generated PDF
```
