// Curriculum vitae, generated from the website data. Build with _scripts/build_cv.sh.
//   _cv/cv.yml                      personal details, positions, education, grants, ...
//   _data/talks.yml                 talks and workshops
//   _cv/papers.json                 papers (written by _cv/papers.rb from the paper posts)
// Optional private details (email, phone, ...): typst ... --input private=_cv/private.yml

#let cv = yaml("/_cv/cv.yml")
#let talks = yaml("/_data/talks.yml")
#let papers = json("/_cv/papers.json")
#let private = if "private" in sys.inputs { yaml("/" + sys.inputs.private) } else { none }

#let accent = rgb("#1a4d8f")
#let muted = luma(90)

#set document(title: cv.name + " – CV", author: cv.name)
#set page(
  paper: "a4",
  margin: (x: 2cm, top: 2cm, bottom: 2.2cm),
  footer: context [
    #set text(8pt, fill: muted)
    #cv.name — Curriculum Vitae #h(1fr) #counter(page).display("1 / 1", both: true)
  ],
)
#set text(font: "Libertinus Serif", size: 10.5pt, lang: "en")
#set par(justify: true, leading: 0.6em)
#show link: set text(fill: accent)

// ---------------------------------------------------------------- helpers

// Minimal markdown: **bold**, *italic*, [text](url).
#let md(s) = {
  if s == none { return [] }
  let s = str(s)
  let re = regex("\[([^\]]+)\]\(([^)]+)\)|\*\*([^*]+)\*\*|\*([^*]+)\*")
  let out = []
  let pos = 0
  for m in s.matches(re) {
    out += s.slice(pos, m.start)
    let c = m.captures
    if c.at(0) != none { out += link(c.at(1), md(c.at(0))) }
    else if c.at(2) != none { out += strong(c.at(2)) }
    else { out += emph(c.at(3)) }
    pos = m.end
  }
  out + s.slice(pos)
}

#let section(title) = {
  v(1.1em, weak: true)
  block(below: 0.7em, sticky: true)[
    #text(12pt, weight: "bold", fill: accent, smallcaps(title))
    #v(-0.55em)
    #line(length: 100%, stroke: 0.6pt + accent)
  ]
}

// One dated entry: date in the left column, content on the right.
#let entry(date, body, width: 8.2em) = block(breakable: false, below: 0.75em,
  grid(columns: (width, 1fr), column-gutter: 0.8em,
    text(fill: muted, size: 9.5pt, date), { set par(justify: false); body }))

#let months = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")
#let parse(d) = { let p = str(d).split("-").map(int); (y: p.at(0), m: p.at(1), d: p.at(2)) }
#let talk-dates(t) = {
  let s = parse(t.start)
  let e = if t.at("end", default: none) != none { parse(t.end) } else { s }
  let mon(x) = months.at(x.m - 1)
  if e == s [#s.d #mon(s)]
  else if e.m == s.m [#s.d–#e.d #mon(s)]
  else [#s.d #mon(s) – #e.d #mon(e)]
}

// Dates in cv.yml: "YYYY-MM" or "YYYY". An entry has either date, or start and an
// optional end (ongoing: "since Mar 2026"). A repeated year is dropped: "Sep – Dec 2023".
#let ym(s) = {
  let p = str(s).split("-")
  (y: p.at(0), m: if p.len() > 1 { months.at(int(p.at(1)) - 1) } else { none })
}
#let fmt(d, year: true) = (d.m, if year { d.y }).filter(x => x != none).join(" ")
#let period(x) = {
  if "date" in x { return fmt(ym(x.date)) }
  let s = ym(x.start)
  let e = x.at("end", default: none)
  if e == none { return "since " + fmt(s) }
  let e = ym(e)
  let same = s.y == e.y and s.m != none
  fmt(s, year: not same) + " – " + fmt(e)
}

#let me = "W.M. Boon"
#let authors(a) = {
  let parts = str(a).split(me)
  parts.join(strong(me))
}

// ---------------------------------------------------------------- header

#align(center)[
  #text(24pt, weight: "bold", cv.name) \
  #v(0.3em)
  #text(fill: muted)[
    #cv.position, #cv.affiliation
    #if private != none [ · #private.address]
    \
    ORCiD #link("https://orcid.org/" + cv.orcid, cv.orcid) ·
    #link("https://" + cv.website, cv.website)
    #if private != none [ · #link("mailto:" + private.email, private.email) · #private.phone]
  ]
]

