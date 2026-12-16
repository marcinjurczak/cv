#!/usr/bin/env python3
"""Render cv.md into a standalone, responsive HTML page matching template.typ."""

from __future__ import annotations

import argparse
import html
import re
from pathlib import Path

# Inline monochrome SVG paths matching template.typ
CONTACT_ICON_PATHS: dict[str, str] = {
    "phone": (
        "M6.62 10.79a15.053 15.053 0 0 0 6.59 6.59l2.2-2.2a1 1 0 0 1 1.01-.24"
        "c1.12.37 2.33.57 3.58.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1"
        "C10.61 21 3 13.39 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1"
        "c0 1.25.2 2.46.57 3.58a1 1 0 0 1-.25 1.01l-2.2 2.2z"
    ),
    "email": (
        "M20 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16"
        "c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4-8 5-8-5V6l8 5 8-5v2z"
    ),
    "github": (
        "M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385"
        ".6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04"
        "-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7"
        "c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236"
        " 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605"
        "-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22"
        "-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23"
        ".96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405"
        " 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176"
        ".765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92"
        ".42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286"
        " 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297"
        "c0-6.627-5.373-12-12-12"
    ),
    "linkedin": (
        "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037"
        "-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046"
        "c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286z"
        "M5.337 7.433a2.062 2.062 0 0 1-2.063-2.065 2.064 2.064 0 1 1 2.063 2.065z"
        "m1.782 13.019H3.555V9h3.564v11.452z"
        "M22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24"
        "h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"
    ),
}

INLINE_PATTERN = re.compile(
    r"`(?P<code>[^`]+)`"
    r"|\[(?P<link_text>[^\]]+)\]\((?P<link_url>[^)]+)\)"
    r"|\*\*(?P<bold>.+?)\*\*"
    r"|\*(?P<em_star>[^*]+)\*"
    r"|(?<!\w)_(?P<em_under>[^_]+)_(?!\w)"
)


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def svg_icon(kind: str) -> str:
    path = CONTACT_ICON_PATHS.get(kind)
    if not path:
        return ""
    return (
        '<svg class="contact-icon" viewBox="0 0 24 24" aria-hidden="true">'
        f'<path d="{path}"/></svg>'
    )


def render_inline(text: str) -> str:
    """Convert inline Markdown (links, bold, italic, inline code) into safe HTML."""
    out: list[str] = []
    pos = 0
    for match in INLINE_PATTERN.finditer(text):
        if match.start() > pos:
            out.append(html.escape(text[pos : match.start()]))

        if match.group("code") is not None:
            out.append(f"<code>{html.escape(match.group('code'))}</code>")
        elif match.group("link_text") is not None:
            href = match.group("link_url").strip()
            label = render_inline(match.group("link_text"))
            attrs = ' target="_blank" rel="noopener noreferrer"' if href.startswith(("http://", "https://")) else ""
            out.append(f'<a href="{html.escape(href, quote=True)}"{attrs}>{label}</a>')
        elif match.group("bold") is not None:
            out.append(f"<strong>{render_inline(match.group('bold'))}</strong>")
        elif match.group("em_star") is not None:
            out.append(f"<em>{render_inline(match.group('em_star'))}</em>")
        elif match.group("em_under") is not None:
            out.append(f"<em>{render_inline(match.group('em_under'))}</em>")

        pos = match.end()

    if pos < len(text):
        out.append(html.escape(text[pos:]))

    return "".join(out)


def render_contact_item(kind: str, label: str, href: str) -> str:
    icon = svg_icon(kind)
    safe_label = html.escape(label)
    if href:
        attrs = ' target="_blank" rel="noopener noreferrer"' if href.startswith(("http://", "https://")) else ""
        body = f'<a href="{html.escape(href, quote=True)}"{attrs}>{safe_label}</a>'
    else:
        body = safe_label
    return f'<span class="contact-item">{icon}{body}</span>'


