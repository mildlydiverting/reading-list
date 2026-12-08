"""Apply a people batch: python3 scripts/enrich-people.py data/enrichment/<file>.txt

One person per line, pipe-separated:
name|nationality|born|died|wikidata|ulan|wikipedia title (= for same as name, blank for none)|official site|description|why it matters|note (optional)
Lines starting with # are ignored. Existing Notes are kept.
"""
import re
import sys
from urllib.parse import quote

from rl import dump_frontmatter, load_works, parse_frontmatter

works = {w["fm"]["title"]: w for w in load_works() if w["fm"].get("type") in ("artist", "writer")}
done, missing = 0, []
for line in open(sys.argv[1], encoding="utf-8"):
    line = line.rstrip("\n")
    if not line or line.startswith("#"):
        continue
    p = line.split("|")
    p += [""] * (11 - len(p))
    name, nat, born, died, qid, ulan, wp, site, desc, why, note = p[:11]
    w = works.get(name)
    if not w:
        missing.append(name)
        continue
    fm, body = parse_frontmatter(w["path"].read_text(encoding="utf-8"))
    wp = name if wp == "=" else wp
    fm.update(
        born=int(born) if born else None, died=int(died) if died else None,
        nationality=nat or None, wikidata=qid or None, ulan=ulan or None,
        wikipedia="https://en.wikipedia.org/wiki/" + quote(wp.replace(" ", "_"), safe="()_,.'-") if wp else None,
        url=site or fm.get("url") or None, status="enriched")
    for head, text in (("Description", desc), ("Why it matters", why)):
        body, n = re.subn(rf"(^## {head}\n).*?(?=^## )", lambda m: m[1] + "\n" + text + "\n\n", body, flags=re.M | re.S)
        assert n == 1, (name, head)
    if note:
        m = re.search(r"^## Notes\n(.*?)(?=^## )", body, re.M | re.S)
        lines = [x for x in [m[1].strip()] if x] + ["- " + note]
        if note not in m[1]:
            body = body[:m.start(1)] + "\n" + "\n".join(lines) + "\n\n" + body[m.end(1):]
    w["path"].write_text(dump_frontmatter(fm) + "\n" + body, encoding="utf-8")
    done += 1
print(done, "applied")
if missing:
    print("NOT FOUND:", missing)
