"""Write the whole reading list as one plain Markdown file, reading-list.md.

The page draws its entries with JavaScript, so anything that doesn't run scripts
(many AI agents and crawlers, or a person who just wants the text) sees none of them.
This file holds every entry instead. build.py calls write() with the page's own data.

The same text is also saved as reading-list.txt, because some browsers (Firefox, for one)
download a .md file rather than showing it.
"""
import re

FILENAMES = ["reading-list.md", "reading-list.txt"]
PAGE_URL = "https://mildlydiverting.github.io/reading-list/"
SECTIONS = ["Read", "Watch & listen", "People", "Resources"]


def plain(s):
    """One line of text that can't be mistaken for HTML. Leaves *italics* alone."""
    return re.sub(r"\s+", " ", str(s or "")).strip().replace("<", "&lt;")


def literal(s):
    """As plain(), with Markdown's own characters escaped: for titles and names."""
    return re.sub(r"([\\*_\[\]`])", r"\\\1", plain(s))


def plural(n, word):
    return f"{n:,} {word}{'' if n == 1 else 's'}"


def link(label, url):
    return f"[{label}](<{str(url).replace('<', '%3C').replace('>', '%3E')}>)"


def anchor(section):
    """The heading id most Markdown viewers give a section."""
    return re.sub(r"[^\w\- ]", "", section.lower()).replace(" ", "-")


def entry(w, venue_names):
    life = ""
    if w["born"]:
        life = f"{w['born']}–{w['died']}" if w["died"] else f"born {w['born']}"
    meta = " · ".join(literal(x) for x in (w["creator"], w["year"], w["nationality"], life, w["type"]) if x)
    scored = w["score"] or any(r["scored"] for r in w["recs"])
    tally = [f"Score {w['score']}" if scored else "Not scored"]
    if w["lists"]:
        tally.append(f"in {plural(w['lists'], 'list')}")
    out = [f"### {literal(w['title'])}", "", f"{meta}  ", ", ".join(tally)]
    for text in (w["desc"], w["why"]):
        if text:
            out += ["", plain(text)]

    facts = []
    if w["series"]:
        facts.append("Part of: " + "; ".join(literal(s["title"]) for s in w["series"]))
    if w["members"]:
        facts.append("On this list from the series: " + "; ".join(literal(m["title"]) for m in w["members"]))
    if w["cit"]:
        facts.append("Citation: " + plain(w["cit"]))
    if w["topics"]:
        facts.append("Topics: " + ", ".join(literal(t) for t in w["topics"]))
    if w["venues"]:
        facts.append("Recommended in: " + ", ".join(literal(venue_names.get(v, v)) for v in w["venues"]))
    doi = w["doi"] and (w["doi"] if w["doi"].startswith("http") else "https://doi.org/" + w["doi"])
    links, seen = [], set()
    for label, url in (("Bookshop.org*", w["bookshop"]), ("Amazon UK*", w["amazon"]), ("Open Library", w["ol"]),
                       ("DOI", doi), ("Wikipedia", w["wikipedia"]), ("Website", w["url"])):
        if url and url not in seen:
            seen.add(url)
            links.append(link(label.replace("*", r"\*"), url))
    if links:
        facts.append("Links: " + ", ".join(links))
    if facts:
        out += [""] + [f"- {f}" for f in facts]
    return "\n".join(out)


def render(works, venues, n_lists):
    """`works` in page order (highest score first); `venues` as in data.json."""
    names = {v["id"]: v["name"] for v in venues}
    groups = [(s, [w for w in works if w["cat"] == s]) for s in SECTIONS]
    groups = [(s, ws) for s, ws in groups if ws]
    head = [
        "# Art Reading List",
        "",
        "Books, writers, artists, films and links for people who want to know more about contemporary art, "
        "taken from real recommendations and academic reading lists.",
        "",
        f"This is the full list as plain text: {plural(len(works), 'entry').replace('entrys', 'entries')}, "
        f"from {plural(n_lists, 'list')}. "
        f"To search and filter it, use {link('the web page', PAGE_URL)}. "
        f"For who recommended what, and where, see {link('data.json', PAGE_URL + 'data.json')}.",
        "",
        "Each section runs from the highest score to the lowest. The score counts mentions and agreements "
        "in crowd-sourced threads, mostly on Reddit. University and gallery lists are included but don't add to it.",
        "",
        r"Links marked \* are affiliate links: Kim (mildlydiverting) may earn a small commission if you buy through them.",
        "",
        "## Sections",
        "",
        *[f"- [{s}](#{anchor(s)}): {len(ws):,}" for s, ws in groups],
    ]
    blocks = ["\n".join(head)]
    for s, ws in groups:
        blocks.append(f"## {s}")
        blocks += [entry(w, names) for w in ws]
    return "\n\n".join(blocks) + "\n"


def write(folder, works, venues, n_lists):
    text = render(works, venues, n_lists)
    for name in FILENAMES:
        (folder / name).write_text(text, encoding="utf-8")