def render_contact_line(raw_line: str, phone: str, phone_uri: str, email: str) -> str:
    items: list[str] = []
    if phone:
        tel = f"tel:{phone_uri}" if phone_uri else ""
        items.append(render_contact_item("phone", phone, tel))
    if email:
        items.append(render_contact_item("email", email, f"mailto:{email}"))

    for part in (p.strip() for p in raw_line.split("·")):
        if not part:
            continue
        gh_match = re.fullmatch(r"\[github\.com/([^\]]+)\]\(([^)]+)\)", part)
        li_match = re.fullmatch(r"\[linkedin\.com/in/([^\]]+)\]\(([^)]+)\)", part)
        if gh_match:
            items.append(render_contact_item("github", gh_match.group(1), gh_match.group(2)))
        elif li_match:
            items.append(render_contact_item("linkedin", li_match.group(1), li_match.group(2)))
        else:
            items.append(f'<span class="contact-item">{render_inline(part)}</span>')

    sep = '<span class="contact-sep" aria-hidden="true">·</span>'
    return sep.join(items)


def parse_table_row(line: str) -> list[str]:
    stripped = line.strip().strip("|")
    return [cell.strip() for cell in stripped.split("|")]


def is_table_separator(line: str) -> bool:
    cells = parse_table_row(line)
    return bool(cells) and all(re.fullmatch(r":?-{2,}:?", c) for c in cells)


def render_entry_header(title: str, date: str) -> str:
    if " — " in title:
        role, org = title.split(" — ", 1)
        heading_html = (
            f'<span class="entry-role">{render_inline(role)}</span>'
            f'<span class="entry-org"> — {render_inline(org)}</span>'
        )
    else:
        heading_html = f'<span class="entry-role">{render_inline(title)}</span>'

    date_html = f'<span class="entry-date">{html.escape(date)}</span>' if date else ""
    return (
        '<div class="entry-header">'
        f'<h3 class="entry-title">{heading_html}</h3>'
        f"{date_html}"
        "</div>"
    )


