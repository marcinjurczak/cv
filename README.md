# CV

Pure Markdown CV (`cv.md`) compiled directly to A4 PDF with [Typst](https://typst.app/) and published to GitHub Pages at [marcinjurczak.github.io/cv](https://marcinjurczak.github.io/cv/) (with downloadable [PDF](https://marcinjurczak.github.io/cv/Marcin_Jurczak.pdf)).

## Files

- `cv.md` — Pure GitHub-Flavored Markdown CV (renders directly on GitHub, Obsidian, VS Code, etc., without personal phone/email).
- `bullets.md` — Master library of active, variant, and extra experience/project bullets (plus tailorable summaries) for swapping per job application.
- `template.typ` — Small Typst styling template that renders `cv.md` via `@preview/cmarker` and optionally injects contact details from `contact.env`.
- `scripts/build_html.py` — Zero-dependency Python script that renders `cv.md` into a responsive HTML page matching `template.typ` for GitHub Pages.
- `fonts/` — Bundled Roboto font family used by Typst and self-hosted on GitHub Pages.
- `Makefile` — Build shortcuts (`make`, `make html`, `make site`, `make watch`, `make clean`).

## Private Contact Details

To include your phone number and email in locally built PDFs without committing them to git, copy `contact.env.example` to `contact.env` (gitignored) and fill in your details:

```bash
cp contact.env.example contact.env
```

When `contact.env` is absent (e.g., on GitHub Actions) or `PUBLIC=1` is passed, the PDF and HTML site are compiled with only the public links in `cv.md`.

## Usage

Requires `typst` (`sudo pacman -S typst` on Arch, `brew install typst` on macOS) and `python3` for HTML generation:

```bash
make           # builds Marcin_Jurczak.pdf (with GDPR clause & local contact.env)
make html      # builds _site/index.html and copies bundled fonts
make site      # builds both PDF and complete _site/ directory for GitHub Pages
make GDPR=0    # builds without GDPR clause (for international roles)
make PUBLIC=1  # builds redacted output without contact.env values
make watch     # live-rebuilds PDF on edits to cv.md or template.typ
make clean     # removes generated PDF and _site/
```
