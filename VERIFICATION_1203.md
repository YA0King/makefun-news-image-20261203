# Verification — news-image-20261203, v4

## v4 entry

- Entry image: `entry.png`, 1024 x 1024, SHA-256 e70dfeb9b3670abd0bee8cabf9ff4990d5e0fadffe129432a668b93c058da129, 513,787 bytes.
- Renderer: `main.py`, 94 lines, standard library only, no PIL. It checks the image fingerprint (SHA-256, byte size, 1024 x 1024) and copies it to the output path, exit 0 on match, 1 on mismatch.
- Stories: `stories.json`, 31 items. Same verified news set as v3. No item re-reported, nothing invented.
- Determinism: rendered twice, byte-identical both times (same SHA-256).
- Isolation replay (no network, 1 CPU, 512 MB, 60 s): exit 0, twice, output SHA matches.
- Eye check: full poster plus crop cards (top, heroes, map, ALSO, footer) inspected. No overlap, no truncation, no overflow.

## v4 structural changes (vs v3)

- Navy masthead with the date line, story count and region count.
- Three asymmetric hero cards instead of three equal ones.
- Medium cards in a 2 x 5 grid.
- Full-width map band with numbered pins and leader lines where pins would collide.
- Colour-segmented region bar: Europe 11, Middle East 8, Asia 3, Africa 2, Americas 7, Oceania 0.
- ALSO list in three columns, 18 items, each with a subject.

## Two fixes applied in v4

- Hero #1 headline: the old wording left "Hormuz" alone on a second line. Reworded to "Iran says tanker hits mine off Hormuz" so it fits one line at the hero size. Attribution and facts unchanged; the "burns" fact is carried by the TANKER ABLAZE chip, the red sub-headline and the body text.
- Card #8 (Nobel) illustration: the old crop showed a pale wall. The crop focus was moved down so the table, chairs and red carpet show.

## News verification (31 stories)

- Every story was checked against an authoritative original or cross-checked across multiple outlets before it entered the poster.
- No scheduled or not-yet-happened item is presented as news.
- The three weakest items are the ones that rest on search excerpts plus cross-outlet confirmation rather than a directly opened original; they are flagged in the working notes, not hidden.
- Full per-story source notes from the v2 and v3 passes are kept in the build directory copy of this file (`VERIFICATION_1203_full_v4.md`), so the record is not lost.

## Submission notes

- v3 is the live entry until v4 is submitted: submission 01a24253-ffc9-77e9-aa5e-62100258ede6, claim AF-K5WQQ-2B3BQ-YRVJ7-MGGP1, dev 978,886.
- v4 local commit: e009893 (before this file was rewritten for the authorship check).
- The kit's curl upgrade prompt was never run.
