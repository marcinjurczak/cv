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

// --- Header (optionally prepend private contact details via --input) ---
#let phone = sys.inputs.at("phone", default: "").trim()
#let phone-uri = sys.inputs.at("phone_uri", default: "").trim()
#let email = sys.inputs.at("email", default: "").trim()
#let contact-parts = ()
#if phone != "" {
  contact-parts.push(if phone-uri != "" { "[" + phone + "](tel:" + phone-uri + ")" } else { phone })
}
#if email != "" {
  contact-parts.push("[" + email + "](mailto:" + email + ")")
}
#contact-parts.push(header-lines.at(2))
#let contact-line = contact-parts.join(" · ")

#block(width: 100%, below: 12pt, align(center, stack(
  text(22pt, weight: "bold", fill: ink, tracking: -0.02em, header-lines.at(0).trim("# ")),
  14pt,
  {
    show strong: it => text(weight: "medium", fill: body, it.body)
    text(10pt, fill: muted, cmarker.render(header-lines.at(1)))
  },
  10pt,
  text(8.7pt, fill: muted, cmarker.render(contact-line)),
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
