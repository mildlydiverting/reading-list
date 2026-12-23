# Project to-dos

Tasks for the whole project, not one work. `build.py` copies every unticked `- [ ]` line into the top of TODO.md. Tick (`- [x]`) or delete a line when it's done. Per-work tasks stay as `#TODO` notes in the work files.

- [ ] Review the 21 Dec 2026 enrichment (`git diff`), then commit and push. The page rebuilds itself.
- [ ] Run `bash scripts/get-covers.sh`, then `python3 scripts/update-lc-subjects.py`, for about 300 newly enriched books. Check the new covers by eye.
- [ ] Check the new Bookshop links (about 300, built from catalogue ISBNs but untested): `python3 scripts/check-bookshop.py --browser`.
- [ ] Your own comment in thread `1y7us5n` (Ball, Kaupelis, Maslen) is counted in the score. Keep it, or delete `1y7us5n-001` to `-003` in `data/mentions.csv`.
- [ ] Place of publication: README says use the publisher's home city when a record has none; HANDOVER says leave place out (Cite Them Right 13th edition). Which rule should both say?
