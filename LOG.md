# Log

Newest first. One entry per working session.

## 2026-12-21 — enrichment pass and todo clean-up

- Enriched 266 books (batches 30 to 34), 67 people and the Group of Seven (people-15, batch 36), and 72 films, websites, articles, series, organisations and the podcast (batch 35). Sources are named in each work's Notes.
- Todo fixes: 22 catalogue checks resolved (batch 37); 19 loosely named works identified and enriched (batch 38), including Stein and Cooper, whose details had been written from memory and are now checked against LC records.
- Corrections: titles or creators fixed for *Inspirations* (Apted), the Allee Willis film (Spraic), *Swamp Dogg* (third director), *Civilisations*, Obelisk Art History, Ex-Puritan's "On Reading and Feeling" (Stagg), *Final Fantasy Ultimania Archive*, EDAYA, *Alfred Leslie: The Killing Cycle*, *Chinese Painting*, *Chinese Bronze Ware*, *Je Suis le Cahier*. Old titles kept in `aliases`.
- 13 superseded `#TODO` lines removed (including `alvarez-dopico`, now identified). 39 works that could not be identified got a `#TODO - Kim: …` note with candidates.
- Build clean: 1,954 works, 2,781 mentions, 201 lists; 93 still to enrich. Not committed.

## 2026-12-20 (night) — new Reddit clips processed (33 threads)

- Processed all 33 clips in `lists/_inbox/`: 32 r/ArtHistory, 1 r/ContemporaryArt (`1y7us5n`). Clips moved to `lists/`. r/ArtHistory venue already existed.
- 262 mentions added; 182 new work stubs (`status: to enrich`): 139 books, 15 artists, 11 articles, 8 websites, 4 films, 3 series, 1 podcast, 1 writer. 51 carry a `#TODO` in Notes.
- Same decisions as the earlier 20 December entry: no repost pairs in this batch (every thread has a different id and OP), so nothing counted twice; commenters who named only an author got a specific book (Ross King, Miranda Green, Kellie Jones, Shawn Michelle Smith, Wölfflin, Panofsky, Winckelmann, Barthes, Goswamy, Sister Wendy, Robert Hughes), with the guess recorded in the mention and a `#TODO` on new stubs where it is a best guess; unidentified items flagged (Velázquez and Nussbaum biographies, the textbook in an image in `1toog2r`, the Weimar title, Mucha's writings, Viaja Clemons, the de Kooning drawing book).
- Kim's own comment in `1y7us5n` (mildlydiverting) is three genuine book recommendations (Ball, Kaupelis, Maslen), not a pointer to the reading list, so it is counted like the `1v0mi62` ones.
- Not added: generic subjects with no specific work (pre-Raphaelites, Symbolism, photorealism as movements; Fluxus; Great Courses; used bookshops); the OP's own "books I own or have read" in `1uib488` and `1xd95dm`; Galler (a commenter's own app, `1y7652x`); the NYT review in `1yfl4mt`; a deleted comment with no named book (`1u1buss`).
- Jon-A's list of artists whose drawing books he owns (`1uib488`) is added as eight artist mentions (Picasso and Guston already existed).
- Fixed `data/venues.csv`: the r/characterdesign description had an unquoted comma, so the row had 8 fields. Line endings in the three data CSVs are back to CRLF (match HEAD).
- Build ran clean: 1,955 works, 2,781 mentions, 201 lists.
- `outputs/_batch_data.py` holds the data for this batch (generated folder; safe to delete).

### Later that night: duplicate check and first enrichment

- Compared every `to enrich` stub with all existing works (title, aliases, creator). One true duplicate: `vitamin-d` merged into `dexter-vitamin-d` (the mention moved; the stub file is in `_to_delete/`). Works now 1,954.
- Left alone, each a different book or too vague to merge: `anatomy-artists` and `anatomy-artists-2` (generic titles, no author), `marshall-anatomy-for-artists` (1878 RA Schools book), `guston-retrospective` (an earlier catalogue per Jon-A).
- Books batch 29 (`data/enrichment/2026-12-20-books-batch-29.json`): Abel and Madden, Adler and Viéville, Alpers, Ames-Lewis, Armit, Aston. Details from Library of Congress records. 366 book stubs remain.

## 2026-12-20 — new Reddit clips processed (46 threads)

- Processed all 46 clips in `lists/_inbox/`: 42 r/ArtistLounge, 2 r/ContemporaryArt, 1 r/characterdesign, 1 r/ArtHistory. Clips moved to `lists/`.
- New venues (scored): r/ArtistLounge, r/characterdesign, r/ArtHistory. These skew to how-to-draw, anatomy and colour books rather than contemporary art.
- 532 mentions added; 341 new work stubs (`status: to enrich`): 232 books, 47 artists, 27 films, 12 series, 11 websites, 6 organisations, 5 writers, 1 movement.
- Matched to existing works where possible, including misnamed ones (The Creative Way is The Creative Act; "Aimee McNamee" is McNee).
- 1y9bqwj is a repost of 1y404k3 by the same OP: the OP's own list is counted once, in 1y404k3. The repost keeps only commenters' mentions.
- Kim's own comments (mildlydiverting, in 1yovwo7 and 1v0mi62) were left out so the Reddit score isn't inflated.
- Not added: generic names with no specific work (Bammes, Bluey, unspecified Eisner and Loomis or Bridgman), and game art books named only as games.
- Unidentified creators or titles carry a `#TODO` in Notes (Stonehouse's Anatomy, Sculptor's Guide to Anatomy, Dark Inspiration, How to Think When You Draw, From Nothing Something and others).
- Build ran clean: 1,772 works, 2,509 mentions, 168 lists.
- Follow-up the same night: added books for named-by-author-only mentions (Bammes, Eisner, Loomis, Bridgman) as extra mentions, and moved the generic "Andrew Loomis" entry onto *Figure Drawing for All It's Worth* (old stub in `_to_delete/`). New work: `eisner-comics-and-sequential-art` (best guess, flagged `#TODO`).
- Reviewed the 341 new stubs: renamed 25 ids that came out clumsy (publisher or "series" prefixes, a blank Cyrillic id), blanked placeholder creators, Ed Emberley is an artist, Blue Period is a book (manga).
- The three new venues' descriptions say they are a practical drawing-skills source apart from the contemporary-art core. Still scored; use the page's Source filter to separate them.
- Kim's own book recommendations in `1v0mi62` are now mentions (Tharp, Kleon x2, Cameron); her reading-list self-promotion is not. New work `kleon-keep-going`. Her "+1 for John Berger" in `1yovwo7` is still left out.

