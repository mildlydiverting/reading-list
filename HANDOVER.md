# Handover

For whoever picks this up next (person or model). Read `README.md` for the routine and `SCHEMA.md` for the fields; this file covers state, decisions and pitfalls. `LOG.md` has the history.

## 2026-12-21: enrichment pass and todo clean-up

- **State:** 1,954 works; 1,861 enriched, 93 still `to enrich` (81 books, 3 websites, 3 films, 2 artists, 2 articles, 2 series). TODO.md has 192 items: 114 need Kim, 78 are catalogue gaps that are fine to leave.
- **Kim's list is TODO.md.** Project-wide tasks live in `data/project-todo.md` (new; `todo.py` copies unticked lines to a Project section at the top). Per-work decisions are `#TODO - Kim: decide|identify|choose an edition|open by hand|read first: …` notes; `todo.py` now also files `Kim: identify/choose` and `best guess` notes under Needs you. Almost every remaining `to enrich` work now has a `#TODO - Kim: identify/choose an edition` note with candidates.
- **How it was done:** worklists of to-enrich works with their mention context were split into batches and enriched in parallel, each worker writing only its own batch file (`data/enrichment/2026-12-21-*`, batches 30 to 38); one session then applied them with `enrich-batch.py`, `enrich-people.py` and a throwaway `outputs/apply-changes.py` (handles `set`, `remove_todo`, `add_note`, `enrich` records for todo fixes), then ran `build.py`. This works well; reuse it.
- **Not committed or pushed.** Kim reviews, runs `get-covers.sh` and `update-lc-subjects.py`, then commits and pushes.
- New ISBN-based Bookshop links (about 300) are untested; run `check-bookshop.py --browser` at some point.
- Kim's six ticked items in the Workflowy to-do snapshot were already resolved in the files.

## 2026-12-20 (night): 33 clips processed, duplicate check, enrichment started

- **State:** 1,954 works, 2,781 mentions, 201 lists (187 scored), 12 venues, 68 topics. Inbox is empty. TODO.md has 142 items.
- **To enrich: 518.** 366 are books, the rest artists, articles, websites, films, series, a podcast and a writer. Of the books, 66 carry a `#TODO` already and 42 have no creator, so they need Kim to identify them.
- **Next step:** enrich books in batches (`data/enrichment/2026-12-20-books-batch-29.json` is the latest; six done: Abel, Adler, Alpers, Ames-Lewis, Armit, Aston). Held back for an edition choice: Andrewson, Armitage, Arnheim, Atkins. After books: artists (Wikidata, Getty ULAN), then websites and articles (open each link).
- **Idea for speed:** parallel agents are possible. Each should only write its own batch JSON; one session then runs `enrich-batch.py` and `build.py`, so nothing clashes over `works.csv`.
- **Duplicates:** checked on 20 Dec; one merged (`vitamin-d`). Four borderline pairs left, listed in LOG.md.
- **Best-guess book assignments** (author-only comments) are marked in each mention and carry a `#TODO`; Kim to confirm.
- **Kim's comment in `1y7us5n`** (Ball, Kaupelis, Maslen) is counted. Delete `1y7us5n-001` to `-003` in `mentions.csv` to leave it out.
- **Kim runs** `bash scripts/get-covers.sh`, then `python3 scripts/update-lc-subjects.py`, for the new books. The "Current state" table below is out of date.
- `outputs/_batch_data.py` holds the data for the 33-clip import and is safe to delete (`outputs/` is not tracked).

## 2026-12-13: batches 26 and 27

- Essays, films and series are enriched. Only Sa Rom Yeoug (not identified) is still `to enrich`; Kim's answers in Notes were applied on 13 December. Open items are `#TODO`s in TODO.md. The "Current state" table below is out of date.

## 2026-12-11: Ruskin 2019 to 2023 and 2026, UCA, Warwick

