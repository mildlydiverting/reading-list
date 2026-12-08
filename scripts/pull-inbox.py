"""Move new Reddit thread clips from your clipping folder into lists/_inbox/.

    python3 scripts/pull-inbox.py                  # move new clips
    python3 scripts/pull-inbox.py --dry-run        # only list what would happen
    python3 scripts/pull-inbox.py --from ~/Clips   # use this folder this time

Only needed if you clip somewhere other than lists/_inbox/. The clipping folder
is `clip_folder` in config.toml (copy config.example.toml), or --from.

A clip counts as new if its Reddit thread id (from the `source:` link) is not
already in data/lists.csv, lists/ or lists/_inbox/. Clips of threads already
processed are left where they are and listed, so you can delete them.
Files without a Reddit link are left alone: other kinds of list (Instagram posts,
syllabuses, gallery lists) are copied into lists/_inbox/ by hand.

Any subreddit is picked up. When processing, give a thread from a new subreddit
a row in data/venues.csv first.
"""
import re
import shutil
import sys
from pathlib import Path

from rl import DATA, LISTS, config_path, read_csv

NO_FOLDER = """No clipping folder set. Either:
  - clip straight into lists/_inbox/ (open this folder as an Obsidian vault and
    set Web Clipper's Note location to lists/_inbox), and skip this script; or
  - copy config.example.toml to config.toml and set clip_folder; or
  - run with --from <folder>."""

ID = re.compile(r"reddit\.com/r/[^/\s]+/comments/([a-z0-9]+)", re.I)


def thread_id(path):
    head = path.read_text(encoding="utf-8", errors="ignore")[:4000]
    m = ID.search(head)
    return m.group(1).lower() if m else None


def clip_folder(argv):
    if "--from" in argv:
        i = argv.index("--from")
        if i + 1 < len(argv):
            return Path(argv[i + 1]).expanduser()
        sys.exit("--from needs a folder")
    return config_path("clip_folder")


def main(dry, source):
    if source is None:
        sys.exit(NO_FOLDER)
    if not source.exists():
        sys.exit(f"Can't find the clipping folder: {source}")
    inbox = LISTS / "_inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    known = {r["list_id"] for r in read_csv(DATA / "lists.csv")}
    known |= {i for p in list(LISTS.glob("*.md")) + list(inbox.glob("*.md")) if (i := thread_id(p))}

    moved, already, other = [], [], []
    for p in sorted(source.glob("*.md")):
        tid = thread_id(p)
        if not tid:
            other.append(p.name)
        elif tid in known:
            already.append(p.name)
        else:
            known.add(tid)
            moved.append(p.name)
            if not dry:
                shutil.move(str(p), inbox / p.name)

    verb = "Would move" if dry else "Moved"
    print(f"{verb} {len(moved)} new thread(s) to lists/_inbox/:")
    for n in moved:
        print("  +", n)
    if already:
        print(f"\n{len(already)} already processed (safe to delete from Obsidian):")
        for n in already:
            print("  =", n)
    if other:
        print(f"\n{len(other)} without a Reddit link, left alone:")
        for n in other:
            print("  ?", n)


if __name__ == "__main__":
    main("--dry-run" in sys.argv, clip_folder(sys.argv))