## 2026-12-13 (night) — to-do list: artists and websites pass

- Artists: added fuller descriptions for 11, with sources in each file's Notes (Deirup, Shen, Paloma, Markus, Carlson, Legler, Kantarovsky, Schmieg, Hunt, Berkery, then Nandi Loaf).
- Removed the old "check the name" lines for Deirup and Shen: both are identified.
- Websites: 4Columns closed in June 2026 and its link was wrong (now 4columns.org). Updated links for Universes in Universe, East Art Mags and Third Text; old links kept in Notes. Aliases: 4Columns.
- Confirmed still publishing: The Believer, October, Third Text.
- Still open: Juxtapoz and This is tomorrow (status), Deformal (founders), and sites that need opening by hand.
- Daily Lazy and M-kos marked as gone (Kim agreed); old addresses kept in Notes.
- TODO.md: 106 to 83.
- Kim ran get-covers and update-lc-subjects: 47 LC records and subjects added. New covers checked by eye; six blanks or text pages moved to `sources/covers-rejected/`. Old Hicks ebook cover moved to `_to_delete/`.
- Still to do: some older committed covers are blank placeholders.

## 2026-12-13 (night) — to-do list: books pass

- TODO.md 118 → 106. 17 books updated: publishers added, first years settled (Barcsay 1953, Hyde 1983), authorship of the Running Fence book settled.
- Cite Them Right 13th edition no longer asks for place of publication ([Westminster guide](https://libguides.westminster.ac.uk/referencing/faqs)), so those `#TODO`s are closed. Places already in citations are left alone.
- Hicks: ISBN was the ebook; now the Penguin 2026 paperback, 9781804950005. Its shop links are built from the ISBN and not tested.
- *Art Reboot*: gallery says 2022, Google Books says 2006 for the same ISBN. Left `#TODO`.
- Not committed.

## 2026-12-13 (later) — Kim's answers applied

- 16 works updated from the answers in their Notes: Benjamin Spiers (retitled), Robert Taplin, Claire Fontaine, Artists' Drawing Techniques, ArtLinkArt, the Art School Drive folder, Becoming Forest, Art Rooms (gone), Con.text (ceased), AIGA Eye on Design, The Third Rail, Art Handler, AAAARG (closed) and Collecteurs.
- Left open: Collecteurs (Kim said "maybe"). Kirsten Deirup and Hilda Shen still carry the old "check the name" line, for Kim to close.
- Not opened: art-handler.com, the Monoskop AAAARG page (blocks automated access).
- Batch 28 committed (faed9bc). These changes committed after it; nothing pushed.

## 2026-12-13 (evening) — batch 28: the last six

- *Art Reboot* is now a book (`2026-12-13-books-batch-28.json`): creator Hugh Moss, `isbn` set by hand, so no shop links were built.
- Dennis Scholl, Eric Hancock, Felipe Gómez and Toshio Ebine enriched (`2026-12-13-people-14.txt`), using the links Kim added to their notes. Sa Rom Yeoug is still not identified and is the only work left `to enrich`.
- Next: Kim's answers sitting under `#TODO`s or in Notes are not yet applied (e.g. Benjamin Spiers, Robert Taplin, The Third Rail, AAAARG, Art Rooms, AIGA Eye on Design, Collecteurs, con-text).
- Batches 26 and 27 committed (b951c03). Push failed from Claude's shell (no access to GitHub).

## 2026-12-13 — batches 26 and 27: essays, films, two series

- Batch 26 (`2026-12-13-batch-26.json`): 28 articles and essays enriched.
- Batch 27 (`2026-12-13-batch-27.json`): Almarcegui film, MoMA's channel, Taschen *Art Now*, Phaidon *Vitamin*. The five Vitamin volumes already had `series` set. Somaini has a `doi`.
- Not opened: both YouTube links (Almarcegui, Cooper Hewitt; fetch service limit), the SMH page (Spirovski; blocked), the Stiles and Rosenberg PDFs, the Weitz PDF (returned nothing), the MoMA channel. JSTOR and Harper's links not checked. Ukeles and Laocoon PDFs are unreadable scans.
- Left `#TODO` in Notes: Burbridge, Gómez-Peña, Kelley, Puccio, Rosenberg, Stiles, Spirovski (date: 25 July in the citation, 9 June in the link), Greenberg (end page), Vitamin (first year), Cooper Hewitt (link).
- Still `to enrich`: *Art Reboot* and 5 artists.

## 2026-12-11 (evening) — enriched the new books

- 61 of the 62 new books enriched from catalogue records (Library of Congress and Open Library via the Books MCP): batches `2026-12-11-books-batch-16.json` (19: Ruskin 2019 and 2026, Warwick, the 1994 list) and `-17.json` (42: UCA, plus Bryson and Clark). ISBNs, LCCNs, publishers and places come from the records; descriptions are in our own words.
- Where the list's ISBN pulled a different edition's record, the catalogue ISBN is used and the difference is in Notes (Moran, Jones, Bennett, Fried, Cheetham, Kompatsiaris). *Decolonizing Nature* is by T. J. Demos (LC 2016446354). *The Lure of the Object* is edited by Stephen W. Melville.
- Left `#TODO`: Hicks (publisher), Barcsay (first year), Tisdall (publisher), O'Doherty *Running Fence* (editor and publisher), Pevsner (still `to enrich`: the Warwick title matches no catalogue record; probably *An Outline of European Architecture*).
- Places not in a record use the publisher's home town (marked in Notes). Not yet done: 7 films, 7 articles, 4 websites and 2 organisations from this import.
- Ran `build.py`: no problems; TODO.md 142 items.
- 13 December 2026 (batch 24): enriched 25 organisations and 8 podcasts from official sites, Wikipedia and press (33 works). Reddit-sourced entries only; the older articles (29), films (36), podcasts-with-no-link and series (2) still to do. Acrylics: publisher found (GMC Publications), reclassified from 'needs you' to a catalogue check.
- 13 December 2026: Kim's answers applied (Becoming Forest Summer page, Nochlin first publication, UbuWeb restart, ways-of-seeing.com, Collings links OK). `works/deformal.md` reworked from Kim's edit (De:Formal, Instagram link, old site 404) and committed with her go-ahead. Ruskin 2019 pairings checked against the PDF: correct.
- Batch 22: Arts Catalyst Becoming Forest. Every work from the Ruskin, UCA and Warwick import is now enriched.
- Batch 21 (`2026-12-13-batch-21.json`): websites (New Exhibitions, UbuWeb Kaprow, Oxford Art Online), ICA, the Afterall One Work and Whitechapel Documents series, and Nochlin enriched. Berger gets Mike Dibb's page. ubu.com blocks automated checks; the mirror was checked instead.
- Batch 20 (`2026-12-13-batch-20.json`): Kim supplied the missing details. Foster (Throwing Like a Girl chapter), Fraser (October 80, 1997), Lockard (Art Documentation 2013), Wood (Sculpture Journal 18, 2009), Film Montage (OU 1993, Cooper/Fer), Elkins lectures, the Plexifilm DVD, the Running Fence book (LC record), and Pevsner retitled to *An Outline of European Architecture* (the id keeps the old title). Viewing links added for Berger, Collings and TateShots. BBC page for Ways of Seeing unchecked (blocked).
- Batch 19 (`2026-12-11-films-batch-19.json`): six UCA/Reddit films enriched (Abramović, Valley Curtain, Running Fence, This Is Modern Art, Ways of Seeing, TateShots). Not found: Film Montage, Concepts and Problems lecturer, the Christo 5-film DVD.
- Batch 18 (`2026-12-11-articles-batch-18.json`): four UCA articles enriched (Krauss, Buchloh, Morris, Charlesworth in ArtReview). Still `to enrich` from this import: 3 UCA articles with unfound authors (Throwing Like a Girl chapter, October "What's Intangible…", Art Documentation "Outside the Boundaries"), the Sculpture Journal article, Nochlin, the 7 films, 3 websites, ICA, the two series, Pevsner.

## 2026-12-11 — inbox: six Ruskin lists, UCA Fine Art, Warwick History of Art

- Eight curated lists, all unscored. Ruskin BFA freshers' lists for 2019, 2020, 2021, 2022, 2023 and 2026 (`ruskin-school-of-art-<year>`; each `edition_of` the year before, 2026 → 2024). New venues: `uca` (University for the Creative Arts; a Talis export of 87 rows, no authors) and `university-of-warwick` (History of Art suggested reading, 11 books). Transcripts in `lists/<list_id>.md`; originals in `lists/_originals/` named by list id. The inbox is empty.
- 176 mentions and 76 new work files (`status: to enrich`): 57 books, 7 films, 7 articles, 4 websites, 1 organisation. Library-list items with the same work in several rows (Ways of Seeing episodes 1 to 4, TateShots x5, Notes on Sculpture x3, the Space, Site, Intervention duplicate) are one mention each. The Joselit chapter is noted on Art Since 1900; 'The Crux of Minimalism' is filed under *The Return of the Real*.
- UCA authors came from Open Library records found by ISBN (the export has none). Where the ISBN pulled a different edition's record, or the record looked muddled (Interdisciplinarity, The Lure of the Object, Decolonizing Nature, Running Fence book), the work has a `#TODO`.
- Mapped to existing works: UbuWeb → `ubuweb-film` (as for Ruskin 2024; the lists mean the whole site); 'ArtNet' → `artnet-news` (`#TODO` in the mention: may mean the Artnet database).
- Ruskin 2019 clip had lost its table layout; authors and titles were paired in alphabetical author order (matches the publishers). 2023 clip has the list only, no letter.
- Ran `build.py`: 1,427 works, 1,969 mentions, 121 lists, 9 venues; no problems. Kim's uncommitted edit to `works/deformal.md` untouched. Not committed.
- Later the same day: Ruskin 1994 list added from Kim's typed list (8 entries, no original file; compiler unknown). 5 new works (Barcsay, Bryson, Nead, Clark *The Nude*, and a Gombrich writer entry because no title was given). Edition chain now 1994 → 2019 → 2020 → 2021 → 2022 → 2023 → 2024 → 2026 (set 2019 and 2024 `edition_of`).

## 2026-12-09 (evening) — Bookshop link check results

- Kim ran the browser version over all 469 links (`outputs/bookshop-check2.csv`): 415 ok, 39 dead, 15 "Failed to fetch".
- Dead links: new editions from Kim's Bookshop searches for *Salt Slow* (Picador 2020 pb) and *Fashion at the Edge* (Yale 2023), both checked on Open Library; isbn, citation, Bookshop and Amazon links updated. Adams *The Negative* now links to Kim's Bookshop page for a different edition, with a `#TODO` to find its ISBN. Kim's *Vitamin D3* link is a different book, so not used. The other 36 dead links removed (ISBN and Amazon kept), with a dated note in each work.
- The 15 fetch failures were not judged; see HANDOVER.
- Ran `build.py`: no problems; TODO.md 101 items. Not committed.

## 2026-12-09 (afternoon) — websites; Bookshop link checker

- New `scripts/check-bookshop.py`: checks every Bookshop.org link slowly (random 10–30 s gaps, 2–5 min breaks every 15–30 requests), backs off on 429, stops if blocked, saves after each link to `outputs/bookshop-check.csv` so it can resume. Tested against a fake local server only (no internet here). Bookshop refused it with 403 on Kim's Mac, so added `--browser`: writes a script to paste into a uk.bookshop.org tab's console (tested in Node with a fake fetch).
- Enriched all 56 remaining websites (`2026-12-09-websites-02.json`); every link opened on 9 Dec except AAAARG, UbuWeb Film, UV Production House and the NYT column page (blocked automated access; `#TODO` on each). `enrich-batch.py` now sets `url` too.
- Flagged: four sites that may have stopped publishing, *Art Reboot* filed as a website but is a book, k-punk.org is a mirror. See HANDOVER.
- Ran `build.py`: no problems; TODO.md 100 items. Not committed.

## 2026-12-09 (night, later) — the last 43 artists

- Committed the uncommitted 9 Dec import first, at Kim's request (one commit, not pushed).
- Wikidata text search found Basil Kincaid, Judie Bamber, Matthew Ronay, Lizzie Fitch and Robert Taplin. 33 more from one web source each (gallery, institution or artist's site), every link opened on 9 Dec; source in each work's Notes. Applied with `enrich-people.py` (`2026-12-09-people-13.txt`, 38 people).
- Titles corrected for Judie Bamber, Matthew Ronay, Lizzie Fitch (old spellings in `aliases`).
- Left `to enrich` with a `#TODO`: Dennis Scholl, Felipe Gómez, Eric Hancock, Toshio Ebine, Sa Rom Yeoug. Flagged to confirm: Robert Taplin, Benjamin Spier(s), Lena Becerra.
- Ran `build.py`: no problems; TODO.md 89 items. Not committed.

## 2026-12-09 (night) — enriched the new works

- Books: all 66 new books and 2 articles enriched (`data/enrichment/2026-12-09-books-batch-12` to `-15.json`), checked against LC, Open Library and Google Books via the Books MCP; Open Library works links set by hand after `enrich-batch.py`. No ISBN for Agee, Delacroix, Leonardo and Vitamin Ph; Koerner's *Monstrance* has no catalogue record (needs Kim). Gaps marked `#TODO`.
- People: 144 artists enriched from Wikidata (`2026-12-09-people-11.txt`, `-12.txt`; nationality, dates, ULAN, Wikipedia, site), with a Source line in each. Hilda Shen and Kirsten Deirup turned out to be real artists on Wikidata. Wikidata exact-label queries missed some people who are there (David Salle, Inka Essenhigh), so the 43 left may include more.
- Websites: 62 enriched (`2026-12-09-websites-01.json`); each link checked on 9 Dec with WebFetch where possible, status in Notes. Defunct or stale: Daily Lazy (domain for sale), M-kos (maintenance page), Art F City (archive since 2021), Arts.Black (2021), Canadian Art (stopped 2021), This is tomorrow, Randian, MARCH. a-n now trades as Artists Now (link updated). No link and not checked: The Third Rail, Deformal, Art Handler, Tessarae Press, Collecteurs.
- Other: A Brush With (podcast), 3 Modern Art Oxford videos, 3 organisations/quilts (`2026-12-09-other-01.json`).
- Still `to enrich` from this import: 43 artists with no Wikidata match (need a web source each). Ran `build.py`: no problems; TODO.md 83 items.

## 2026-12-09 — inbox: 6 Reddit threads and 5 curated lists

- Six new r/ContemporaryArt threads: two on art news sources (6kmwck, kczmjv), one list of online resources (1011tg7) and three on favourite artists (8j8ytz, 4dszl6, 1gamzu2).
- Five curated lists, all unscored, each with a new venue: RA Schools students' 12 books (`royal-academy-2019`), Ruskin BFA 2024 (`ruskin-school-of-art-2024`; `edition_of` left blank until the 1994 list comes in), Modern Art Oxford's Tender Grounds lists (`modern-art-oxford-2024`), Contemporary Art Issue's guide for self-taught artists (`contemporary-art-issue-2023`) and a Goodreads list of artists' writings (`goodreads-2020`). New platform value `goodreads`. Transcripts in `lists/<list_id>.md`; clips in `lists/_originals/`.
- 439 mentions; 326 new work files (`status: to enrich`): 187 artists, 68 books, 62 websites, 3 organisations, 3 films, 2 articles, 1 podcast. Topics left empty on new works; list topics show as `topics_suggested`.
- Names corrected from obvious misspellings, with the spelling used kept in `aliases` (e.g. Pipilotti Rist, Anselm Kiefer, Celeste Dupuy-Spencer, Daniel Crews-Chubb). Four names not identified, each with a `#TODO`: Sa Rom Yeoug, Hilda Shen, Kirsten Deirup, Mathew Ronay.
- Matched James Kalm to the existing Loren Munk channel. Added aliases to 6 existing works. Vitamin D, Ph and C+ set to `vitamin-series` by hand.
- Left out: a commenter's own Substack, the "Mellow" break app, "Instagram", r/memes, "Kyle", an unreadable handle, and the group show "Close" (Modern Art Oxford viewing list). Artworks and exhibitions on the Modern Art Oxford lists were filed under their artist, with the work named in the context.
- Ran `build.py`: 1,351 works, 1,793 mentions, 113 lists from 7 venues; no problems. Obsidian clips moved to `_inbox/reading list/_done/`.
- Earlier the same night: "mildlydiverting > tools and toys" breadcrumb added top left of the page (`site/index.html`, `site/styles.css`).

## 2026-12-08 (night) — topics on works and Topic filter

- 50 draft topics agreed; 18 more added from Kim's answers to the gaps list (68 in all). New ids from Wikidata (AAT P1014, LCSH P244). `african-american-art` now in `african-and-diaspora-art`, `video-art` in `moving-image`.
- Claude drafted topics for all 1,025 works in `review/topics-on-works-2026-12-08.md`; Kim accepted them. Applied with the new `scripts/apply-topics.py` (1,022 works changed).
- Page: Kim asked for a calmer filter UI, so the Type, Source and Topic dropdowns became a Filters panel (closed by default) with clickable options and live counts. Topics are grouped by facet and can be combined (must match all). Active filters show as pills with Clear all. Each entry's Subjects box is now a grey bar that opens with "See all". Topic tags are a quiet grey fill (lighter in dark mode), black when that topic is chosen. `?topic=a,b` links. New LOCAL tokens `--chip` and `--filter-label`. `build.py` now writes `topics` (id, label, facet, broader) to data.json and `tids` on each work. Checked in a headless browser: no script errors.

## 2026-12-08 (late) — page structure and polish

- Page split into `site/` (`index.html`, `tokens.css`, `styles.css`, `app.js`); every CSS value now a token named after the mildlydiverting.com design system.
- Centred layout, Score eyebrow, bigger category tabs, full-width subjects box and mentions line, counts moved into the mentions line, copy-citation button, links open in a new tab, Safari dropdowns styled, focus-bar bug fixed.
- Kim's paths moved into a gitignored `config.toml`; README explains clipping straight into `lists/_inbox/`.
- Topic ids filled for 7 more topics from Wikidata.

## 2026-12-08 (night) — own repo

- Moved to `~/Development/dt-readinglist` as its own repo. Added a GitHub Actions workflow to publish the page to GitHub Pages. Candace Hicks venue now scored.

## 2026-12-08 (evening) — lists, venues and topics

- At Kim's request, generalised threads into lists so other reading lists (Ruskin BFA 1994 and 2024, gallery, RA) can come in. New `data/venues.csv`; `threads.csv` → `lists.csv` with `venue_id`, `mode`, `scored`, `edition_of` and `topics`; `mentions.csv` gained `section` and `position`; `threads/` → `lists/`.
- Score now counts scored lists only (Reddit; the Candace Hicks post is unscored until Kim says otherwise). 109 scores changed, all from Instagram mentions; Reddit-only works unchanged.
- Build writes `lists`, `platforms`, `venues` and `topics_suggested` into each work. Page gained a Source filter; `works.base` gained four views.
- Drafted 50 faceted topics from the 102 list titles (`data/topics.csv`, ids checked on Wikidata) and tagged 82 lists.

## 2026-12-07 (evening) — batches 10 and 11

- Enriched 85 more books ('The Family of Man' to 'Writings', in title order, skipping 'needs you' items): 40 in batch 10, 45 in batch 11. Data in `data/enrichment/2026-12-07-books-batch-10.json` and `-11.json`. Total enriched books: 508; 47 to go.
- Followed the new edition and link policy: US editions accepted; ISBN, publisher and place taken from LC first, then Open Library or Google Books; Open Library works pages used for links (set by hand after `enrich-batch.py`, which writes edition URLs); no Bookshop.org link without a catalogue-confirmed ISBN.
- Title corrections: *The Organic Line: Toward a Topology of Modernism*, *The Yes of the No*, *Time Within Time*, *Writings / Schriften*; creator corrections for Walter Scott and Bette Adriaanse.
- Enriched without an ISBN (no confirmed print record), each with a #TODO: Wilde, Christle, Groom, McLuhan (Medium is the Massage), Trend, Eno, Fox, Martin.
- Skipped with a #TODO: Vimalakirti Sutra, Tracey Emin's writings, Thin Places, Who's Afraid of Contemporary Art?.
- Added *Lee Lozano: Private Book 1* (was 'Private Notebooks'; Karma, New York; ISBN 9781949172072), noted as volume 1 of Karma's 11-volume Private Book facsimile series. Total enriched books: 509; 46 to go.
- `series` already set for Hudek, Groom and the two Vitamin books. Page not republished; covers for batches 10 and 11 need `get-covers.sh`.

## 2026-12-07 (afternoon) — batch 9

- Enriched 40 more books ('See/Saw' to 'The Ideology of the Aesthetic', in title order, with the Instagram additions). Data in `data/enrichment/2026-12-07-books-batch-9.json`. Total enriched books: 422; 133 to go.
- Series: *David Hammons: Bliz-aard Ball Sale* (Filipovic, 2017) set by hand to `afterall-one-work`; its title was corrected from 'Text on David Hammons' Blizzard Ball Sale'.
- Skipped for now (each needs a human or wasn't in the catalogues): Symposium, Supervision, Talking Art 2, Sega Mega Drive/Genesis, The Art Book for Children, Tender Buttons, The Ethics of Ambiguity, The Big Idea, The Evolution of Mimi, The Experimenters.
- Several records are Open Library only and flagged (Saltz, Liese, Szreder, Gerlis, Hergé, Knausgård).
- Page not republished; covers for batch 9 still need `get-covers.sh`.

## 2026-12-07 — batches 7 and 8

- Enriched 80 more books (batch 7: 40, the score 4 and 2 books then score 1 from 'A Field Guide to Getting Lost' to 'Our Band Could Be Your Life'; batch 8: 40, 'Oval' to 'See What You're Missing', plus four 'The…' titles). Data in `data/enrichment/2026-12-07-books-batch-7.json` and `-8.json`. Total enriched books: 382. The 75 Instagram works now come into the same order.
- Checked against the Library of Congress first, then Open Library and Google Books where LC had no record. No series applied to any of these 80.
- Title corrections: *Art and Mindfulness* is *On Art and Mindfulness: Notes from the Anderson Ranch*; *John Berger: Selected Writings* is *John Berger: Selected Essays* (Bloomsbury, 2001); *Press Play* is *Pressplay*; *Observation/Notation* has the subtitle *Selected Writings of Andrew Forge 1955-2002*; *Impro* and others gained their subtitles.
- Skipped three more that need a human: Lee Lozano 'Private Notebooks', Nina Chanel Abney 'Royal Flush', Taschen 'Sculpture' (each now has a `#TODO`). TODO.md now lists 146 items.
- Page not republished. Covers for batches 7 and 8 still need `get-covers.sh`.

## 2026-12-05 (midday) — batches 3 and 4, unattended

- Enriched 72 more books (batch 3: 37, B to D; batch 4: 35, D to H), same checks as before. Total enriched: 222.
- Corrections found: *Creative Practices for Visual Artists* is by Kenneth Steinbach, not Mary Stewart; *Contemporary Art* by César Aira is *On Contemporary Art*; Mondrian's writings are *The New Art—The New Life*.
- Three old books (Hatton x2, Lethaby) have no in-print edition, so no ISBN or shop links.
- Skipped 14 books that need a human to say which book is meant (listed in HANDOVER).
- `#TODO`s added where a publisher, date or ISBN couldn't be confirmed (search the works folder for `#TODO`).
- Republished the page text (version 1796473841-384c). Covers for batches 2 to 4 still need `get-covers.sh`.

## 2026-12-05 (night) — batch 2 and covers

- Kim ran `get-covers.sh`; 63 covers and 4 YouTube stills came back. Checked them on a contact sheet: refused 3 (Simulacra and Simulation, Postproduction, The Radicant: blank or a text page) and added `sources/covers-rejected/`, which `get-covers.sh` now skips.
- **Enrichment batch 2:** 45 score-1 books, A to B alphabetically. Same checks as batch 1. `#TODO`s for Danchev (print ISBN), Dewdney (which book), Burtynsky (publisher), Eimert (place), Brandon Taylor (which Art Today).
- Republished the page (version 1796442454-0a78).

## 2026-12-05 (late) — redesign, series, enrichment batch 1

- **Page:** category tabs (Read, Watch & listen, People, Resources); mentions folded into an accordion; shop links as outlined buttons; subjects in a soft boxout; Lucide icons in place of covers; 40 entries at a time with "Show more"; `#work-id` links show a work with its series or members. Intro now counts threads from the data.
- **Data model:** new `series` type and `series` field; `image_url` field; `CATEGORIES` in `rl.py`. Converted Whitechapel Documents, Vitamin and Art Now to series; added Afterall One Work.
- **Images:** `get-covers.sh` now also fetches `image_url` and YouTube thumbnails into `sources/images/`.
- **Enrichment batch 1:** the 63 books with score ≥ 2. Every ISBN, publisher and date checked against Open Library, LC or Google Books via the Books MCP; UK print editions where one was found. Descriptions in our own words. Three `#TODO`s left (Kandinsky date, Judd publisher, Broodthaers editors).
- Republished the page (version 1796439394-637a).

## 2026-12-07 — inbox tidy and Candace Hicks post

- Checked the Obsidian inbox: no new Reddit threads. Moved the 46 already-processed clips into `_inbox/reading list/_done/`.
- At Kim's request, processed the Candace Hicks Instagram post (`ig-DgijT2GxmGa`, 4 Dec 2026): her compiled list of 16 suggestions plus the comments. 109 mentions; 34 matched existing works, 75 new work files (`to enrich`). Commenters repeating a listed title count as agreements.
- Judgement calls: 'The Medium is the Message' → *Understanding Media*, kept separate from *The Medium Is the Massage*; the Grayson Perry Reith Lectures → *Playing to the Gallery* (the book of the lectures); 'anything by' Papanek, Weschler and Perloff → writer entries. Left out: general advice with no title, the BBC series and 'That Book' replies, and passing mentions of de Bono and Gombrich.
- Clip copied into `threads/` (original moved to the inbox's `_done/`). Ran `build.py`: 1,023 works, 1,352 mentions, 102 threads, no problems.

## 2026-12-07 — to-do list

- Added `scripts/todo.py`; `build.py` now writes `TODO.md` (78 items in three groups: needs you, covers, catalogue checks), each linked with an obsidian:// link.
- Added `#TODO` notes to the 11 skipped books that had none (e.g. Ithell Colquhoun and Marjorie Cameron biographies), so the list is complete.
- Fixed: duplicate TODO on *Art Today*; moved a TODO out of `mentions.csv` (mention 4mpazj-019) into the Smith work's Notes.
- Copied the list into Workflowy (Dev > dt-knowledge-base > r/ContemporaryArt reading list: to-dos).

## 2026-12-05 (evening) — enrichment batches 5 and 6

- Enriched 80 score-1 books, from *How Should a Person Be?* to *Optic Nerve* (`data/enrichment/2026-12-05-books-batch-5.json`, `-6.json`). Included four 'How…' titles before *How to Survive Modern Art* that earlier batches had passed over.
- Every ISBN, publisher and place checked in the Books and citations MCP (LC first, then Google Books, Open Library, Hardcover). Open Library was intermittently unreachable.
- Titles corrected from the catalogues: *Lateness and Longing* subtitle is *On the Afterlife of Photography*; Delacroix → *Selected Letters, 1813–1863*; Vasari → *The Lives of the Artists*; Leonardo → *The Notebooks of Leonardo da Vinci*; Ghirri → *The Complete Essays 1973–1991*; subtitles added to several others. Old titles kept in `aliases`.
- Set `series: afterall-one-work` on *Jeff Wall: Picture for Women*.
- 17 works carry `#TODO` notes (missing places, ebook-only ISBNs, UK editions not found, edition choices). Removed three earlier TODOs now settled (Kiki de Montparnasse, Only the Young, Delacroix).
- Skipped for a human to identify: Ithell Colquhoun biography, Marjorie Cameron biography, Max Beckmann letters.
- Ran `build.py` (no problems listed). Page not republished; covers for batches 2–6 still need `get-covers.sh`.

## 2026-12-05 — 60 new threads

- Processed the 60 clips in `threads/_inbox/` (none already in `threads.csv`). Added 60 threads, 741 mentions and 519 new work files (`status: to enrich`), then moved the clips into `threads/` and ran `build.py` (no problems listed).
- Matched to existing works where the title or person was already there (e.g. Seven Days, Ways of Seeing, Art in Theory, Vitamin books).
- Counted lists of names in full, as before: e.g. the 57 artists in `1w5ega5`, the short-story writers and poets in `uorb93`, 15 drawing and design books in `1hhq0j0`. Names OP gave in a later reply (immersive artists in `1jij6hu`) are marked `OP (in question)`.
- Left out: a reply flagged in-thread as a bot (`1xdtjhx`: Ways of Seeing, The Great Women Artists podcast); unlabelled share or YouTube links (`1oac3fx`, `1jij6hu`); gallery and museum visiting tips with no reading (`91qqv7`, `k1j0hy`); movements and concepts (YBAs, hauntology, posthumanism); jokes.
- Guessed titles or authors from partial names are flagged `#TODO` in the work file's Notes.
- Republished the page (version 1796433999-1158); only `data.json` changed.
- Fixed in passing: Katy Hessel's book is *The Story of Art Without Men* (one commenter called it "History").

## 2026-12-04 (late) — LC headings and inbox script

- Kim re-ran `get-covers.sh`; all 39 LC records now whole. Ran `update-lc-subjects.py` and `build.py`; republished the page (version 1796424973-7c1e).
- Added `scripts/pull-inbox.py` to move new clips from the Obsidian inbox into `threads/_inbox/`. A dry run found 60 new threads waiting.

## 2026-12-04 — first build

**Extraction**
- Read 48 clipped files from the Obsidian inbox (`art-reference/_inbox/reading list/`). Used 41 Reddit threads (r/ContemporaryArt).
- Left out: two exact duplicates (`Books on contemporary art 1.md`, `Recommended reading to prepare for studio MFA programs? 1.md`), an empty `Untitled.md`, and four non-Reddit files at Kim's request (`art-school-folder-files.md`, `art-without-a-degree-reading-list.md`, the CAI "Best Books for Self-Taught Artists" article, the Goodreads "Top Artist's Writings" list).
- Extracted 502 mentions of 428 distinct works by reading every comment by hand, including works named by the person asking (`OP (in question)`), e.g. the 35-book photography list in thread `1g0vlwh`.
- The thread `1nto5hz` ("I don't have art degree…") was a raw web clip without a `## Comments` section, so it was cleaned and read separately.

**Scoring**
- Kim asked for agreements to count: score = mentions + agreements. 41 agreements were identified by hand (replies like "second this", "came here to say this", "a classic!", or a second person independently naming the same work in the thread). Thank-yous from the OP and praise for a whole list were not counted.

**Enrichment (42 books with score ≥ 2)**
- Added year (first publication), description, why it matters, Harvard citation, Bookshop.org / Amazon UK / Open Library links, BISAC subjects (Google Books), LC subject headings (Library of Congress).
- Book lookups ran through the Books and citations MCP. Open Library and LC were unreachable for the first hour (fetch failed), so editions were first matched on Google Books, then re-checked against Open Library and LC once they came back. Corrections made then: *Hold Still*, *Listening to Images* and *Shooting for Change* swapped from ebook to print ISBNs; citation fixes for *Art in Theory 1900–2000* (Malden, MA), *Seeing Is Forgetting* (2009), *Philosophy of Andy Warhol* (2006 Harcourt), *Sculpting in Time* (1989), Cellini (New York), *Shock of the New* (updated and enlarged edn), *Art of Cruelty* (2011), *Contemporary Art Decoded* (London: Tate).
- Two remembered ISBNs turned out wrong when verified (*Hot, Cold, Heavy, Light*; *From Bauhaus to Our House*): every ISBN must be checked against a catalogue, never written from memory.

**Covers and LC records**
- Artifact pages block remote images, and neither the cloud container nor the device shell has network access, so Kim ran `get-covers.sh` in her own Terminal. All 42 covers downloaded (Vibrant Matter's is a title-page scan). 28 of 39 LC records came back; lccn.loc.gov answered "busy" for 11.

**Outputs**
- A Claude Sheet (now stale, see HANDOVER) and a web page artifact in the mildlydiverting.com design system, with covers.

**Project folder**
- Moved to files-as-master: one Markdown file per work in `works/`, mentions in `data/mentions.csv`, threads in `data/threads.csv`, everything else built by `scripts/build.py`. Seeded from `data/_seed/seed-2026-12-04.json`. Build checked to be idempotent (second run changes nothing).

## 2026-12-07 (evening) — TODO consolidation

- Added `#TODO` notes to the ten skipped books that lacked one (Symposium, Talking Art 2, Sega Mega Drive/Genesis, The Art Book for Children, Tender Buttons, The Ethics of Ambiguity, The Big Idea, The Evolution of Mimi, The Experimenters, The Diamond Sutra).
- `scripts/todo.py`: TODO.md is now one flat A–Z list, one entry per work with its tasks beneath, "needs you" items marked; widened the "needs you" patterns. 194 items in 180 works.
- Workflowy snapshot under Dev > dt-knowledge-base replaced with the 194-item list (grouped: needs you, UK edition to find, other checks).

## 2026-12-08 — needs-you tidy, TODO clean-up, Bookshop link check

- Tidied the 59 "needs you" works Kim had filled in (first listed edition as main, others in Notes). Split Collings "High Art Lite / Blimey!" into two works (Stallabrass 2006; Collings 1997) and updated `data/mentions.csv`; old file moved to `_to_delete/`.
- Cleared about 45 catalogue TODOs by checking the MCP and publisher pages (translators for Kristeva, Bataille, Dalí, Tolstoy, Agamben; Guibert edition; UK editions for Heti, Paul, Wilk).
- Tested every Bookshop link: 118 swapped to a working ISBN, 145 with no Bookshop edition lost the link. TODO.md: 34 items, none needing Kim.
- Enriched the last five books (Wyeth at Kuerners, You Are an Artist, You Are Here, You See I Am Here After All, Your Brain on Art), so every book is enriched. Wyeth, Kholeif and Leonard have no Bookshop edition.

## 2026-12-08 — people pilot (10)

- Enriched Hickey, Foster, Greenberg, Bourriaud, Bishop, Steyerl, Walker, Basquiat, Nauman and Ukeles. Facts from Wikidata and English Wikipedia; official sites opened where one was found.
- New fields for people: `born`, `died`, `nationality`, `wikipedia`, `wikidata`, `ulan` (see SCHEMA.md). `url` is the official site. The page shows nationality and life dates, and a Wikipedia button.
- Artist icon is now Lucide `user-round`; writers keep the pencil.
- Watch for name clashes (Hal Foster, Dave Hickey, Dan Graham). Wikidata gives 1940 for Hickey; obituaries give 1938.
- Waiting for Kim to look before enriching the other people. Page not republished.
- Page now renders *italics* in descriptions (asterisks were showing).

## 2026-12-08 — the rest of the artists and writers

- Enriched 263 more people (`data/enrichment/2026-12-08-people-01.txt` to `-09.txt`, applied with the new `scripts/enrich-people.py`). 23 are left, each with a `#TODO`.
- Sources: English Wikipedia introductions and Wikidata, read through their APIs from a browser tab; six harder names by web search. "Why it matters" lines are our own judgement on top of those introductions, plus thread context. Not individually fact-checked beyond that.
- Check: birth and death years and ULAN ids for all 266 people with a Wikidata id match Wikidata, except Hickey (1938, deliberate), Matthew Fuller (Wikidata's 1950 left out as doubtful) and Plato (BC dates in the description). All 259 Wikipedia links resolve to the right item.
- Official sites: only checked that the server responds, not what the page shows (the pilot's four were opened). Seven did not respond and were moved to `#TODO`. Gallery pages were not used as official sites.
- Eight entries rest on Wikidata and thread context only, and say so in a `#TODO`.
- TODO.md items now carry both a [[wikilink]] and an obsidian:// link.
- People pass 10: enriched 22 of the last 23 artists/writers from web sources (cited in each entry's Notes). Left: the 'Speculative realism / New German Media Theory' entry (not a person). Open: automato.farm site didn't load; Nicole Cullen identification is probable.
- Added a `movement` type (listed under People) and moved the Speculative realism / German media theory entry to it, per Kim.
- Split that entry into `speculative-realism` (both mentions) and `german-media-theory` (the 'Last Decade' mention only; added mention 1478o0u-009). Old file in _to_delete/.
- TODO pass: print ISBNs/shop links for 7 books; closed Brodsky and Eshun (no reprint); tidied Kim's Hatton notes; 8 thin people entries expanded with sources; Hirschhorn, Kaphar, Prince sites restored, 4 others noted as having none. 17 items left (14 awaiting Kim's yes to close, 3 covers).
- Replaced the *Art in Theory 1900-2000* cover with Kim's image (converted from webp).
- Added covers for The Radicant and Simulacra; updated the Pages workflow actions to current versions. First run failed only because Pages wasn't enabled in repo settings.
- Added Kim's Postproduction cover (converted from avif).
- 2026-12-08: lists/ is now gitignored (saved threads stay local, out of the public repo).
- 2026-12-08: search now matches each word separately, ignores accents, and includes "why it matters" (site/app.js).
- 2026-12-08: added a theme switcher (device / light / dark), top right.
- 2026-12-13: batch 25 — enriched 36 works (films, series, channels, Fischli's Stop Painting, Cooper Hewitt Teeter-Totter Wall, Willems interview). Facts mostly from Wikipedia and catalogue pages; unchecked items carry #TODO notes.
- 2026-12-13: added an About-text note that Reddit-based "why it matters" text reflects the commenter's view, that curated lists aren't scored, and how facts are checked.

## 2026-12-16 — catalogue and link checks, three passes

- Pass 1: checked editions, first-publication years and publishers. Old citations kept in Notes.
- Pass 2: added or confirmed links, including ones Kim had supplied in Notes.
- Pass 3: filled missing details and identities (Christo film titles, De:Formal founders, two documentaries, Vitamin first year, Amy Adler Wikipedia link, Michael Smith ULAN and others).
- `scripts/todo.py`: tasks starting `#TODO - Kim: decide:`, `Kim: open by hand:` or `Kim: read first:` now sit under "Needs you" in TODO.md.
- Amazon links, Artforum, Instagram and UbuWeb could not be checked automatically; they are listed under "Open by hand".
