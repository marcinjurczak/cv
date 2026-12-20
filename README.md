<div align="center">

# Marcin Jurczak — CV

**Single-source Markdown CV compiled directly to A4 PDF with [Typst](https://typst.app/) and published automatically via GitHub Pages.**

<p>
  <a href="https://marcinjurczak.github.io/cv/">
    <img src="https://img.shields.io/badge/View_Live_PDF-marcinjurczak.github.io%2Fcv-0369a1?style=for-the-badge&logo=readthedocs&logoColor=white" alt="View Live PDF" />
  </a>
  <a href="https://github.com/marcinjurczak/cv/actions/workflows/build.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/marcinjurczak/cv/build.yml?branch=main&style=for-the-badge&logo=githubactions&logoColor=white&label=Build%20%26%20Deploy" alt="Build and Deploy Status" />
  </a>
  <a href="https://typst.app/">
    <img src="https://img.shields.io/badge/Typeset_with-Typst-239DAD?style=for-the-badge&logo=typst&logoColor=white" alt="Typeset with Typst" />
  </a>
  <a href="cv.md">
    <img src="https://img.shields.io/badge/Source-Pure_Markdown-111827?style=for-the-badge&logo=markdown&logoColor=white" alt="Pure Markdown Source" />
  </a>
</p>

[View Live PDF](https://marcinjurczak.github.io/cv/) · [Read `cv.md`](cv.md) · [Portfolio (`jurczak.live`)](https://jurczak.live) · [LinkedIn](https://linkedin.com/in/marcin-jurczak)

</div>

---

## Highlights

- **Pure Markdown Source** — [`cv.md`](cv.md) is standard GitHub-Flavored Markdown that renders cleanly on GitHub, Obsidian, and VS Code with zero LaTeX boilerplate.
- **Fast, Reproducible Typst Builds** — [`template.typ`](template.typ) parses `cv.md` directly via `@preview/cmarker` and compiles to a crisp A4 PDF using bundled Roboto fonts and inline SVG contact icons.
- **Privacy by Design** — Public commits contain only public links; local builds automatically inject phone and email from a gitignored `contact.env` file.
- **Modular Bullet Library** — [`bullets.md`](bullets.md) keeps active, variant, and extra experience bullets plus tailorable summaries ready to swap per role.
- **Zero-Touch Publishing** — Every push to `main` builds a redacted PDF and publishes it to [marcinjurczak.github.io/cv](https://marcinjurczak.github.io/cv/) via GitHub Actions.

---

## How It Works

```mermaid
flowchart LR
    CV["cv.md (Pure Markdown)"] --> T["template.typ (Typst + cmarker)"]
    F["fonts/ (Roboto TTF)"] --> T
    E["contact.env (optional, gitignored)"] -. "local only" .-> T
    T --> PDF["Marcin_Jurczak.pdf"]
    PDF -->|"make site (CI)"| GHP["GitHub Pages"]
```

---

## Quick Start

### Prerequisites

Install [Typst](https://github.com/typst/typst#installation):

```bash
# Arch Linux
sudo pacman -S typst

# macOS (Homebrew)
brew install typst
```

### Build Commands

```bash
# Build Marcin_Jurczak.pdf (uses local contact.env if present)
make

# Live-rebuild the PDF whenever cv.md or template.typ changes
make watch
```

| Command | Description |
| :--- | :--- |
| `make` | Compiles `Marcin_Jurczak.pdf` with the GDPR clause and local `contact.env` (if present). |
| `make watch` | Watches `cv.md` and `template.typ` and incrementally rebuilds on save. |
| `make site` | Builds the PDF and assembles `_site/` (`index.html`, PDF, `.nojekyll`) for GitHub Pages. |
| `make GDPR=0` | Omits the GDPR footer clause (useful for international applications). |
| `make PUBLIC=1` | Ignores `contact.env` and produces a redacted public PDF matching CI output. |
| `make clean` | Removes generated `Marcin_Jurczak.pdf` and `_site/`. |

> [!TIP]
> You can combine flags — for example, `make PUBLIC=1 GDPR=0` builds a redacted PDF without the GDPR clause.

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
| [`cv.md`](cv.md) | Pure GitHub-Flavored Markdown CV (public links only). |
| [`bullets.md`](bullets.md) | Master library of active, variant, and extra bullets plus tailorable summaries. |
| [`template.typ`](template.typ) | Typst stylesheet that parses `cv.md` via `@preview/cmarker` and injects optional contact details. |
| [`Makefile`](Makefile) | Build shortcuts (`all`/`pdf`, `site`, `watch`, `clean`) and `GDPR` / `PUBLIC` toggles. |
| [`contact.env.example`](contact.env.example) | Template for gitignored local `contact.env` contact injection. |
| [`index.html`](index.html) | Minimal redirect to `Marcin_Jurczak.pdf` for GitHub Pages. |
| [`fonts/`](fonts/) | Bundled Roboto `.ttf` font family used for deterministic rendering. |
| [`.github/workflows/build.yml`](.github/workflows/build.yml) | CI workflow that builds the redacted PDF artifact and deploys to GitHub Pages on `main`. |

---

<details>
<summary><strong>Customization Notes</strong></summary>

- **Layout conventions in `cv.md`:** `template.typ` splits `cv.md` on `---` into three parts — the centered header block, the main CV body, and the GDPR clause pinned to the bottom of the final page.
- **Entry headers:** Any `### Role — Organization` heading followed by `_Dates_` (or `*Dates*`) is automatically rendered as a left/right-aligned row.
- **Typography & colors:** Update the palette constants at the top of [`template.typ`](template.typ) or drop additional `.ttf` files into [`fonts/`](fonts/) and change `#set text(font: ...)`.

</details>
