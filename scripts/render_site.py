#!/usr/bin/env python3
"""Render cv.md into the mobile/web fallback section of index.html (zero dependencies)."""

from __future__ import annotations

import html
import pathlib
import re
import sys


def render_inline(text: str) -> str:
    """Convert inline Markdown links, code, bold, and italic spans to safe HTML."""
    tokens: list[str] = []

    def stash(fragment: str) -> str:
        idx = len(tokens)
        tokens.append(fragment)
        return f"\x00TOK{idx}\x00"

    # Markdown links [label](url)
    def repl_link(match: re.Match[str]) -> str:
        label = html.escape(match.group(1))
        url = html.escape(match.group(2), quote=True)
        return stash(f'<a href="{url}" target="_blank" rel="noopener noreferrer">{label}</a>')

    text = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", repl_link, text)

    # Inline code `...`
    def repl_code(match: re.Match[str]) -> str:
        return stash(f"<code>{html.escape(match.group(1))}</code>")

    text = re.sub(r"`([^`]+)`", repl_code, text)

    escaped = html.escape(text)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"(?<!\w)_([^_]+)_(?!\w)", r"<em>\1</em>", escaped)

    for idx, fragment in enumerate(tokens):
        escaped = escaped.replace(f"\x00TOK{idx}\x00", fragment)
    return escaped


def markdown_to_html(md_text: str) -> str:
    """Convert the structured Markdown in cv.md to semantic HTML."""
    lines = md_text.splitlines()
    out: list[str] = []
    in_list = False
    in_table = False
    table_header_done = False

    def close_blocks() -> None:
        nonlocal in_list, in_table, table_header_done
        if in_list:
            out.append("</ul>")
            in_list = False
        if in_table:
            out.append("</tbody></table></div>")
            in_table = False
            table_header_done = False

    i = 0
    while i < len(lines):
        raw = lines[i]
        line = raw.strip()

        if not line:
            close_blocks()
            i += 1
            continue

        if line == "---":
            close_blocks()
            out.append("<hr />")
            i += 1
            continue

        if line.startswith("# "):
            close_blocks()
            out.append(f"<h1>{render_inline(line[2:].strip())}</h1>")
            i += 1
            continue

        if line.startswith("## "):
            close_blocks()
            out.append(f"<h2>{render_inline(line[3:].strip())}</h2>")
            i += 1
            continue

        if line.startswith("### "):
            close_blocks()
            heading = render_inline(line[4:].strip())
            # Pair entry heading with immediately following _Dates_ line if present
            date_html = ""
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines):
                nxt = lines[j].strip()
                if (nxt.startswith("_") and nxt.endswith("_")) or (nxt.startswith("*") and nxt.endswith("*") and not nxt.startswith("**")):
                    date_html = f'<span class="entry-meta">{render_inline(nxt[1:-1].strip())}</span>'
                    i = j
            if date_html:
                out.append(f'<div class="entry-head"><h3>{heading}</h3>{date_html}</div>')
            else:
                out.append(f"<h3>{heading}</h3>")
            i += 1
            continue

        if line.startswith("|") and line.endswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            # Separator row like | :--- | :--- |
            if all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                i += 1
                continue
            if not in_table:
                close_blocks()
                out.append('<div class="table-wrap"><table><thead><tr>')
                out.extend(f"<th>{render_inline(c)}</th>" for c in cells)
                out.append("</tr></thead><tbody>")
                in_table = True
                table_header_done = True
            else:
                out.append("<tr>")
                out.extend(f"<td>{render_inline(c)}</td>" for c in cells)
                out.append("</tr>")
            i += 1
            continue

        if line.startswith("- "):
            if in_table:
                close_blocks()
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{render_inline(line[2:].strip())}</li>")
            i += 1
            continue

        close_blocks()
        out.append(f"<p>{render_inline(line)}</p>")
        i += 1

    close_blocks()
    return "\n".join(out)


def main() -> int:
    if len(sys.argv) != 4:
        print("Usage: render_site.py <cv.md> <template.html> <out.html>", file=sys.stderr)
        return 2

    md_path = pathlib.Path(sys.argv[1])
    tpl_path = pathlib.Path(sys.argv[2])
    out_path = pathlib.Path(sys.argv[3])

    body_html = markdown_to_html(md_path.read_text(encoding="utf-8"))
    template = tpl_path.read_text(encoding="utf-8")
    placeholder = "<!-- CV_HTML_CONTENT -->"
    if placeholder not in template:
        print(f"ERROR: placeholder {placeholder} not found in {tpl_path}", file=sys.stderr)
        return 1

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(template.replace(placeholder, body_html, 1), encoding="utf-8")
    print(f"Rendered {out_path} from {md_path} ({len(body_html)} chars HTML)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
