// Minimal Typst stylesheet for cv.md (parsed by @preview/cmarker).
#import "@preview/cmarker:0.1.8"

// --- Palette ---
#let ink = rgb("#111827")
#let body = rgb("#374151")
#let muted = rgb("#6b7280")
#let subtle = rgb("#9ca3af")
#let border = rgb("#d1d5db")
#let border-light = rgb("#e5e7eb")
#let link-color = rgb("#0369a1")
#let link-underline = rgb("#bae6fd")

// --- Page & typography ---
#set page(
  paper: "a4",
  margin: (top: 11mm, bottom: 14mm, left: 14mm, right: 14mm),
  footer: context align(right, text(7.5pt, fill: subtle)[
    Page #counter(page).display("1 of 1", both: true)
  ]),
  footer-descent: 4mm,
)
#set text(font: "Roboto", size: 9.2pt, fill: body, lang: "en")
#set par(leading: 0.68em, spacing: 0.8em)
#set list(tight: false, spacing: 8.2pt, marker: text(fill: muted)[•], body-indent: 6pt)
#show list: set block(below: 11.5pt)

// --- Styling rules for Markdown elements ---
// Render **bold** in Medium (500) rather than heavy Bold (700)
#show strong: it => text(weight: "medium", fill: ink, it.body)
#show link: it => text(fill: link-color, underline(stroke: 0.6pt + link-underline, offset: 2pt, it))

// ## Section Title
#let in-experience = state("in-experience", false)
#show heading.where(level: 2): it => {
  in-experience.update(it.body == [Professional Experience])
  block(sticky: true, above: 15pt, below: 8pt, width: 100%)[
    #stack(
      spacing: 4pt,
      text(10.2pt, weight: "bold", fill: body, tracking: 0.06em, upper(it.body)),
      line(length: 100%, stroke: 0.75pt + border),
    )
  ]
}

// Skills table: hide Markdown header row, crisp 2-column layout, keep intact
#set table(
  columns: (116pt, 1fr),
  stroke: none,
  inset: (x: 0pt, y: 3.5pt),
  column-gutter: 8pt,
  align: left + top,
)
#show table: it => {
  if it.children.len() > 0 and it.children.first().func() == table.header {
    block(breakable: false, above: 0pt, below: 4pt, table(..it.children.slice(1)))
  } else {
    it
  }
}

// Entry header: "### Role — Org" + "*Dates*" aligned left/right
#let entry-row(title, date) = context {
  let is-exp = in-experience.get()
  let role-size = if is-exp { 10.5pt } else { 9.6pt }
  let org-size = if is-exp { 9.5pt } else { 9.3pt }
  let below-gap = if is-exp { 8.5pt } else { 6.5pt }

  let parts = title.split(" — ")
  let heading = if parts.len() == 2 {
    [#text(role-size, weight: "bold", fill: ink, cmarker.render(parts.at(0)))#text(org-size, fill: muted)[ — #cmarker.render(parts.at(1))]]
  } else {
    text(role-size, weight: "bold", fill: ink, cmarker.render(title))
  }
  block(sticky: true, above: 0pt, below: below-gap, width: 100%, grid(
    columns: (1fr, auto),
    column-gutter: 10pt,
    align: (left + bottom, right + bottom),
    heading,
    text(8.8pt, fill: muted, date),
  ))
}

// --- Split cv.md into header, body, and GDPR footer on "---" ---
#let parts = read("cv.md").replace("\r\n", "\n").split("\n---\n")
#let header-lines = parts.at(0).split("\n").map(str.trim).filter(l => l != "")
#let body-md = parts.slice(1, -1).join("\n---\n")
#let gdpr = parts.at(-1).trim().trim(regex("[*_]"))

