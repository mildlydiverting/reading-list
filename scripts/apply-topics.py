"""Copy reviewed topics from a review file into each work's `topics`.

    python3 scripts/apply-topics.py review/topics-on-works-<date>.md [--dry-run] [--replace]

Reads lines of the form
    - [[work-id|Title]] (Creator) :: topic-a, topic-b
and writes those topic ids into the work's `topics` field, changing nothing
else in the file. Every id is checked against data/topics.csv first; if any
is unknown, nothing is written.

A work that already has topics is left alone unless --replace is given, so
topics you set by hand are safe. Run scripts/build.py afterwards to refresh
`topics_suggested` and the page.
"""
import re
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import rl

LINE = re.compile(r"^\s*-\s*\[\[([^|\]]+)(?:\|[^\]]*)?\]\][^\n]*?::(.*)$")


def read_review(path):
    out = {}
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        m = LINE.match(line)
        if m:
            wid = m.group(1).strip()
            ids = [t.strip().strip("`") for t in m.group(2).split(",") if t.strip()]
            out[wid] = (n, list(dict.fromkeys(ids)))
    return out


def set_topics(text, topics):
    """Replace the `topics:` block (key line plus any "  - " lines) in the frontmatter."""
    end = text.find("\n---", 3)
    head, rest = text[:end], text[end:]
    block = r"^topics:[^\n]*(?:\n[ \t]+-[^\n]*)*"
    new = rl._field_lines("topics", topics)
    if re.search(block, head, flags=re.M):
        head = re.sub(block, lambda _: new, head, count=1, flags=re.M)
    else:
        head = re.sub(r"^(lc_subjects:[^\n]*(?:\n[ \t]+-[^\n]*)*)", lambda m: m.group(1) + "\n" + new,
                      head, count=1, flags=re.M) if re.search(r"^lc_subjects:", head, flags=re.M) else head + "\n" + new
    return head + rest


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    dry, replace = "--dry-run" in argv, "--replace" in argv
    if len(args) != 1:
        raise SystemExit(__doc__)
    review = read_review(args[0])
    valid = {r["topic_id"] for r in rl.read_csv(rl.DATA / "topics.csv")}
    works = {w["fm"]["id"]: w for w in rl.load_works()}

    problems = []
    for wid, (n, ids) in review.items():
        if wid not in works:
            problems.append(f"line {n}: no work called {wid}")
        for t in ids:
            if t not in valid:
                problems.append(f"line {n}: {wid}: unknown topic '{t}'")
    if problems:
        print("Nothing written. Fix these first:\n  " + "\n  ".join(problems))
        return 1

    changed = kept = same = 0
    for wid, (n, ids) in review.items():
        w = works[wid]
        current = list(w["fm"].get("topics") or [])
        if current == ids:
            same += 1
            continue
        if current and not replace:
            kept += 1
            print(f"kept {wid}: already has {', '.join(current)} (use --replace to overwrite)")
            continue
        changed += 1
        if not dry:
            w["path"].write_text(set_topics(w["text"], ids), encoding="utf-8")
    missing = len(works) - len(review)
    print(f"{'Would change' if dry else 'Changed'} {changed}; unchanged {same}; kept {kept}; "
          f"works not in the review file {missing}.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
