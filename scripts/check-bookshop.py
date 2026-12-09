"""Check every Bookshop.org link in works/ for dead pages, slowly and politely.

    python3 scripts/check-bookshop.py                # check links not yet checked
    python3 scripts/check-bookshop.py --limit 50     # stop after 50 requests
    python3 scripts/check-bookshop.py --recheck      # start again from scratch
    python3 scripts/check-bookshop.py --only dead    # recheck only links marked dead
    python3 scripts/check-bookshop.py --dry-run      # list what would be checked
    python3 scripts/check-bookshop.py --browser      # make a script for a browser tab instead

Browser mode (use this if Bookshop blocks the script with 403): writes
outputs/bookshop-check-browser.js. Open https://uk.bookshop.org in Chrome or
Safari, open the developer console (Chrome: Cmd-Option-J; Safari: Cmd-Option-C,
after turning on Develop > "Show features for web developers" in Settings),
paste the whole file and press Return. It checks the links one by one at the
same slow pace, from your own logged-in tab, and saves progress in the tab, so
pasting it again later carries on. When it finishes (or if you type
dtrlDownload() at any point) it downloads bookshop-check.csv: move that file to
outputs/ and it is the report, in the same format as below.

Run it on your Mac (the shells Claude uses have no internet). It needs no extra
packages. It only reads works/: nothing is changed. Results go to
outputs/bookshop-check.csv, one row per link, written as it goes, so you can stop
it with Ctrl-C at any time and run it again later to carry on where it left off.

Pace: one request every 10 to 30 seconds (random), plus a longer break of 2 to 5
minutes every 15 to 30 requests. About 470 links take roughly 3 hours, so run it
in a few sittings with --limit, or leave it going.

What the results mean (column `result`):
  ok       the link lands on a book page (/p/books/ in the final address)
  dead     404: Bookshop has no page for this ISBN
  check    the page loaded but isn't a book page (e.g. a search page): look by hand
  error    network or other problem; rerun later

If Bookshop says "slow down" (429), the script waits (as long as they ask, or 5,
10 then 20 minutes) and tries again; after 3 in a row it saves and stops. If it
gets 403 or a "checking your browser" page, it stops at once: Bookshop is
blocking scripts, so go back to the browser-tab method in HANDOVER.md.

If you see an SSL certificate error on macOS, run "Install Certificates.command"
from your Python folder in Applications, then try again.
"""
import argparse
import csv
import random
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime

from rl import OUTPUTS, load_works

REPORT = OUTPUTS / "bookshop-check.csv"
COLS = ["work_id", "isbn", "url", "result", "http", "final_url", "checked_at"]
USER_AGENT = ("Mozilla/5.0 (compatible; dt-readinglist link checker; "
              "+https://github.com/mildlydiverting/dt-readinglist)")
MIN_WAIT, MAX_WAIT = 10, 30          # seconds between requests
BREAK_EVERY = (15, 30)               # take a long break after this many requests
BREAK_LENGTH = (120, 300)            # seconds
BACKOFF = [300, 600, 1200]           # waits after a 429 with no Retry-After
BLOCKED = re.compile(r"just a moment|checking your browser|cf-challenge|captcha", re.I)


class Blocked(Exception):
    pass


def links():
    """(work_id, isbn, url) for every work with a bookshop link."""
    out = []
    for w in load_works():
        url = (w["fm"].get("bookshop") or "").strip()
        if url:
            m = re.search(r"/(\d{13}|\d{9}[\dXx])\b", url)
            out.append((w["fm"]["id"], m[1] if m else "", url))
    return out


def load_report():
    if not REPORT.exists():
        return {}
    with REPORT.open(newline="", encoding="utf-8") as f:
        return {(r["work_id"], r["url"]): r for r in csv.DictReader(f)}


def save_report(rows):
    REPORT.parent.mkdir(exist_ok=True)
    tmp = REPORT.with_suffix(".tmp")
    with tmp.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        w.writerows(sorted(rows.values(), key=lambda r: r["work_id"]))
    tmp.replace(REPORT)