#section("Research interests")
#md(cv.research_interests)

#section("Work experience")
#for w in cv.work {
  entry(period(w), [
    #strong(w.role) \
    #if w.at("topic", default: none) != none [#emph(w.topic) \ ]
    #w.place
  ])
}

#section("Scientific recognition")
#for r in cv.recognition {
  entry(period(r), [#link(r.url, text(fill: black, strong(r.title))) \ #text(fill: muted, emph(r.citation))])
}

#section("Education")
#for e in cv.education {
  entry(period(e), [
    #strong(e.degree) \
    #e.place \
    #if e.at("major", default: none) != none [Major: #e.major \ ]
    Thesis: #link(e.thesis_url, emph(e.thesis)) \
    Supervisors: #e.supervisors
  ])
}

// ---------------------------------------------------------------- publications

#let journal = papers.filter(p => p.category == "papers")
#let proceedings = papers.filter(p => p.category == "proceedings")
#let preprints = papers.filter(p => p.category == "preprints")

#section("Scientific articles")
#block(breakable: false, grid(columns: (auto, 1fr), column-gutter: 1em, row-gutter: 0.5em,
  text(fill: muted)[Publications], [#journal.len() journal articles, #proceedings.len() conference proceedings, #preprints.len() preprints],
  ..cv.metrics.map(m => (link(m.url, m.name), m.text)).flatten(),
))

#let paper-list(title, list) = {
  if list.len() == 0 { return }
  v(0.4em)
  text(weight: "bold", title)
  v(0.2em)
  let n = list.len()
  for (i, p) in list.enumerate() {
    let year = p.date.slice(0, 4)
    let url = if p.doi != none { "https://doi.org/" + p.doi } else if p.arxiv != none { "https://arxiv.org/abs/" + str(p.arxiv) } else { none }
    let ttl = if url != none { link(url, p.title) } else { p.title }
    let venue = if p.journal != none { emph(p.journal) } else if p.arxiv != none [arXiv:#p.arxiv] else []
    block(breakable: false, below: 0.6em, grid(columns: (2.4em, 1fr), column-gutter: 0.5em,
      align(right, text(fill: muted, size: 9.5pt)[[#(n - i)]]),
      [#authors(p.authors). #ttl. #venue (#year).]))
  }
}
#paper-list("Journal articles", journal)
#paper-list("Conference proceedings", proceedings)
#paper-list("Preprints", preprints)

// ---------------------------------------------------------------- other sections

#section("Research grants")
#for g in cv.grants {
  let ttl = if g.at("url", default: none) != none { link(g.url, text(fill: black, strong(g.title))) } else { strong(g.title) }
  entry(period(g), [#ttl #for d in g.at("details", default: ()) [\ #md(d)]])
}

#section("Teaching and supervision")
#for t in cv.teaching { entry(period(t), md(t.text)) }

#let talk-entry(t) = entry(width: 6.8em, talk-dates(t), [
  #if t.at("title", default: none) != none [#t.title \ ]
  #emph(t.event), #t.location.
  #if t.at("type", default: none) != none [#strong(t.type).]
  #if t.at("inline_note", default: none) != none [#md(t.inline_note).]
  #for n in t.at("notes", default: ()) [\ #md(n).]
])

// Talks grouped by year (the list is newest first), with the year as a small heading.
#let talk-list(list) = {
  let year = none
  for t in list {
    let y = str(t.start).slice(0, 4)
    if y != year {
      year = y
      block(above: 0.9em, below: 0.5em, sticky: true, text(weight: "bold", y))
    }
    talk-entry(t)
  }
}

#section([Presentations at international conferences (#talks.conferences.len())])
#talk-list(talks.conferences)

#section([Workshop and seminar participation (#talks.workshops.len())])
#talk-list(talks.workshops)

#section("Mobility and collaborative visits")
#for v in cv.visits { entry(period(v), md(v.text)) }

#section("Scientific community")
#for c in cv.community [- #md(c)]

#section("Software")
#for s in cv.software {
  entry(s.label, s.items.map(md).join(linebreak()))
}

#section("Languages")
#grid(columns: (auto, 1fr), column-gutter: 1.5em, row-gutter: 0.6em,
  ..cv.languages.map(l => (l.language, md(l.level))).flatten())
