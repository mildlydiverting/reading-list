"""Copy whole Library of Congress subject headings into each work's frontmatter.

Reads sources/lc-records/<lccn>.xml (MODS) for every work with an lccn, and
replaces its lc_subjects list with the full headings, joined with " -- ",
e.g. "Art, Modern -- 21st century -- Philosophy". Removes the matching #TODO.

    python3 scripts/update-lc-subjects.py
"""
import re
import xml.etree.ElementTree as ET

from rl import SOURCES, dump_frontmatter, load_works

M = "{http://www.loc.gov/mods/v3}"
TODO = "#TODO - LC subject headings here are split into parts; re-run scripts/get-covers.sh to fetch them whole.\n"


def headings(path):
    root = ET.parse(path).getroot()
    out = []
    for s in root.iter(M + "subject"):
        if s.get("authority") != "lcsh":
            continue
        parts = []
        for c in s:
            tag = c.tag.split("}")[1]
            if tag == "name":
                parts.append(" ".join((p.text or "").strip() for p in c if p.tag == M + "namePart").strip(" ,"))
            elif tag == "titleInfo":
                parts.append(" ".join(t.strip() for t in c.itertext() if t.strip()))
            elif tag in ("topic", "geographic", "temporal", "genre"):
                parts.append("".join(c.itertext()).strip())
        parts = [p.rstrip(".") for p in parts if p]
        if parts:
            out.append(" -- ".join(parts))
    return list(dict.fromkeys(out))


def main():
    done = skipped = 0
    for w in load_works():
        lccn = str(w["fm"].get("lccn") or "")
        p = SOURCES / "lc-records" / f"{lccn}.xml"
        if not lccn or not p.exists() or "<mods" not in p.read_text(encoding="utf-8", errors="ignore"):
            skipped += bool(lccn)
            continue
        fm = dict(w["fm"])
        fm["lc_subjects"] = headings(p)
        body = w["body"].replace(TODO, "")
        text = dump_frontmatter(fm) + "\n" + body
        if text != w["text"]:
            w["path"].write_text(text, encoding="utf-8")
            done += 1
    print(f"Updated {done} works. {skipped} still waiting for an LC record.")


if __name__ == "__main__":
    main()