// --- Contact icons (inline monochrome SVGs, no external fonts required) ---
#let svg-icon(path, color: "#4b5563", height: 0.94em, baseline: 13%) = box(
  baseline: baseline,
  image(
    bytes("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='" + color + "'><path d='" + path + "'/></svg>"),
    height: height,
  ),
)
#let contact-icons = (
  phone: svg-icon("M6.62 10.79a15.053 15.053 0 0 0 6.59 6.59l2.2-2.2a1 1 0 0 1 1.01-.24c1.12.37 2.33.57 3.58.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1C10.61 21 3 13.39 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.46.57 3.58a1 1 0 0 1-.25 1.01l-2.2 2.2z"),
  email: svg-icon("M20 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4-8 5-8-5V6l8 5 8-5v2z"),
  github: svg-icon("M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"),
  linkedin: svg-icon("M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 0 1-2.063-2.065 2.064 2.064 0 1 1 2.063 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"),
  web: svg-icon("M11.99 2C6.47 2 2 6.48 2 12s4.47 10 9.99 10C17.52 22 22 17.52 22 12S17.52 2 11.99 2zm6.93 6h-2.95a15.65 15.65 0 0 0-1.38-3.56A8.03 8.03 0 0 1 18.92 8zM12 4.04c.83 1.2 1.48 2.53 1.91 3.96h-3.82c.43-1.43 1.08-2.76 1.91-3.96zM4.26 14C4.1 13.36 4 12.69 4 12s.1-1.36.26-2h3.38c-.08.66-.14 1.32-.14 2 0 .68.06 1.34.14 2H4.26zm.82 2h2.95c.32 1.25.78 2.45 1.38 3.56A7.987 7.987 0 0 1 5.08 16zm2.95-8H5.08a7.987 7.987 0 0 1 4.33-3.56A15.65 15.65 0 0 0 8.03 8zM12 19.96c-.83-1.2-1.48-2.53-1.91-3.96h3.82c-.43 1.43-1.08 2.76-1.91 3.96zM14.34 14H9.66c-.09-.66-.16-1.32-.16-2 0-.68.07-1.35.16-2h4.68c.09.65.16 1.32.16 2 0 .68-.07 1.34-.16 2zm.25 5.56c.6-1.11 1.06-2.31 1.38-3.56h2.95a8.03 8.03 0 0 1-4.33 3.56zM16.36 14c.08-.66.14-1.32.14-2 0-.68-.06-1.34-.14-2h3.38c.16.64.26 1.31.26 2s-.1 1.36-.26 2h-3.38z"),
)
#let contact-item(kind, label, href) = {
  let icon = contact-icons.at(kind, default: none)
  let body = if href != "" { link(href, label) } else { label }
  box[#if icon != none [#icon#h(2.5pt)]#body]
}

// --- Header (optionally prepend private contact details via --input) ---
#let phone = sys.inputs.at("phone", default: "").trim()
#let phone-uri = sys.inputs.at("phone_uri", default: "").trim()
#let email = sys.inputs.at("email", default: "").trim()
#let contact-parts = ()
#if phone != "" {
  let tel = if phone-uri != "" { "tel:" + phone-uri } else { "" }
  contact-parts.push("<contact kind=\"phone\" label=\"" + phone + "\" href=\"" + tel + "\" />")
}
#if email != "" {
  contact-parts.push("<contact kind=\"email\" label=\"" + email + "\" href=\"mailto:" + email + "\" />")
}
#contact-parts.push(header-lines.at(2))
#let contact-line = (
  contact-parts
    .join(" · ")
    .replace(
      regex("\\[github\\.com/([^\\]]+)\\]\\(([^)]+)\\)"),
      m => "<contact kind=\"github\" label=\"" + m.captures.at(0) + "\" href=\"" + m.captures.at(1) + "\" />",
    )
    .replace(
      regex("\\[linkedin\\.com/in/([^\\]]+)\\]\\(([^)]+)\\)"),
      m => "<contact kind=\"linkedin\" label=\"" + m.captures.at(0) + "\" href=\"" + m.captures.at(1) + "\" />",
    )
    .replace(
      regex("\\[([^\\]]+)\\]\\((https?://[^)]+)\\)"),
      m => "<contact kind=\"web\" label=\"" + m.captures.at(0) + "\" href=\"" + m.captures.at(1) + "\" />",
    )
)

#block(width: 100%, below: 12pt, align(center, stack(
  text(22pt, weight: "bold", fill: ink, tracking: -0.02em, header-lines.at(0).trim("# ")),
  14pt,
  {
    show strong: it => text(weight: "medium", fill: body, it.body)
    text(10pt, fill: muted, cmarker.render(header-lines.at(1)))
  },
  10pt,
  text(8.7pt, fill: muted, cmarker.render(
    contact-line,
    html: (contact: ("void", attrs => contact-item(attrs.kind, attrs.label, attrs.href))),
  )),
  9pt,
  line(length: 100%, stroke: 0.75pt + border),
)))

// --- Body (convert "### Title\n\n*Dates*" or "_Dates_" pairs into left/right entry rows) ---
#let body-md = body-md.replace(
  regex("(?m)^### (.+)\n+[*_]([^*_]+)[*_]$"),
  m => "<entry title=\"" + m.captures.at(0) + "\" date=\"" + m.captures.at(1) + "\" />",
)
#cmarker.render(
  body-md,
  html: (entry: ("void", attrs => entry-row(attrs.title, attrs.date))),
)

// --- GDPR footer pinned to the bottom of the last page (disable via --input gdpr=false) ---
#if sys.inputs.at("gdpr", default: "true") not in ("false", "0") {
  v(1fr)
  block(breakable: false, above: 10pt, width: 100%)[
    #stack(
      spacing: 4pt,
      line(length: 100%, stroke: 0.5pt + border-light),
      text(6.9pt, fill: subtle, gdpr),
    )
  ]
}