def check(url):
    """Return (result, http status, final url). Raises Blocked."""
    req = urllib.request.Request(url, headers={
        "User-Agent": USER_AGENT, "Accept": "text/html", "Accept-Language": "en-GB"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            final, status = r.geturl(), r.status
            head = r.read(20000).decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return "dead", 404, e.geturl()
        if e.code == 429:
            return "slow down", 429, e.headers.get("Retry-After", "")
        if e.code == 403:
            raise Blocked(f"403 Forbidden for {url}")
        return "error", e.code, e.geturl()
    except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
        return "error", "", str(getattr(e, "reason", e))[:200]
    if BLOCKED.search(head) and "/p/books/" not in final:
        raise Blocked(f"challenge page for {url}")
    return ("ok" if "/p/books/" in final else "check"), status, final


BROWSER_JS = """// dt-readinglist Bookshop link check. Paste into the console of a uk.bookshop.org tab.
(async () => {
  const LINKS = __LINKS__;
  const COLS = __COLS__;
  const KEY = 'dtrl-bookshop-check';
  const MIN = __MIN__, MAX = __MAX__, BREAK_EVERY = __BE__, BREAK_LEN = __BL__, BACKOFF = __BO__;
  const sleep = s => new Promise(r => setTimeout(r, s * 1000));
  const rand = ([a, b]) => a + Math.floor(Math.random() * (b - a + 1));
  const done = JSON.parse(localStorage.getItem(KEY) || '{}');
  const save = () => localStorage.setItem(KEY, JSON.stringify(done));
  window.dtrlDownload = () => {
    const q = v => '"' + String(v ?? '').replace(/"/g, '""') + '"';
    const rows = [COLS.join(',')].concat(Object.values(done).map(r => COLS.map(c => q(r[c])).join(',')));
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([rows.join('\\n') + '\\n'], {type: 'text/csv'}));
    a.download = 'bookshop-check.csv'; a.click();
  };
  window.dtrlStop = () => { window.dtrlStopped = true; console.log('Stopping after this link.'); };
  window.dtrlStopped = false;
  const todo = LINKS.filter(l => !done[l.work_id + ' ' + l.url] || done[l.work_id + ' ' + l.url].result === 'error');
  console.log(`${LINKS.length} links, ${todo.length} to check. Type dtrlStop() to stop, dtrlDownload() to save the report.`);
  let n = 0, strikes = 0, nextBreak = rand(BREAK_EVERY);
  for (let i = 0; i < todo.length && !window.dtrlStopped; ) {
    const l = todo[i];
    const path = new URL(l.url).pathname;  // same-origin request from this tab
    let result, http = '', final = '';
    try {
      const r = await fetch(path, {credentials: 'include'});
      http = r.status; final = r.url;
      if (r.status === 429) {
        if (strikes >= BACKOFF.length) { console.log('Bookshop keeps saying slow down. Stopping; paste again later.'); break; }
        const ask = parseInt(r.headers.get('Retry-After')) || BACKOFF[strikes];
        const w = Math.max(ask, BACKOFF[0]) + rand([0, 60]); strikes++;
        console.log(`  429: waiting ${Math.round(w / 60)} min`); await sleep(w); continue;
      }
      if (r.status === 403) { console.log('403: Bookshop refused this tab too. Stopping.'); break; }
      result = r.status === 404 ? 'dead' : (r.ok ? (final.includes('/p/books/') ? 'ok' : 'check') : 'error');
    } catch (e) { result = 'error'; final = String(e); }
    strikes = 0;
    done[l.work_id + ' ' + l.url] = {work_id: l.work_id, isbn: l.isbn, url: l.url, result, http,
                                      final_url: final, checked_at: new Date().toISOString().slice(0, 19)};
    save(); n++; i++;
    console.log(`[${n}/${todo.length}] ${result}  ${l.work_id}`);
    if (i < todo.length && !window.dtrlStopped) {
      if (n >= nextBreak) { nextBreak = n + rand(BREAK_EVERY); const w = rand(BREAK_LEN); console.log(`  long break: ${Math.round(w / 60)} min`); await sleep(w); }
      else await sleep(rand([MIN, MAX]));
    }
  }
  const c = {}; Object.values(done).forEach(r => c[r.result] = (c[r.result] || 0) + 1);
  console.log('Results so far:', c, 'Dead:', Object.values(done).filter(r => r.result === 'dead').map(r => r.work_id));
  dtrlDownload();
})();
"""


def write_browser_js(todo):
    import json
    js = (BROWSER_JS
          .replace("__LINKS__", json.dumps([{"work_id": w, "isbn": i, "url": u} for w, i, u in todo], indent=0))
          .replace("__COLS__", json.dumps(COLS))
          .replace("__MIN__", str(MIN_WAIT)).replace("__MAX__", str(MAX_WAIT))
          .replace("__BE__", json.dumps(list(BREAK_EVERY))).replace("__BL__", json.dumps(list(BREAK_LENGTH)))
          .replace("__BO__", json.dumps(BACKOFF)))
    out = OUTPUTS / "bookshop-check-browser.js"
    out.parent.mkdir(exist_ok=True)
    out.write_text(js, encoding="utf-8")
    print(f"Wrote {out.relative_to(OUTPUTS.parent)} ({len(todo)} links).")
    print("Open https://uk.bookshop.org, open the developer console, paste the file, press Return.")


def wait(seconds, why=""):
    if why:
        print(f"  … {why}: waiting {seconds // 60}m {seconds % 60}s", flush=True)
    time.sleep(seconds)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--limit", type=int, help="stop after this many requests")
    ap.add_argument("--recheck", action="store_true", help="ignore earlier results")
    ap.add_argument("--only", choices=["dead", "check", "error"],
                    help="recheck only links with this earlier result")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--browser", action="store_true",
                    help="write a script to paste into a uk.bookshop.org tab instead")
    a = ap.parse_args()

    report = {} if a.recheck else load_report()
    current = {(wid, url) for wid, _, url in links()}
    report = {k: v for k, v in report.items() if k in current}  # drop links since removed
    todo = []
    for wid, isbn, url in links():
        prev = report.get((wid, url))
        if a.only:
            if prev and prev["result"] == a.only:
                todo.append((wid, isbn, url))
        elif not prev or prev["result"] == "error":
            todo.append((wid, isbn, url))
    if a.limit:
        todo = todo[:a.limit]

    print(f"{len(current)} Bookshop links; {len(todo)} to check this run.")
    if a.browser:
        write_browser_js(todo)
        return
    if a.dry_run or not todo:
        for t in todo:
            print("  ", t[0], t[2])
        return

    next_break = random.randint(*BREAK_EVERY)
    done = strikes = 0
    try:
        i = 0
        while i < len(todo):
            wid, isbn, url = todo[i]
            result, status, final = check(url)
            if result == "slow down":
                if strikes >= len(BACKOFF):
                    print("Bookshop keeps asking us to slow down. Stopping; run again later.")
                    break
                ask = int(final) if str(final).isdigit() else BACKOFF[strikes]
                strikes += 1
                wait(max(ask, BACKOFF[0]) + random.randint(0, 60), "429 Too Many Requests")
                continue  # same link again
            strikes = 0
            report[(wid, url)] = {"work_id": wid, "isbn": isbn, "url": url, "result": result,
                                  "http": status, "final_url": final,
                                  "checked_at": datetime.now().isoformat(timespec="seconds")}
            save_report(report)
            done += 1
            i += 1
            print(f"[{done}/{len(todo)}] {result:5}  {wid}", flush=True)
            if i < len(todo):
                if done >= next_break:
                    next_break = done + random.randint(*BREAK_EVERY)
                    wait(random.randint(*BREAK_LENGTH), "long break")
                else:
                    wait(random.randint(MIN_WAIT, MAX_WAIT))
    except Blocked as e:
        print(f"\nStopped: Bookshop seems to be blocking scripts ({e}).")
        print("Use the browser-tab method in HANDOVER.md instead.")
    except KeyboardInterrupt:
        print("\nStopped by you. Results so far are saved; run again to carry on.")

    counts = {}
    for r in report.values():
        counts[r["result"]] = counts.get(r["result"], 0) + 1
    print(f"\nSaved {REPORT.relative_to(OUTPUTS.parent)}: "
          + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    for kind in ("dead", "check"):
        ids = sorted(r["work_id"] for r in report.values() if r["result"] == kind)
        if ids:
            print(f"{kind}: " + ", ".join(ids))


if __name__ == "__main__":
    sys.exit(main())
