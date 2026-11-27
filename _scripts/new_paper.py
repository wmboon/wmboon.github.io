#!/usr/bin/env python3
"""Create or update a paper post from a DOI or arXiv identifier.

Usage (run from the website root):

  New journal article or proceedings paper, from its DOI:
      python3 _scripts/new_paper.py 10.1016/j.cma.2025.118484 --slug StokesHCurlNoSlip

  New preprint, from its arXiv identifier:
      python3 _scripts/new_paper.py 2508.02861 --slug StokesHCurlNoSlip

  Promote an existing preprint once it is published:
      python3 _scripts/new_paper.py 10.1016/j.cma.2025.118484 --promote StokesHCurlSlip

Options:
  --slug NAME        file name (without date); default: derived from the title
  --title TEXT       short title for cards and headings; default: the full title
  --proceedings      put a DOI paper in proceedings/ instead of papers/
  --dry-run          print the post instead of writing it

Metadata comes from Crossref (DOI) and arXiv. For a DOI, the matching arXiv preprint
is looked up by title. Open access is checked with Unpaywall when the environment
variable UNPAYWALL_EMAIL is set (Unpaywall asks for a contact email); otherwise
open_access is set to false and marked for you to check.

Always check the result: titles are converted to sentence case, and names that should
keep capitals may need fixing.
"""

import argparse
import datetime
import html
import json
import os
import re
import sys
import urllib.parse
import urllib.request

USER_AGENT = "personal-website-script"

# Words that keep their capital letter when converting titles to sentence case.
PROPER = {
    "stokes", "darcy", "biot", "biot's", "cosserat", "hodge", "laplacian", "čech", "rham",
    "richards'", "poincaré", "sobolev", "navier", "robin", "lagrange", "raviart", "thomas",
    "nitsche", "nitsche's", "brezzi", "douglas", "marini", "crouzeix", "hiptmair", "xu",
    "arnold", "falk", "winther", "newton", "picard", "dirichlet", "neumann", "galerkin",
}
KEEP = {"OPM Flow", "de Rham", "H(curl)", "H(div)"}


