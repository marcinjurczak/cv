<div align="center">

# Marcin Jurczak's CV

**Markdown CV compiled to A4 PDF with [Typst](https://typst.app/) and published on GitHub Pages at [cv.jurczak.site](https://cv.jurczak.site/).**

<p>
  <a href="https://cv.jurczak.site/"><img src="https://img.shields.io/badge/Live_CV-cv.jurczak.site-0369a1?style=flat-square&logo=readthedocs&logoColor=white" alt="View Live CV" /></a>
  <a href="https://github.com/marcinjurczak/cv/actions/workflows/build.yml"><img src="https://img.shields.io/github/actions/workflow/status/marcinjurczak/cv/build.yml?branch=main&style=flat-square&logo=githubactions&logoColor=white&label=Build%20%26%20Deploy" alt="Build and Deploy Status" /></a>
  <a href="https://typst.app/"><img src="https://img.shields.io/badge/Typeset_with-Typst-239DAD?style=flat-square&logo=typst&logoColor=white" alt="Typeset with Typst" /></a>
</p>

</div>

---

## Highlights

- **Pure Markdown Source:** [`cv.md`](cv.md) is standard GitHub-Flavored Markdown that renders cleanly on GitHub, Obsidian, and VS Code with zero LaTeX boilerplate.
- **Fast, Reproducible Typst Builds:** [`template.typ`](template.typ) parses `cv.md` directly via `@preview/cmarker` and compiles to a crisp A4 PDF using bundled Roboto fonts and inline SVG contact icons.
- **Dual Desktop PDF + Mobile Web Viewer:** [`scripts/render_site.py`](scripts/render_site.py) renders `cv.md` into the dark-TUI web wrapper ([`index.html`](index.html), matching `jurczak.live`) so desktop visitors get an embedded A4 PDF preview while mobile / LinkedIn in-app browsers get a fast, readable HTML CV with a one-click PDF download.
- **Privacy by Design:** Public commits contain only public links; local builds automatically inject phone and email from a gitignored `contact.env` file.
- **CI Guardrails:** Every PR compiles a redacted PDF with SHA-pinned GitHub Actions, enforces a strict **<= 2 page** limit (`make check-pages`), validates JS syntax, and verifies external links with `lychee`.
- **Zero-Touch Publishing:** Every push to `main` builds the redacted PDF + web viewer and publishes `_site/` to [cv.jurczak.site](https://cv.jurczak.site/) via GitHub Pages (no AWS S3 uploads required).

---

## How It Works

```mermaid
flowchart LR
    CV["cv.md (Single Source of Truth)"] --> T["template.typ (Typst + cmarker)"]
    CV --> R["scripts/render_site.py"]
    F["fonts/ (Roboto TTF)"] --> T
    E["contact.env (optional, gitignored)"] -. "local only" .-> T
    T --> PDF["Marcin_Jurczak.pdf (<= 2 pages CI gate)"]
    R --> HTML["_site/index.html (TUI PDF + Mobile Web Viewer)"]
    PDF -->|"make site (CI)"| GHP["GitHub Pages (cv.jurczak.site)"]
    HTML -->|"make site (CI)"| GHP
```

---

## Quick Start

### Prerequisites

Install [Typst](https://github.com/typst/typst#installation) (and `poppler-utils` for `make check-pages`):

```bash
# Arch Linux
sudo pacman -S typst poppler

# macOS (Homebrew)
brew install typst poppler
```

### Build Commands

```bash
# Build Marcin_Jurczak.pdf (uses local contact.env if present)
make

# Verify the PDF stays within 2 pages
make check-pages

# Live-rebuild the PDF whenever cv.md or template.typ changes
make watch
```

| Command | Description |
| :--- | :--- |
| `make` | Compiles `Marcin_Jurczak.pdf` with the GDPR clause and local `contact.env` (if present). |
| `make check-pages` | Compiles the PDF and fails if page count exceeds `MAX_PAGES` (default `2`). |
| `make watch` | Watches `cv.md` and `template.typ` and incrementally rebuilds on save. |
| `make site` | Builds the PDF and assembles `_site/` (`index.html`, PDF, `viewer.{css,js}`, `CNAME`, `.nojekyll`) for GitHub Pages. |
| `make GDPR=0` | Omits the GDPR footer clause (useful for international applications). |
| `make PUBLIC=1` | Ignores `contact.env` and produces a redacted public PDF matching CI output. |
| `make clean` | Removes generated `Marcin_Jurczak.pdf` and `_site/`. |

> [!TIP]
> You can combine flags. For example, `make PUBLIC=1 GDPR=0` builds a redacted PDF without the GDPR clause.

---

## Custom Domain Setup (`cv.jurczak.site` on GitHub Pages)

GitHub Pages serves `_site/` directly on `cv.jurczak.site` at `$0/month` (no S3 bucket needed):

1. In **Cloudflare DNS** (`jurczak.site` zone), add a `CNAME` record:
   - **Name:** `cv`
   - **Target:** `marcinjurczak.github.io`
   - **Proxy status:** **DNS only** (gray cloud) so GitHub Pages Let's Encrypt can provision and auto-renew TLS.
2. In **GitHub -> Settings -> Pages -> Custom domain**, enter `cv.jurczak.site`, wait for DNS verification, and confirm **Enforce HTTPS** is checked.

---

## Private Contact Details

To include your phone number and email in locally compiled PDFs without ever committing them to Git, copy [`contact.env.example`](contact.env.example) to `contact.env` (already gitignored) and fill in your values:

```bash
cp contact.env.example contact.env
```

```env
CV_PHONE=(+48) 000-000-000
CV_PHONE_URI=+48000000000
CV_EMAIL=you@example.com
```

> [!NOTE]
> When `contact.env` is absent (such as in GitHub Actions) or `PUBLIC=1` is passed, the PDF is compiled with only the public links listed in `cv.md`.

---

## Repository Structure

| Path | Purpose |
| :--- | :--- |
| [`cv.md`](cv.md) | Pure GitHub-Flavored Markdown CV (public links only; single source for PDF + web view). |
| [`bullets.md`](bullets.md) | Master library of active, variant, and extra bullets plus tailorable summaries. |
| [`template.typ`](template.typ) | Typst stylesheet that parses `cv.md` via `@preview/cmarker` and injects optional contact details. |
| [`scripts/render_site.py`](scripts/render_site.py) | Zero-dependency Markdown-to-HTML renderer syncing `cv.md` into the web viewer during `make site`. |
| [`index.html`](index.html), [`viewer.css`](viewer.css), [`viewer.js`](viewer.js) | Dark-TUI dual PDF viewer (desktop) + readable HTML CV (mobile / in-app browsers) with strict CSP. |
| [`CNAME`](CNAME) | GitHub Pages custom domain (`cv.jurczak.site`). |
| [`Makefile`](Makefile) | Build shortcuts (`all`/`pdf`, `check-pages`, `site`, `watch`, `clean`) and `GDPR` / `PUBLIC` toggles. |
| [`contact.env.example`](contact.env.example) | Template for gitignored local `contact.env` contact injection. |
| [`fonts/`](fonts/) | Bundled Roboto `.ttf` font family used for deterministic rendering. |
| [`.github/workflows/build.yml`](.github/workflows/build.yml) | SHA-pinned CI workflow enforcing <= 2 pages, link checks (`lychee`), PDF artifact upload, and GitHub Pages deploy. |

---

<details>
<summary><strong>Customization Notes</strong></summary>

- **Layout conventions in `cv.md`:** `template.typ` splits `cv.md` on `---` into three parts: the centered header block, the main CV body, and the GDPR clause pinned to the bottom of the final page.
- **Entry headers:** Any `### Heading` followed by `_Dates_` (or `*Dates*`) is automatically rendered as a left/right-aligned row.
- **Typography & colors:** Update the palette constants at the top of [`template.typ`](template.typ) or drop additional `.ttf` files into [`fonts/`](fonts/) and change `#set text(font: ...)`.

</details>
