"""Historic one-off, run on 2026-12-04 before threads became lists (2026-12-08).
Kept as a record of how the first data was made; it will not run against the current schema.

One-off: create works/*.md, data/mentions.csv and data/threads.csv from a seed JSON.

Used once on 2026-12-04 to turn the first extraction into files. It never
overwrites a work file that already exists, so it is safe to run again.

    python3 scripts/seed.py data/_seed/seed-2026-12-04.json
"""
import json
import sys

from rl import DATA, MENTION_COLS, THREAD_COLS, WORKS, dump_frontmatter, write_csv


def work_text(w):
    fm = {k: w.get(k) for k in ("id", "title", "creator", "year", "type", "status")}
    fm["checked"] = False
    fm["aliases"] = w.get("aliases", [])
    for k in ("isbn", "lccn", "citation", "bookshop", "amazon", "openlibrary"):
        if w.get(k):
            fm[k] = str(w[k])
    for k in ("bisac", "lc_subjects"):
        if w.get(k):
            fm[k] = w[k]
    fm["topics"] = []
    body = [f"# {w['title']}", ""]
    if w.get("description"):
        body += ["## Description", "", w["description"], "", "## Why it matters", "", w["why"], ""]
    else:
        body += ["## Description", "", "", "## Why it matters", "", ""]
    body += ["## Notes", ""]
    if w.get("lc_subjects_split"):
        body += ["#TODO - LC subject headings here are split into parts; re-run scripts/get-covers.sh to fetch them whole.", ""]
    return dump_frontmatter(fm) + "\n" + "\n".join(body)


def main(path):
    seed = json.load(open(path, encoding="utf-8"))
    WORKS.mkdir(exist_ok=True)
    made = 0
    for w in seed["works"]:
        p = WORKS / f"{w['id']}.md"
        if p.exists():
            continue
        p.write_text(work_text(w), encoding="utf-8")
        made += 1
    rows = []
    for m in seed["mentions"]:
        r = dict(m)
        r["also"] = m["also"]
        r["in_question"] = "yes" if m["in_question"] else ""
        rows.append(r)
    write_csv(DATA / "mentions.csv", rows, MENTION_COLS)
    write_csv(DATA / "threads.csv", seed["threads"], THREAD_COLS)
    print(f"{made} work files created; {len(rows)} mentions; {len(seed['threads'])} threads.")


if __name__ == "__main__":
    main(sys.argv[1])
