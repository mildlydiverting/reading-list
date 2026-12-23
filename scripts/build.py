"""Build everything that is generated from works/*.md and the tables in data/.

    python3 scripts/build.py

It:
  1. checks the data (unknown work, list, venue or topic ids; duplicate ids; works with no mentions)
  2. writes the build fields into each work's frontmatter: score, mentions, agreements,
     lists, platforms, venues and topics_suggested
  3. rewrites the "Recommended in" block at the end of each work file
  4. writes data/works.csv (one row per work, for spreadsheets)
  5. writes outputs/page/ (site/ copied, plus the page's data and covers, and
     reading-list.md: every entry as plain Markdown, for agents and people without JavaScript,
     with the same text as reading-list.txt)
  6. writes outputs/reading-list.xlsx if openpyxl is installed
  7. writes TODO.md from the #TODO notes in works/*.md

Score counts only mentions from scored lists: a list is scored if its own `scored`
column says yes, or, when that is blank, if its venue's does (data/venues.csv).
`mentions` and `agreements` count everything.

Standard library only, apart from the optional .xlsx.
"""
import json
import shutil
from collections import defaultdict

from rl import (CATEGORIES, DATA, OUTPUTS, ROOT, SOURCES, TYPE_LABELS, load_works,
                read_csv, replace_generated, section, set_build_fields, write_csv)
import markdown_list
import todo

WORK_COLS = ["id", "title", "creator", "year", "born", "died", "nationality", "type", "series", "status", "checked", "score",
             "mentions", "agreements", "lists", "platforms", "venues", "description", "why_it_matters",
             "citation", "isbn", "lccn", "doi", "url", "wikipedia", "wikidata", "ulan", "bookshop", "amazon", "openlibrary",
             "bisac", "lc_subjects", "topics", "topics_suggested", "aliases", "recommended_by", "contexts",
             "list_titles", "list_urls"]


def split(v):
    return [x.strip() for x in (v or "").split(";") if x.strip()]


def yes(v):
    return (v or "").strip().lower() in ("yes", "y", "true", "1")