def get(url, accept=None):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, **({"Accept": accept} if accept else {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode()


def initials(given, family):
    parts = re.split(r"[\s.]+", given.strip())
    init = "".join(p[0] + "." for p in parts if p)
    # keep hyphenated first names like "Jan-Martin" as "J.-M."
    if "-" in given:
        init = ".-".join(p[0] for p in re.split(r"-", given.replace(".", "").strip()) if p) + "."
    return f"{init} {family}".strip()


def sentence_case(title):
    words, out = title.split(" "), []
    for i, w in enumerate(words):
        def fix(part, first):
            core = re.sub(r"[^\wČčéà']", "", part)
            if not core:
                return part
            if (core.isupper() and len(core) > 1) or re.search(r"[a-z][A-Z]", core):
                return part  # acronyms (TPSA, MPFA) and words like ArXiv
            if core.lower() in PROPER:
                return part[0].upper() + part[1:]
            low = part.lower()
            return low[0].upper() + low[1:] if first else low
        pieces = re.split(r"([-–/])", w)
        first = i == 0
        res = []
        for p in pieces:
            if p in "-–/":
                res.append(p)
            else:
                res.append(fix(p, first))
                first = False
        out.append("".join(res))
    s = " ".join(out)
    for k in KEEP:
        s = re.sub(re.escape(k), k, s, flags=re.I)
    return s


def clean(text):
    text = re.sub(r"<[^>]+>", "", text or "")
    text = html.unescape(text).replace("‐", "-").replace("--", "–")
    return " ".join(text.split())


def crossref(doi):
    m = json.loads(get("https://api.crossref.org/works/" + urllib.parse.quote(doi)))["message"]
    authors = ", ".join(initials(a.get("given", ""), a.get("family", "")) for a in m.get("author", []))
    venue = clean((m.get("container-title") or [""])[0])
    vol, issue = m.get("volume"), m.get("issue")
    pages = m.get("page") or m.get("article-number")
    journal = venue
    if vol:
        journal += f" {vol}" + (f"({issue})" if issue else "")
    if pages:
        journal += f", {pages}"
    date = (m.get("published-print") or m.get("published-online") or m.get("issued"))["date-parts"][0]
    date = datetime.date(date[0], (date + [1, 1])[1], (date + [1, 1, 1])[2])
    return {
        "full_title": clean(m["title"][0]),
        "authors": authors,
        "journal": journal,
        "date": date,
        "abstract": clean(m.get("abstract", "")),
        "proceedings": m.get("type") in ("proceedings-article", "book-chapter"),
    }


def arxiv_entry(query):
    x = get("http://export.arxiv.org/api/query?" + query)
    entries = x.split("<entry>")[1:]
    if not entries:
        return None
    e = entries[0]
    field = lambda tag: html.unescape(re.search(rf"<{tag}>(.*?)</{tag}>", e, re.S).group(1))
    names = re.findall(r"<name>(.*?)</name>", e)
    authors = []
    for n in names:
        parts = html.unescape(n).split()
        authors.append(initials(" ".join(parts[:-1]), parts[-1]))
    return {
        "arxiv": re.search(r"abs/([\w.]+?)(v\d+)?$", field("id")).group(1),
        "full_title": clean(field("title")),
        "authors": ", ".join(authors),
        "date": datetime.date.fromisoformat(field("published")[:10]),
        "abstract": clean(field("summary")),
    }


def arxiv_by_title(title):
    q = urllib.parse.quote('ti:"%s"' % re.sub(r"[^\w\s-]", " ", title))
    e = arxiv_entry(f"search_query={q}&max_results=1")
    norm = lambda s: re.sub(r"\W", "", s.lower())
    return e if e and norm(e["full_title"]) == norm(title) else None


def open_access(doi):
    email = os.environ.get("UNPAYWALL_EMAIL")
    if not email:
        return None
    try:
        d = json.loads(get(f"https://api.unpaywall.org/v2/{urllib.parse.quote(doi)}?email={urllib.parse.quote(email)}"))
        loc = d.get("best_oa_location") or {}
        # only count the publisher's own version, not a preprint copy
        return bool(d.get("is_oa")) and loc.get("host_type") == "publisher"
    except Exception:
        return None


def q(s):
    return json.dumps(s, ensure_ascii=False)


def first_sentence(text):
    return re.split(r"(?<=[.!?])\s+(?=[A-Z])", text)[0] if text else ""


def slugify(title):
    words = re.findall(r"[A-Za-z0-9]+", title)[:4]
    return "_".join(words) or "paper"


def front_matter(meta):
    lines = ["---", f"title: {q(meta['title'])}", f"full_title: {q(meta['full_title'])}",
             "header:", "  overlay_image:   # optional: /assets/images/papers/<image> (banner and card image; default card: pygeon.png)",
             f"excerpt: {q(meta['excerpt'])}", f"authors: {meta['authors']}"]
    if meta.get("journal"):
        lines.append(f"journal: {q(meta['journal'])}")
    lines.append("tags:")
    for t in meta.get("tags", []):
        lines.append(f"  - {t}")
    if meta.get("doi"):
        lines.append(f"doi: {meta['doi']}")
    if meta.get("arxiv"):
        lines.append(f"arxiv: {q(meta['arxiv'])}")
    if meta.get("doi"):
        oa = meta.get("open_access")
        lines.append(f"open_access: {'true' if oa else 'false'}" + ("" if oa is not None else "  # TODO: check"))
    lines.append("---")
    return "\n".join(lines) + "\n"


def body(meta):
    abstract = meta.get("abstract") or "(no abstract found)"
    return f"""
<!-- TODO: write the summary. Abstract, for reference:
{abstract}
-->

TODO: lead paragraph.

**Contributions**
- TODO
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("identifier", help="DOI (10.xxxx/...) or arXiv identifier (2508.02861)")
    ap.add_argument("--slug")
    ap.add_argument("--title")
    ap.add_argument("--proceedings", action="store_true")
    ap.add_argument("--promote", metavar="PREPRINT_SLUG")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    ident = re.sub(r"^https?://(dx\.)?doi\.org/|^https?://arxiv\.org/abs/|^arXiv:", "", a.identifier.strip())
    is_doi = ident.startswith("10.")

    if a.promote:
        return promote(a, ident)

    if is_doi:
        meta = crossref(ident)
        meta["doi"] = ident
        ax = arxiv_by_title(meta["full_title"])
        if ax:
            meta["arxiv"] = ax["arxiv"]
            meta["abstract"] = meta["abstract"] or ax["abstract"]
        meta["open_access"] = open_access(ident)
        folder = "proceedings" if (a.proceedings or meta["proceedings"]) else "papers"
    else:
        meta = arxiv_entry("id_list=" + ident)
        if not meta:
            sys.exit(f"arXiv identifier {ident} not found")
        folder = "preprints"

    meta["full_title"] = sentence_case(meta["full_title"])
    meta["title"] = a.title or meta["full_title"]
    meta["excerpt"] = first_sentence(meta.get("abstract", ""))
    slug = a.slug or slugify(meta["full_title"])
    path = f"{folder}/_posts/{meta['date'].isoformat()}-{slug}.md"
    write(path, front_matter(meta) + body(meta), a.dry_run)


def promote(a, doi):
    import glob
    matches = glob.glob(f"preprints/_posts/*-{a.promote}.md")
    if not matches:
        sys.exit(f"No preprint with slug {a.promote} in preprints/_posts/")
    old = matches[0]
    text = open(old).read()
    fm, rest = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S).groups()
    meta = crossref(doi)
    oa = open_access(doi)

    def setfield(fm, key, value):
        line = f"{key}: {value}"
        if re.search(rf"^{key}:.*$", fm, re.M):
            return re.sub(rf"^{key}:.*$", lambda _: line, fm, count=1, flags=re.M)
        return fm + "\n" + line

    fm = setfield(fm, "full_title", q(sentence_case(meta["full_title"])))
    fm = setfield(fm, "authors", meta["authors"])
    fm = setfield(fm, "journal", q(meta["journal"]))
    fm = setfield(fm, "doi", doi)
    fm = setfield(fm, "open_access", ("true" if oa else "false") + ("" if oa is not None else "  # TODO: check"))
    folder = "proceedings" if (a.proceedings or meta["proceedings"]) else "papers"
    new = f"{folder}/_posts/{meta['date'].isoformat()}-{a.promote}.md"
    write(new, f"---\n{fm}\n---\n{rest}", a.dry_run)
    if not a.dry_run:
        os.remove(old)
        print(f"Removed {old}")
        if re.search(r"^permalink:", fm, re.M):
            print("Note: this post has a custom permalink; check links to it.")


def write(path, content, dry):
    if dry:
        print(f"--- {path} (dry run) ---\n{content}")
        return
    if os.path.exists(path):
        sys.exit(f"{path} already exists; not overwriting.")
    with open(path, "w") as f:
        f.write(content)
    print(f"Wrote {path}")
    print("Next: write the summary, add tags and related papers, and check the title capitalization.")


if __name__ == "__main__":
    main()