def render_body(body_md: str) -> tuple[str, str]:
    """Render Markdown body into HTML sections and return (body_html, summary_text)."""
    lines = body_md.splitlines()
    sections_html: list[str] = []
    summary_text = ""

    current_section_slug: str | None = None
    current_section_title: str | None = None
    section_blocks: list[str] = []
    entry_open = False

    def close_entry() -> None:
        nonlocal entry_open
        if entry_open:
            section_blocks.append("</article>")
            entry_open = False

    def flush_section() -> None:
        nonlocal current_section_slug, current_section_title, section_blocks
        close_entry()
        if current_section_title is not None:
            slug = current_section_slug or slugify(current_section_title)
            sections_html.append(
                f'<section class="cv-section" id="{slug}">'
                f'<h2>{render_inline(current_section_title)}</h2>'
                f'{"".join(section_blocks)}'
                "</section>"
            )
        current_section_slug = None
        current_section_title = None
        section_blocks = []

    i = 0
    n = len(lines)
    while i < n:
        line = lines[i].rstrip()
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Section heading (## ...)
        if stripped.startswith("## "):
            flush_section()
            current_section_title = stripped[3:].strip()
            current_section_slug = slugify(current_section_title)
            i += 1
            continue

        # Entry heading (### ...) optionally followed by _Date_ or *Date*
        if stripped.startswith("### "):
            close_entry()
            title = stripped[4:].strip()
            date = ""
            j = i + 1
            while j < n and not lines[j].strip():
                j += 1
            if j < n:
                date_match = re.fullmatch(r"([*_])([^*_]+)\1", lines[j].strip())
                if date_match:
                    date = date_match.group(2).strip()
                    i = j + 1
                else:
                    i += 1
            else:
                i += 1
            section_blocks.append(f'<article class="entry">{render_entry_header(title, date)}')
            entry_open = True
            continue

        # Markdown table
        if stripped.startswith("|") and i + 1 < n and is_table_separator(lines[i + 1]):
            headers = parse_table_row(stripped)
            i += 2
            rows: list[list[str]] = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(parse_table_row(lines[i]))
                i += 1

            thead_cells = "".join(f"<th>{render_inline(h)}</th>" for h in headers)
            tbody_rows = []
            for row in rows:
                if len(row) >= 2:
                    tbody_rows.append(
                        f'<tr><th scope="row">{render_inline(row[0])}</th>'
                        f'<td>{render_inline(row[1])}</td></tr>'
                    )
                else:
                    cells = "".join(f"<td>{render_inline(c)}</td>" for c in row)
                    tbody_rows.append(f"<tr>{cells}</tr>")

            section_blocks.append(
                '<table class="skills-table">'
                f'<thead class="sr-only"><tr>{thead_cells}</tr></thead>'
                f'<tbody>{"".join(tbody_rows)}</tbody>'
                "</table>"
            )
            continue

        # Unordered list
        if stripped.startswith("- "):
            items: list[str] = []
            while i < n:
                s = lines[i].strip()
                if s.startswith("- "):
                    items.append(f"<li>{render_inline(s[2:].strip())}</li>")
                    i += 1
                elif not s:
                    # Peek ahead to see if list continues after blank line
                    k = i + 1
                    while k < n and not lines[k].strip():
                        k += 1
                    if k < n and lines[k].strip().startswith("- "):
                        i = k
                    else:
                        break
                else:
                    break
            section_blocks.append(f'<ul>{"".join(items)}</ul>')
            continue

        # Paragraph
        para_lines = [stripped]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if not nxt or nxt.startswith(("#", "- ", "|")):
                break
            para_lines.append(nxt)
            i += 1
        paragraph = " ".join(para_lines)
        if current_section_slug == "summary" and not summary_text:
            summary_text = paragraph
        section_blocks.append(f"<p>{render_inline(paragraph)}</p>")

    flush_section()
    return "\n      ".join(sections_html), summary_text


def build_html(
    cv_md: str,
    *,
    pdf_filename: str = "Marcin_Jurczak.pdf",
    repo_url: str = "https://github.com/marcinjurczak/cv",
    gdpr: bool = True,
    phone: str = "",
    phone_uri: str = "",
    email: str = "",
) -> str:
    parts = cv_md.replace("\r\n", "\n").split("\n---\n")
    if len(parts) < 2:
        raise ValueError("Expected cv.md to contain '---' section separators")

    header_lines = [line.strip() for line in parts[0].splitlines() if line.strip()]
    name = header_lines[0].lstrip("# ").strip()
    subtitle_md = header_lines[1] if len(header_lines) > 1 else ""
    contact_md = header_lines[2] if len(header_lines) > 2 else ""

    if len(parts) >= 3:
        body_md = "\n---\n".join(parts[1:-1])
        gdpr_text = parts[-1].strip().strip("*_")
    else:
        body_md = parts[1]
        gdpr_text = ""

    body_html, summary_text = render_body(body_md)
    contact_html = render_contact_line(contact_md, phone.strip(), phone_uri.strip(), email.strip())
    subtitle_plain = re.sub(r"[*_`]", "", subtitle_md)
    meta_desc = summary_text or f"{name} — {subtitle_plain}"

    initials = "".join(word[0] for word in name.split()[:2]).upper() or "CV"
    favicon_svg = (
        f"data:image/svg+xml,"
        f"%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
        f"%3Crect width='64' height='64' rx='12' fill='%23111827'/%3E"
        f"%3Ctext x='50%25' y='54%25' dominant-baseline='middle' text-anchor='middle' "
        f"font-family='system-ui,sans-serif' font-size='28' font-weight='700' fill='%23ffffff'%3E"
        f"{initials}%3C/text%3E%3C/svg%3E"
    )

    footer_html = ""
    if gdpr and gdpr_text:
        footer_html = (
            '\n      <footer class="cv-footer">'
            f"<p>{html.escape(gdpr_text)}</p>"
            "</footer>"
        )

    download_icon = (
        '<svg class="btn-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/>'
        '<polyline points="7 10 12 15 17 10"/>'
        '<line x1="12" y1="15" x2="12" y2="3"/></svg>'
    )
    doc_icon = (
        '<svg class="btn-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>'
        '<polyline points="14 2 14 8 20 8"/>'
        '<line x1="16" y1="13" x2="8" y2="13"/>'
        '<line x1="16" y1="17" x2="8" y2="17"/></svg>'
    )
    repo_icon = svg_icon("github")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(name)} — CV</title>
  <meta name="description" content="{html.escape(meta_desc, quote=True)}">
  <meta property="og:title" content="{html.escape(name)} — CV">
  <meta property="og:description" content="{html.escape(meta_desc, quote=True)}">
  <meta property="og:type" content="website">
  <link rel="icon" href="{favicon_svg}">
  <style>
    @font-face {{
      font-family: "Roboto";
      src: url("fonts/Roboto-Regular.ttf") format("truetype");
      font-weight: 400;
      font-style: normal;
      font-display: swap;
    }}
    @font-face {{
      font-family: "Roboto";
      src: url("fonts/Roboto-Italic.ttf") format("truetype");
      font-weight: 400;
      font-style: italic;
      font-display: swap;
    }}
    @font-face {{
      font-family: "Roboto";
      src: url("fonts/Roboto-Medium.ttf") format("truetype");
      font-weight: 500;
      font-style: normal;
      font-display: swap;
    }}
    @font-face {{
      font-family: "Roboto";
      src: url("fonts/Roboto-Bold.ttf") format("truetype");
      font-weight: 700;
      font-style: normal;
      font-display: swap;
    }}

    :root {{
      --ink: #111827;
      --body: #374151;
      --muted: #6b7280;
      --subtle: #9ca3af;
      --border: #d1d5db;
      --border-light: #e5e7eb;
      --link: #0369a1;
      --link-underline: #bae6fd;
      --page-bg: #f8fafc;
      --surface: #ffffff;
    }}

    *, *::before, *::after {{
      box-sizing: border-box;
    }}

    html {{
      -webkit-text-size-adjust: 100%;
    }}

    body {{
      margin: 0;
      padding: 24px 16px 48px;
      background: var(--page-bg);
      color: var(--body);
      font-family: "Roboto", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      font-size: 14.5px;
      line-height: 1.58;
      -webkit-font-smoothing: antialiased;
    }}

    .sr-only {{
      position: absolute;
      width: 1px;
      height: 1px;
      padding: 0;
      margin: -1px;
      overflow: hidden;
      clip: rect(0, 0, 0, 0);
      white-space: nowrap;
      border: 0;
    }}

    .toolbar {{
      max-width: 840px;
      margin: 0 auto 14px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
    }}

    .toolbar-source {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 13px;
      color: var(--muted);
      text-decoration: none;
    }}

    .toolbar-source:hover {{
      color: var(--ink);
    }}

    .toolbar-actions {{
      display: flex;
      align-items: center;
      gap: 8px;
      margin-left: auto;
    }}

    .btn {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 7px 13px;
      border-radius: 6px;
      font-size: 13px;
      font-weight: 500;
      line-height: 1.2;
      text-decoration: none;
      transition: background-color 0.15s ease, border-color 0.15s ease, color 0.15s ease;
    }}

    .btn-primary {{
      background: var(--ink);
      color: #ffffff;
      border: 1px solid var(--ink);
    }}

    .btn-primary:hover {{
      background: #1f2937;
      border-color: #1f2937;
    }}

    .btn-secondary {{
      background: var(--surface);
      color: var(--body);
      border: 1px solid var(--border);
    }}

    .btn-secondary:hover {{
      background: #f3f4f6;
      color: var(--ink);
    }}

    .btn-icon {{
      width: 14px;
      height: 14px;
      flex-shrink: 0;
    }}

    .sheet {{
      max-width: 840px;
      margin: 0 auto;
      background: var(--surface);
      border: 1px solid var(--border-light);
      border-radius: 8px;
      box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04), 0 8px 24px rgba(15, 23, 42, 0.04);
      padding: 44px 52px 40px;
    }}

    .sheet a {{
      color: var(--link);
      text-decoration: underline;
      text-decoration-color: var(--link-underline);
      text-decoration-thickness: 1px;
      text-underline-offset: 2.5px;
    }}

    .sheet a:hover {{
      text-decoration-color: var(--link);
    }}

    .sheet strong {{
      font-weight: 500;
      color: var(--ink);
    }}

    .sheet code {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 0.9em;
      background: #f3f4f6;
      padding: 1px 4px;
      border-radius: 3px;
    }}

    .cv-header {{
      text-align: center;
      padding-bottom: 16px;
      margin-bottom: 22px;
      border-bottom: 1px solid var(--border);
    }}

    .cv-header h1 {{
      margin: 0 0 6px;
      font-size: 31px;
      font-weight: 700;
      letter-spacing: -0.02em;
      line-height: 1.15;
      color: var(--ink);
    }}

    .cv-subtitle {{
      margin: 0 0 10px;
      font-size: 15px;
      color: var(--muted);
    }}

    .cv-subtitle strong {{
      font-weight: 500;
      color: var(--body);
    }}

    .cv-contacts {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: center;
      gap: 6px 10px;
      font-size: 13.5px;
      color: var(--muted);
    }}

    .contact-item {{
      display: inline-flex;
      align-items: center;
      gap: 5px;
    }}

    .contact-icon {{
      width: 14px;
      height: 14px;
      fill: #4b5563;
      flex-shrink: 0;
    }}

    .contact-sep {{
      color: var(--subtle);
    }}

    .cv-section {{
      margin-top: 24px;
    }}

    .cv-section:first-of-type {{
      margin-top: 0;
    }}

    .cv-section h2 {{
      margin: 0 0 12px;
      padding-bottom: 5px;
      font-size: 14px;
      font-weight: 700;
      letter-spacing: 0.07em;
      text-transform: uppercase;
      color: var(--body);
      border-bottom: 1px solid var(--border);
    }}

    .cv-section > p {{
      margin: 0;
    }}

    .entry {{
      margin-bottom: 18px;
    }}

    .entry:last-child {{
      margin-bottom: 0;
    }}

    .entry-header {{
      display: flex;
      align-items: baseline;
      justify-content: space-between;
      gap: 8px 16px;
      margin-bottom: 7px;
    }}

    .entry-title {{
      margin: 0;
      font-size: 14.5px;
      font-weight: 400;
      line-height: 1.35;
    }}

    #professional-experience .entry-title {{
      font-size: 15.5px;
    }}

    .entry-role {{
      font-weight: 700;
      color: var(--ink);
    }}

    .entry-org {{
      color: var(--muted);
      font-size: 14px;
    }}

    #professional-experience .entry-org {{
      font-size: 14.5px;
    }}

    .entry-date {{
      flex-shrink: 0;
      font-size: 13.2px;
      color: var(--muted);
      white-space: nowrap;
    }}

    .entry ul {{
      margin: 0;
      padding-left: 18px;
    }}

    .entry li {{
      margin-bottom: 7px;
      padding-left: 2px;
    }}

    .entry li:last-child {{
      margin-bottom: 0;
    }}

    .entry li::marker {{
      color: var(--muted);
    }}

    .skills-table {{
      width: 100%;
      border-collapse: collapse;
    }}

    .skills-table th,
    .skills-table td {{
      padding: 4.5px 0;
      text-align: left;
      vertical-align: top;
      font-weight: 400;
    }}

    .skills-table th {{
      width: 190px;
      padding-right: 16px;
    }}

    .cv-footer {{
      margin-top: 28px;
      padding-top: 12px;
      border-top: 1px solid var(--border-light);
    }}

    .cv-footer p {{
      margin: 0;
      font-size: 11.5px;
      line-height: 1.45;
      color: var(--subtle);
    }}

    @media (max-width: 640px) {{
      body {{
        padding: 12px 0 32px;
        background: var(--surface);
      }}

      .toolbar {{
        padding: 0 16px;
        margin-bottom: 8px;
      }}

      .sheet {{
        border: 0;
        border-top: 1px solid var(--border-light);
        border-radius: 0;
        box-shadow: none;
        padding: 24px 18px 28px;
      }}

      .cv-header h1 {{
        font-size: 26px;
      }}

      .entry-header {{
        flex-direction: column;
        gap: 2px;
      }}

      .entry-date {{
        white-space: normal;
      }}

      .skills-table,
      .skills-table tbody,
      .skills-table tr,
      .skills-table th,
      .skills-table td {{
        display: block;
        width: 100%;
      }}

      .skills-table tr {{
        margin-bottom: 8px;
      }}

      .skills-table th {{
        padding: 0 0 1px;
      }}

      .skills-table td {{
        padding: 0;
      }}
    }}

    @media print {{
      body {{
        padding: 0;
        background: #ffffff;
        font-size: 10pt;
      }}

      .toolbar {{
        display: none;
      }}

      .sheet {{
        max-width: none;
        border: 0;
        border-radius: 0;
        box-shadow: none;
        padding: 0;
      }}

      .sheet a {{
        text-decoration: none;
      }}
    }}
  </style>