- Processed (see LOG). All works from this import are enriched (batches 16 to 22 in `data/enrichment/`). Open `#TODO`s are in TODO.md and each work's Notes: legal viewing links (Collings), the BBC page for Ways of Seeing (blocked, unchecked), page ranges (Foster chapter), Hicks and Tisdall publishers, the Barcsay first year, the Arts Catalyst Summer episode link, the Pevsner first year and the five titles on the Plexifilm DVD. Counts now: 1,427 works, 1,969 mentions, 121 lists, 9 venues.
- Decisions for Kim: `edition_of` on `ruskin-school-of-art-2024` is still blank (the plan was 1994; the new lists would make it 2023). Ruskin 1994 has not arrived. UCA list URL supplied by Kim (the page could not be opened automatically, so not checked). Warwick's page is undated.
- Ruskin 2019 pairings: checked against the PDF on 13 December 2026 and correct (eight books, as paired in the transcript).

## Current state (2026-12-09)

| | Count |
| --- | --- |
| Venues | 7: r/ContemporaryArt and Candace Hicks on Instagram (scored); Royal Academy, Ruskin School of Art, Modern Art Oxford, Contemporary Art Issue, Goodreads (not scored) |
| Lists | 113 (107 Reddit threads, 1 Instagram post, 5 curated or ranked lists) |
| Mentions | 1,793 |
| Works | 1,351 (326 added 9 Dec; all enriched except 5 artists) |
| Enriched | All books; all artists and writers except 5 from 9 Dec (see below) |
| To enrich | 111: films 38, articles 31, organisations 25, podcasts 8, series 4, artists 5 (all websites done 9 Dec) |
| Topics | 68 agreed in `data/topics.csv`; applied to 1,022 works (3 have none); Topic filter on the page |
| Covers | 633 in `sources/covers/` |
| LC records | 404 in `sources/lc-records/` |

**The page is live at https://mildlydiverting.github.io/reading-list/** and republishes itself on every push to `main` (GitHub Actions runs `build.py`). To check changes before pushing: `python3 scripts/build.py`, then `python3 -m http.server 8000 -d outputs/page` and open http://localhost:8000.

## 2026-12-09 (evening): Bookshop link check done