def main():
    works = load_works()
    mentions = read_csv(DATA / "mentions.csv")
    venues = {v["venue_id"]: v for v in read_csv(DATA / "venues.csv")}
    lists = {t["list_id"]: t for t in read_csv(DATA / "lists.csv")}
    topics = {t["topic_id"]: t for t in read_csv(DATA / "topics.csv")}
    ids = [w["fm"]["id"] for w in works]
    idset = set(ids)
    problems = []

    # Resolve each list's venue, platform and whether it counts towards the score.
    for lid, t in lists.items():
        v = venues.get(t.get("venue_id"))
        if not v:
            problems.append(f"List {lid} names unknown venue '{t.get('venue_id')}'")
            v = {}
        t["_venue"] = v.get("name", t.get("venue_id", ""))
        t["_platform"] = v.get("platform", "")
        t["_scored"] = yes(t["scored"]) if (t.get("scored") or "").strip() else yes(v.get("scored"))
        for tp in split(t.get("topics")):
            if tp not in topics:
                problems.append(f"List {lid} names unknown topic '{tp}'")
        if t.get("edition_of") and t["edition_of"] not in lists:
            problems.append(f"List {lid} is an edition of unknown list '{t['edition_of']}'")
    for tid, t in topics.items():
        for b in split(t.get("broader")):
            if b not in topics:
                problems.append(f"Topic {tid} has unknown broader topic '{b}'")

    dupes = {i for i in ids if ids.count(i) > 1}
    if dupes:
        problems.append(f"Duplicate ids: {', '.join(sorted(dupes))}")
    by_work = defaultdict(list)
    for m in mentions:
        if m["work_id"] not in idset:
            problems.append(f"Mention {m['mention_id']} points to unknown work '{m['work_id']}'")
        if m["list_id"] not in lists:
            problems.append(f"Mention {m['mention_id']} points to unknown list '{m['list_id']}'")
        by_work[m["work_id"]].append(m)

    titles = {w["fm"]["id"]: w["fm"].get("title") for w in works}
    members = defaultdict(list)
    for w in works:
        for s in w["fm"].get("series") or []:
            if s not in titles:
                problems.append(f"{w['fm']['id']} names unknown series '{s}'")
            members[s].append(w["fm"]["id"])
        if topics:
            for tp in w["fm"].get("topics") or []:
                if tp not in topics:
                    problems.append(f"{w['fm']['id']} has unknown topic '{tp}'")

    rows, page = [], []
    for w in works:
        fm, wid = w["fm"], w["fm"]["id"]
        ms = by_work.get(wid, [])
        if not ms and not members.get(wid):
            problems.append(f"No mentions for {wid}")
        L = lambda m: lists.get(m["list_id"], {})
        agree = sum(len(split(m["also"])) for m in ms)
        scored = [m for m in ms if L(m).get("_scored")]
        lids = list(dict.fromkeys(m["list_id"] for m in ms))
        confirmed = set(fm.get("topics") or [])
        suggested = sorted({tp for l in lids for tp in split(lists.get(l, {}).get("topics"))} - confirmed)
        stats = {
            "score": len(scored) + sum(len(split(m["also"])) for m in scored),
            "mentions": len(ms), "agreements": agree, "lists": len(lids),
            "platforms": sorted({lists.get(l, {}).get("_platform") for l in lids} - {"", None}),
            "venues": sorted({lists.get(l, {}).get("venue_id") for l in lids} - {"", None}),
            "topics_suggested": suggested,
        }

        lines = []
        for m in ms:
            t = L(m)
            also = split(m["also"])
            who = m["recommended_by"] + (f" (also {', '.join(also)})" if also else "")
            bits = [b for b in (who, f"[{t.get('title', m['list_id'])}]({t.get('url', '')})",
                                f"section “{m['section']}”" if m.get("section") else "",
                                t.get("posted", "")[:4]) if b]
            lines.append(f"- {m['context'] or 'Listed.'} ({', '.join(bits)})")
        text = set_build_fields(w["text"], stats, drop=("threads",))
        text = replace_generated(text, "\n".join(lines) or "- None yet.")
        if text != w["text"]:
            w["path"].write_text(text, encoding="utf-8")

        desc, why = section(w["body"], "Description"), section(w["body"], "Why it matters")
        row = {**{k: fm.get(k) for k in WORK_COLS}, **stats, "description": desc, "why_it_matters": why,
               "recommended_by": "; ".join(dict.fromkeys(m["recommended_by"] for m in ms if m["recommended_by"])),
               "contexts": " | ".join(m["context"] for m in ms if m["context"]),
               "list_titles": "; ".join(lists.get(t, {}).get("title", t) for t in lids),
               "list_urls": "; ".join(lists.get(t, {}).get("url", "") for t in lids)}
        for k in ("bisac", "lc_subjects", "topics", "aliases", "series"):
            row[k] = fm.get(k) or []
        rows.append(row)

        isbn = str(fm.get("isbn") or "")
        img = ""
        if isbn and (SOURCES / "covers" / f"{isbn}.jpg").exists():
            img = f"covers/{isbn}.jpg"
        elif (SOURCES / "images" / f"{wid}.jpg").exists():
            img = f"images/{wid}.jpg"
        label = lambda tp: topics.get(tp, {}).get("label") or tp
        page.append({
            "id": wid, "title": fm.get("title"), "creator": fm.get("creator") or "",
            "year": fm.get("year") or "", "kind": fm.get("type") or "",
            "type": TYPE_LABELS.get(fm.get("type"), fm.get("type")),
            "cat": CATEGORIES.get(fm.get("type"), "Resources"),
            "series": [{"id": s, "title": titles.get(s) or s} for s in fm.get("series") or []],
            "members": [{"id": m, "title": titles.get(m) or m} for m in members.get(wid, [])],
            "mentions": stats["mentions"], "agree": agree, "score": stats["score"], "lists": len(lids),
            "platforms": stats["platforms"], "venues": stats["venues"],
            "desc": desc, "why": why, "cit": fm.get("citation") or "",
            "bookshop": fm.get("bookshop") or "", "amazon": fm.get("amazon") or "",
            "ol": fm.get("openlibrary") or "", "doi": fm.get("doi") or "", "url": fm.get("url") or "",
            **{k: str(fm.get(k) or "") for k in ("born", "died", "nationality", "wikipedia")},
            "img": img,
            "bisac": fm.get("bisac") or [], "lcsh": fm.get("lc_subjects") or [],
            "topics": [label(tp) for tp in fm.get("topics") or []],
            "tids": list(fm.get("topics") or []),
            "recs": [{"who": m["recommended_by"], "also": split(m["also"]), "ctx": m["context"],
                      "section": m.get("section") or "",
                      "thread": L(m).get("title", ""), "url": L(m).get("url", ""),
                      "date": L(m).get("posted", ""), "venue": L(m).get("venue_id", ""),
                      "platform": L(m).get("_platform", ""), "scored": bool(L(m).get("_scored"))} for m in ms],
        })

    order = lambda r: (-r["score"], -r["mentions"], r["type"] or "", (r["title"] or "").lower())
    rows.sort(key=order)
    page.sort(key=order)
    write_csv(DATA / "works.csv", rows, WORK_COLS)

    out = OUTPUTS / "page"
    (out / "covers").mkdir(parents=True, exist_ok=True)
    (out / "images").mkdir(parents=True, exist_ok=True)
    for f in (ROOT / "site").iterdir():  # the page itself: markup, tokens, styles, script
        if f.is_file():
            shutil.copy(f, out / f.name)
    used = {v for p in page for v in p["venues"]}
    payload = {
        "venues": [{"id": k, "name": v["name"], "platform": v["platform"], "url": v["url"], "scored": yes(v["scored"])}
                   for k, v in venues.items() if k in used],
        "topics": [{"id": k, "label": v["label"], "facet": v["facet"], "broader": v.get("broader") or ""}
                   for k, v in topics.items()],
        "works": page,
    }
    (out / "data.json").write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    markdown_list.write(out, page, payload["venues"], len(lists))
    for p in page:
        if p["img"]:
            src = SOURCES / p["img"]
            dst = out / p["img"]
            if not dst.exists() or dst.stat().st_size != src.stat().st_size:
                shutil.copy(src, dst)

    try:
        from openpyxl import Workbook
        wb = Workbook()
        ws = wb.active
        ws.title = "Works"
        ws.append(WORK_COLS)
        for r in rows:
            ws.append(["; ".join(r[k]) if isinstance(r.get(k), list) else r.get(k) for k in WORK_COLS])
        for name, table in (("Mentions", mentions), ("Lists", list(lists.values())),
                            ("Venues", list(venues.values())), ("Topics", list(topics.values()))):
            sheet = wb.create_sheet(name)
            cols = [c for c in (table[0].keys() if table else []) if not c.startswith("_")]
            sheet.append(cols)
            for r in table:
                sheet.append([r.get(c) for c in cols])
        wb.save(OUTPUTS / "reading-list.xlsx")
        xlsx = "outputs/reading-list.xlsx"
    except ImportError:
        xlsx = "no .xlsx (openpyxl not installed); data/works.csv has the same table"

    todo_items = todo.write()
    n_scored = sum(1 for t in lists.values() if t["_scored"])
    print(f"{len(works)} works, {len(mentions)} mentions, {len(lists)} lists "
          f"({n_scored} scored) from {len(venues)} venues, {len(topics)} topics.")
    print(f"TODO.md: {len(todo_items)} items.")
    print(f"Wrote data/works.csv, outputs/page/, {xlsx}.")
    if problems:
        print(f"\n{len(problems)} things to check:")
        for p in problems:
            print("  -", p)


if __name__ == "__main__":
    main()