</head>
<body>
  <nav class="toolbar" aria-label="CV actions">
    <a class="toolbar-source" href="{html.escape(repo_url, quote=True)}" target="_blank" rel="noopener noreferrer">
      {repo_icon}<span>marcinjurczak/cv</span>
    </a>
    <div class="toolbar-actions">
      <a class="btn btn-secondary" href="{html.escape(pdf_filename, quote=True)}">
        {doc_icon}<span>View PDF</span>
      </a>
      <a class="btn btn-primary" href="{html.escape(pdf_filename, quote=True)}" download="{html.escape(pdf_filename, quote=True)}">
        {download_icon}<span>Download PDF</span>
      </a>
    </div>
  </nav>

  <main class="sheet">
    <header class="cv-header">
      <h1>{html.escape(name)}</h1>
      <p class="cv-subtitle">{render_inline(subtitle_md)}</p>
      <div class="cv-contacts">{contact_html}</div>
    </header>

    <div class="cv-body">
      {body_html}{footer_html}
    </div>
  </main>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Render cv.md to a static HTML page.")
    parser.add_argument("--input", default="cv.md", type=Path, help="Input Markdown CV path")
    parser.add_argument("--output", default="_site/index.html", type=Path, help="Output HTML path")
    parser.add_argument("--pdf", default="Marcin_Jurczak.pdf", help="PDF filename linked from HTML")
    parser.add_argument("--gdpr", default="true", help="Include GDPR footer (true/false/1/0)")
    parser.add_argument("--phone", default="", help="Optional phone display string")
    parser.add_argument("--phone-uri", default="", help="Optional tel: URI value")
    parser.add_argument("--email", default="", help="Optional email address")
    args = parser.parse_args()

    include_gdpr = args.gdpr.strip().lower() not in {"false", "0", "no"}
    cv_md = args.input.read_text(encoding="utf-8")
    rendered = build_html(
        cv_md,
        pdf_filename=args.pdf,
        gdpr=include_gdpr,
        phone=args.phone,
        phone_uri=args.phone_uri,
        email=args.email,
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(rendered, encoding="utf-8")


if __name__ == "__main__":
    main()