- Full run in `outputs/bookshop-check2.csv`. 36 dead links removed (note in each work); 2 replaced with checked editions; Adams *The Negative* has a `#TODO`.
- Still to look at by hand: 15 links that gave "Failed to fetch" in the browser (probably a redirect the tab can't follow, so they may be fine): adams-why-people-photograph, brown-black-utopias, crawford-atlas-of-ai, dewey-art-as-experience, foster-exit-interview, hughes-nothing-if-not-critical, marx-capital, mccloud-understanding-comics, pater-2021-caps-lock, reinhardt-art-as-art, sloan-on-drawing-and-painting, tegmark-life-3-0, thompson-living-as-form, verhagen-practice, wilde-picture-of-dorian-gray.
- *Salt Slow* and *Fashion at the Edge* changed ISBN, so `get-covers.sh` will want their new covers.

## 2026-12-09 (afternoon): websites and Bookshop checker

- All 56 remaining websites enriched (`data/enrichment/2026-12-09-websites-02.json`). Each link opened with WebFetch on 9 Dec; status in Notes. `enrich-batch.py` now also takes `url`.
- Not checked (site blocks or didn't answer automated access): AAAARG, UbuWeb Film, UV Production House, the NYT "On Photography" column page. Each has a `#TODO` to open by hand. UV Production House still needs a real description.
- Possibly stopped publishing (check): AIGA Eye on Design (newest seen Dec 2022), Juxtapoz (site calls itself a read-only archive), The Believer (newest issue spring 2024), October (newest listed no. 188, spring 2024).
- Decisions for Kim: *Art Reboot* is a book (Hugh Moss, Pavilion), filed as a website; k-punk.org is someone else's copy of Fisher's blog (original address down); the Art School Google Drive folder and AAAARG/Monoskop host copyright texts, so decide whether to link them.
- Teju Cole column title fixed (was cut off at the quote mark).
- New `scripts/check-bookshop.py`: see "Edition and link policy" below.

## 2026-12-09 (night, later): the last 43 artists

- Wikidata text search (`search_items`) found 5 the label query missed: Basil Kincaid, Judie Bamber, Matthew Ronay, Lizzie Fitch, Robert Taplin. The rest got one gallery, institution or artist page each, opened on 9 Dec. Batch file: `data/enrichment/2026-12-09-people-13.txt`.
- Spellings corrected (old spelling kept in `aliases`; ids unchanged): Judy → Judie Bamber, Mathew → Matthew Ronay, Lizzy → Lizzie Fitch.
- Enriched but flagged `#TODO` to confirm: Robert Taplin (only one on Wikidata, not two; thread gives no context), Benjamin Spier (probably Benjamin Spiers; title left as written), Lena Becerra (only artist of that name found).
- Still `to enrich`, with candidates in Notes: Dennis Scholl (Berlin artist or Miami collector-filmmaker), Felipe Gómez (Austin artist @felipegomezart fits; needs a gallery or own-site source), Eric Hancock (two candidates), Toshio Ebine (identified, but only aggregator pages), Sa Rom Yeoug (no match).
- Hilda Shen and Kirsten Deirup were enriched earlier on 9 Dec but still carry the old "#TODO - check the name" line. Kim to close if happy.
- Nationality is filled only where the source states it; many web-sourced artists have a birth year but no nationality.

## 2026-12-08 (evening, later): topics on works

- 50 topics marked `agreed`. Proposals for all 1,025 works in `review/topics-on-works-2026-12-08.md` (status: proposed). Kim reviews; nothing applied yet.
- Later the same evening: 18 more topics from Kim's answers (craft, textiles, colour, conceptual art, global art, African and diaspora art, Black British art, comics, moving image, curating, anatomy, philosophy, spirituality, queer, documentary, interviews, poetry, creativity), ids from Wikidata (AAT = P1014, LCSH = P244, checked against Photography). `african-american-art` now in `african-and-diaspora-art`; `video-art` in `moving-image`. 231 works re-tagged in the review file.
- New `scripts/apply-topics.py` copies the reviewed topics into each work's `topics` field only. Checks every id against `topics.csv` and writes nothing if any is unknown.
- Not logged in LOG.md: it had an uncommitted line (search change in `site/app.js`) from another session, so it was left alone. Add a LOG entry once that is committed.

## 2026-12-08 (late): page polish

- Category tabs bigger (`--size-tab`, 20px). Subjects box and the mentions line run the full width of the entry; running text keeps `--measure`.
- Counts moved out of the meta block into the mentions line: "Appears in 16 lists, 16 mentions, 6 agreements; by u/… See all". Zero agreements are left out; curated lists read "in <list title>".
- Copy button after each citation: copies HTML (italic title) and plain text.
- Shop and link buttons open in a new tab (`rel="noopener"`, screen-reader note).
- Bug fixed: the "Showing … Show the whole list" bar never hid (its `display:flex` beat the `hidden` attribute). Base rule `[hidden]{display:none !important}` added.
- Kim rewrote the page copy in `site/index.html` (title "Art Reading List").

## 2026-12-08 (night): page split into site/

- `scripts/page-template.html` (in `_to_delete/`) is now `site/`: `index.html`, `tokens.css`, `styles.css`, `app.js`. All CSS values come from `tokens.css`, named after the mildlydiverting.com design system tokens; values not in the design system are marked LOCAL (`--size-ui` 15px, `--size-meta` 14px, `--page-max`). `--weight-body` is 400 pending Kim's decision on text weight (the design system says 330).
- Design changes: page centred, max 1120px, text measure 72ch; "Score" eyebrow above the number; no rule above the mentions when a subjects box precedes them; dropdowns styled the same in every browser (Safari drew its own).
- Topic ids filled for sculpture, labour, art world, art education; closest broader matches (noted in scope_note) for social practice, art since 2000, culture and society.

## 2026-12-08 (night): no personal paths in scripts

- Kim's paths moved out of the scripts into `config.toml` (gitignored; `config.example.toml` is the template). `clip_folder` is the Obsidian inbox `pull-inbox.py` reads; `obsidian_root` is the path used in TODO.md links (defaults to the folder itself). Kim's own `config.toml` is set up on her Mac.
- README now says: clip straight into `lists/_inbox/` from Web Clipper, or set `clip_folder` and use `pull-inbox.py`.

## 2026-12-08 (later still): own repo and GitHub Pages

- Folder moved again, to `~/Development/dt-readinglist`, to be its own public repo (the dt-knowledge-base repo is private). `OBSIDIAN_ROOT` updated.
- `.github/workflows/pages.yml` builds and publishes `outputs/page/` to https://mildlydiverting.github.io/reading-list/ on every push to `main`.
- Done by Kim: repo created at https://github.com/mildlydiverting/reading-list, Pages set to GitHub Actions, page live.
- Plan for mildlydiverting.github.io: the `mildlydiverting.github.io` repo holds only a small home page linking to each project; each project repo publishes itself at its own path.

## 2026-12-08 (later): folder moved

- Kim moved this folder from `_assets/r-contemporaryart reading list` to `dt-knowledge-base/readinglist`. `OBSIDIAN_ROOT` in `scripts/rl.py` updated; no other script had the path hard-coded. Venue Instagram (Candace Hicks) is now scored.

## 2026-12-08 (evening): threads became lists; topics drafted

- **Threads are now lists**, grouped by **venue**. `threads.csv` → `lists.csv` (old file in `_to_delete/`), `thread_id` → `list_id`, folder `threads/` → `lists/`. New `data/venues.csv`: `r-contemporaryart` (Reddit, scored) and `instagram-candace-hicks` (not scored). See SCHEMA.md, "How sources fit together".
- **Score counts scored lists only.** Kim's rule: Reddit, plus any source she says to add. The Candace Hicks post was briefly unscored, then scored at Kim's request the same evening, so scores are back to before. `mentions` and `agreements` still count everything.
- New build fields in every work: `lists` (replaces `threads`), `platforms`, `venues`, `topics_suggested`.
- **Topics drafted:** 50 in `data/topics.csv`, in four facets (subject, lens, form, use), all `status: draft`, with AAT, LCSH and Wikidata ids from Wikidata. 82 of 102 lists have topics in `lists.csv`; 775 works now have `topics_suggested`. No work's `topics` has been filled: Kim confirms.
- `works.base` has new views: By source, Reddit only, Not from Reddit, Topics to confirm.
- The page has a Source filter and reads `data.json` as `{venues, works}`. Not republished.
- Next: Kim to review the topic list; then process the Ruskin BFA 1994 and 2024 lists, a gallery list and an RA list as curated lists (`mode: curated`, `section` per mention, 2024 `edition_of` 1994).

## 2026-12-08 state of play

- **All 556 books are now enriched.** Still to enrich: artists 199, writers 97, websites 56, films 38, articles 32, organisations 25, podcasts 8, series 4. The three covers still to replace are Baudrillard, Bourriaud *Postproduction* and *The Radicant*.
- All 59 "needs you" items Kim settled are tidied and in. TODO.md is down to 34 catalogue/cover checks, 0 needing Kim.
- **Bookshop links:** every link in `works/` was tested with `fetch('/a/18816/<isbn>')` from a uk.bookshop.org tab (200 with `/p/books/` in the final URL = good; 404 = dead; 429 = back off). 118 works got a replacement ISBN found via Bookshop's own search, 145 with no working edition lost the `bookshop` field (ISBN and Amazon link kept). Where the ISBN changed, the citation was only updated for the ones checked against a catalogue (Kristeva, Bataille, Dali, Tolstoy, Agamben, Guibert, Heti, Paul, Wilk); the rest may cite a different edition from the linked ISBN, so check before relying on publisher/year.
- Bookshop search is a good way to find an in-stock ISBN, but it matches on title and author only: check the edition.
- Not republished.

## 2026-12-08 (later): people

- 276 of 299 artists and writers are enriched. 23 have a `#TODO` (no reliable source yet). The counts in the table above are out of date.
- Still to enrich: websites 56, films 38, articles 32, organisations 25, podcasts 8, series 4.
- Batch format and method: `scripts/enrich-people.py`.
- T. J. Demos and Curtis Cuffie are still book-style records filed as people.

Update, later on 8 Dec: 22 of the 23 leftover people are now enriched (batch 10, sources in each entry's Notes). Speculative realism and German media theory are now two `movement` entries. TODO.md has 17 items (14 minor ones for Kim to close or keep, 3 covers).

## Where things live outside this folder

- **Web page:** https://mildlydiverting.github.io/reading-list/, published by `.github/workflows/pages.yml` from the public repo https://github.com/mildlydiverting/reading-list.
- **Old web page (Claude artifact, stale since 2026-12-05):** "Reddit art reading list", slug `32d24b6b-c24f-4e34-871e-999003c42e1a`, https://claude.ai/artifact/7GzHowRyyy8YyhYTupM3nH. Published from `outputs/page/` (index.html, data.json, covers/). Republish with the artifact tool's `publish_files`, mode `patch`, after `build.py`. Remote images are blocked on artifact pages, so covers must be shipped as files.
- **Claude Sheet (artifact):** "Reddit art reading list", slug `4653ed25-985e-45c2-a6f7-71bd12aa5575`. **Stale**: it predates the move to files. Either re-import `outputs/reading-list.xlsx` into it or leave it; don't edit it as a source.
- **Original clips:** `~/Library/Mobile Documents/iCloud~md~obsidian/Documents/art-reference/_inbox/reading list/`. Its `_covers/` subfolder is a now-redundant copy; Kim can delete it.
- **Design system for the page:** the "mildlydiverting.com" Design System artifact (slug `b0e1502a-f17f-488b-89f4-e5804355694d`): Karla, white / #171a1e, Venetian red #bd463b for links and big numbers only, zero radius, flush left, sparing 1px rules, no tiny text.

## Decisions Kim has made

- **Files are the master.** Work prose lives in Markdown (easy to edit); tables are generated. Don't hand-edit `data/works.csv` or `outputs/`.
- **Mentions stay in CSV**, written only by the extraction step, so re-processing can't overwrite Kim's edits to work files. The build copies them into each work file between `<!-- build:mentions -->` markers.
- **Score = mentions + agreements, from scored lists only.** Reddit is scored; any other source only when Kim says "add this to the score". "What everyone thinks" matters more than institutional lists. See README.
- **Reddit is a group of venues.** Each subreddit (r/ContemporaryArt, r/ArtHistory, r/learnart…) is its own venue, so they can be told apart.
- **Other lists are welcome** (Instagram, Ruskin BFA reading lists, gallery and RA lists), as venues with `scored: no`. Keep their context in a transcript in `lists/` and the original in `lists/_originals/`. `pull-inbox.py` only picks up Reddit clips; copy others into `lists/_inbox/` by hand.
- **Topics are faceted** (subject, lens, form, use) and Kim confirms them; list topics only ever become suggestions.
- **Separate from the dt-knowledge-base vault** for now. Ids follow the vault's `surname-year-title` pattern so works can be linked later. Don't add these to the vault.
- **Categories:** Read (books, articles, series), Watch & listen (film, podcast), People (artists, writers), Resources (websites, organisations).
- **Series:** a `series` work lists its books; each book names it in `series`. Current series: Whitechapel Documents of Contemporary Art, Phaidon Vitamin, Taschen Art Now, Afterall One Work. *The Artist's Joke* is not mentioned in any thread yet.
- **Images:** book covers by ISBN; other types get a show logo or video still (`image_url`, or a YouTube thumbnail) and a Lucide icon until then.
- **Page details Kim asked for:** mentions behind an accordion ("Mentioned by u/… – see all mentions"); shop links as buttons; subjects in a boxout; cover above the score; asterisk after affiliate links with a note in the intro; citation in the block under the title; "creator · year · type" bold in the main text colour; no "Why it matters" label; LC headings shown whole.
- **Affiliate codes:** Bookshop.org 18816 (not 2773, which is Backlisted's); Amazon UK `mildlydiverti-21`. Link formats are in SCHEMA.md.

## Conventions to keep

- Check every ISBN, date and publisher against a catalogue (Open Library, LC, Google Books via the Books and citations MCP). Never from memory.
- Prefer UK print editions; `year` is first publication; the citation names the edition cited. Most of the first 42 are US editions, so a UK-edition pass is still to do.
- Descriptions and "why it matters" in our own words, two or three sentences, never copied from publisher blurbs.
- British English; short sentences; plain words.
- Web page: HTML, CSS and JS stay in separate files in `site/`; every CSS value comes from `tokens.css`.
- **Kim's edits come first.** Before changing files, run `git status`; if a file you're about to change has uncommitted edits, stop and ask Kim. Make targeted edits, never whole-file rewrites; re-read a file right before changing it. Kim edits source files only (`site/`, `works/`, the hand-kept CSVs, docs); `outputs/`, `data/works.csv`, `TODO.md` and build fields are generated and get overwritten.
- Mark anything unresolved with `#TODO - <task>` in the work file.

## Enrichment routine

Cite Them Right 13th edition: no place of publication for books. Don't add a `#TODO` for a missing place.

Look each book up with the Books and citations MCP (LC record first: it gives ISBN, LCCN, publisher and place). Write checked records to `data/enrichment/<date>-books-batch-N.json`, then run `python3 scripts/enrich-batch.py <file>` and `python3 scripts/build.py`. Never write an ISBN, publisher or date from memory; if it can't be confirmed, add a `#TODO` note.

## Pitfalls

- **`TODO.md` is generated** by `build.py` (via `scripts/todo.py`) from the Notes sections only. Close an item by deleting its `#TODO` line in the work file. Its obsidian:// links use `OBSIDIAN_ROOT` in `rl.py` (the Mac path) and only open if this folder sits inside an Obsidian vault. A copy of the list (7 Dec) is in Workflowy under Dev > dt-knowledge-base; it does not update itself.

- **`enrich-batch.py` ignores `series`.** Set it by hand afterwards (done for *Jeff Wall: Picture for Women* → `afterall-one-work`).
- **Ebook ISBNs:** Google Books and some LC records give ebook ISBNs (Routledge 97813…, Bloomsbury pub-date records). Flag with `#TODO` rather than link them.

- **Network:** the Linux shell on Kim's Mac (device_bash) and the cloud container both had no internet. Anything that downloads (covers, LC records) has to be run by Kim in her own Terminal via `scripts/get-covers.sh`.
- **lccn.loc.gov** often answers with an HTML "No Connections Available" page instead of XML. The script detects this and retries only those on the next run.
- **The Books MCP flattens LC headings** into separate terms ("Art, Modern; Philosophy"). Whole headings come only from the MODS records via `update-lc-subjects.py`.
- **Google Books** sometimes returns ebook ISBNs; check for a print record (LC records with a page count are print).
- **Deleting files** in connected folders needs Kim's permission in this setup; prefer not to create temporary files there. Files to delete go in `_to_delete/` (currently 7 stale work-file copies from a rename on 2026-12-07); Kim can empty it.
- **Obsidian inbox:** processed clips are moved to `_inbox/reading list/_done/` rather than deleted.
- **Check covers by eye before publishing.** Open Library sometimes returns a blank or a scanned text page. Move a bad one to `sources/covers-rejected/` (and `outputs/covers-rejected/`) so `get-covers.sh` skips it, and add a `#TODO` to the work.
- `build.py` rewrites only the build fields in frontmatter (`score`, `mentions`, `agreements`, `lists`, `platforms`, `venues`, `topics_suggested`) and the generated block; `update-lc-subjects.py` rewrites a work's whole frontmatter (key order follows `FIELDS` in `scripts/rl.py`).

## Next steps, in Kim's order of interest

**After new books are enriched:** Kim runs `bash scripts/get-covers.sh` (the shells Claude uses have no internet), then `python3 scripts/update-lc-subjects.py`, then commits and pushes; the page rebuilds itself.

0. ~~Process the 60 new thread clips~~ Done 2026-12-05. Unresolved items are marked `#TODO` in their work files (`grep -l '#TODO' works/*.md`).
1. ~~Re-run the LC download~~ Done 2026-12-04: all 39 LC records whole, page republished.
2. ~~**Enrich the remaining books**~~ Done: all 556 books enriched. Earlier notes kept for reference: Batches 1 to 11 done (10 and 11 on 2026-12-07; 85 books). Next: five books are ready, in title order: 'Wyeth at Kuerners', 'You Are an Artist' (Green), 'You Are Here' (Kholeif), 'You See I Am Here After All' (Leonard), 'Your Brain on Art' (Magsamen). After that only skipped books remain. Skipped (need a human to identify the book or pick an edition; each has a #TODO): the earlier list (Bill Traylor monograph, Catholic Tastes, Cinema 2, Dansaekhwa, Hockney autobiography, Wojnarowicz diaries, For Dummies, Doré, Eco-Visionaries, Egon Schiele, Fifteen Pictures, Give My Regards to Eighth Street, High Art Lite / Blimey!, Hokusai Manga, Ithell Colquhoun, Marjorie Cameron, Max Beckmann letters, Paul Klee letters, Nina Chanel Abney, Taschen 'Sculpture', Diamond Sutra, Symposium, Supervision, Talking Art 2, Sega Mega Drive/Genesis, The Art Book for Children, Tender Buttons, Ethics of Ambiguity, The Big Idea, The Evolution of Mimi, The Experimenters) plus, from batch 11: The Vimalakirti Nirdesa Sutra (pick a translation), Tracey Emin's writings (which book?), Thin Places (Karpowicz: no record), Who's Afraid of Contemporary Art? (no author).
   - Batch 10 and 11 notes: titles corrected for 'The Organic Line' (now 'Toward a Topology of Modernism'), 'The Yes of the No' (was 'The Yes and the No'), 'Time Within Time', 'Wendy' (Walter Scott), 'Writings / Schriften' (Martin); creators corrected for Eno ('Bette Adriaanse'). Records with no usable ISBN get an Open Library works link only and a #TODO: Wilde, Christle, Groom, McLuhan (Medium is the Massage), Trend, Eno, Fox, Martin. Open Library-only or Google-only records flagged: Small, Gnyp, Hodge, Steyerl, Cocker, Flusser, Aranda et al., Vitamin V. Hudek has no LC record. 'The Short Story of Contemporary Art', 'Wendy' and others are US/Canadian or Google-sourced editions, which is fine under the new policy.
   - Batch 7 and 8 notes: most are US editions with a `#TODO` asking for a UK print edition. Several have only an Open Library record (Poor Artists, Campany, Cotton, Dvořák and Parikka, Hershberger, Hickey's Pirates and Farmers, O'Connor, Weber, Martínez Celaya, Sybil Andrews), each flagged. For translations (Kristeva, Bachelard) `year` is the first English edition.
3. **Enrich other types** via Wikidata (connector available): artists and writers (dates, nationality, description, Wikipedia/site, Getty ULAN id); films (year, director, where to watch); articles via Crossref (DOI); websites and organisations (URL, one line).
4. ~~**Topics.**~~ Done 8 Dec (night): topics applied and Topic filter added; see LOG. Earlier notes: All 50 in `data/topics.csv` marked `agreed` (8 Dec). Claude drafted topics for every work (from description, LC subjects and list context, not just `topics_suggested`) into `review/topics-on-works-2026-12-08.md`, with a list of possible gaps in the topic list at the top. Kim edits that file; then run `python3 scripts/apply-topics.py review/topics-on-works-2026-12-08.md` (`--dry-run` first; works that already have topics are skipped unless `--replace`), then `build.py`. Tested on a copy: 1,009 works change, a re-run changes nothing, build is clean. Next after that: add a Topic filter to the page (data.json already carries topic labels; the filter will want ids and facets too).
4a. **Curated lists:** Ruskin 2024, Modern Art Oxford, RA, Contemporary Art Issue and Goodreads done 9 Dec (see LOG). Still to come: Ruskin BFA 1994 (then set `edition_of` on `ruskin-school-of-art-2024`). 326 new works enriched 9 Dec; 38 of the last 43 artists done the same night (batch 13). Five artists left, each with a `#TODO` saying why.
4b. **Home page** for mildlydiverting.github.io linking to each project (reading list, arena-toolkit).
5. **UK editions** for the first 42 where one exists.
6. Once the inbox routine has run once or twice, turn it into a saved skill ("process the reading list inbox").

## Processing a new Reddit thread (for the model doing it)

1. Read the clip in `lists/_inbox/`. Its Reddit id is in the `source:` link (`/comments/<id>/`). If the id is in `data/lists.csv`, stop: already done.
2. If the subreddit has no row in `data/venues.csv`, add one (`r-<subreddit>`, platform `reddit`, scored `yes`). Add a row to `lists.csv` (venue, title, question from `description:`, posted, url, file name, mode `crowd`, topics from `data/topics.csv` if the question names a subject).
3. Read every comment. For each work named: find it in `works/` by id, title or `aliases`; append a row to `mentions.csv` (`mention_id` = `<list_id>-<nnn>`), putting agreeing usernames in `also`. Count works the OP names in the question, with `recommended_by` = `OP (in question)` and `in_question` = `yes`.
4. New works: create `works/<id>.md` with `status: to enrich`, the same section layout as existing files, and any variant names in `aliases`.
5. Move the clip from `_inbox/` to `lists/`.
6. Run `python3 scripts/build.py`, fix anything it lists, and tell Kim what was added and what you couldn't match.

## Edition and link policy (from 7 Dec, applies to batch 10 onwards)

- US editions are fine to cite. Don't add a "UK print edition not found" #TODO.
- A working link matters more than the edition. Where Open Library has a works page (`/works/OL…W`), link that in preference to an edition page or a Bookshop.org ISBN URL.
- Only link a Bookshop.org URL if the ISBN is confirmed in a catalogue; many existing ones 404.
- Later task: check every Bookshop.org link in `works/` (many 404). Script ready: `python3 scripts/check-bookshop.py` (run on the Mac; slow, random 10–30 s gaps and long breaks, resumable; report in `outputs/bookshop-check.csv`, changes nothing). Bookshop blocks the plain script (403, tried 9 Dec), so use `python3 scripts/check-bookshop.py --browser`: it writes `outputs/bookshop-check-browser.js` to paste into the console of a uk.bookshop.org tab (same pace, resumes, downloads `bookshop-check.csv` for `outputs/`).
