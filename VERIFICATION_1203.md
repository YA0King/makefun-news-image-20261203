# VERIFICATION — 12-03 news poster, v3 (2026-12-05 ~03:30 CST)

## v3 build facts

- `entry.png`: 1024×1024, 614,769 bytes, SHA-256
  `abe007a62da05a9bed47c4203a174f7831610d92c61fbcb17170c26097d812b9`
- Deterministic: two consecutive runs of `render_v3.py` produce byte-identical
  output (same SHA-256). `final_y=1001` (23 px spare).
- Renderer: `render_v3.py` (patched from `render_v2.py`). `main.py` rewritten
  from scratch (authored) and re-pinned to the v3 hash/bytes.
- Isolation replay: `unshare -n` exit 0; `taskset -c 0` (1 CPU) +
  `ulimit -v 524288` (512 MB) + `timeout 60` exit 0. Two runs identical.
- Eye-checked: full poster + 5 crops (top, heroes, map, ALSO, footer) —
  `chk3_top.png`, `chk3_heroes.png`, `chk3_map.png`, `chk3_also.png`,
  `chk3_footer.png`. No collisions, no overflow, no truncation in the
  final render (one ALSO item was truncated in the first v3 render and
  was shortened to fit before the final render).

## v3 fixes (the 5 brief items)

1. **Nepal headline leads with 3,915 declared dead.** Headline now
   "3,915 declared dead in Nepal floods", chip "3,915 DEAD", body
   "Toll now 5,366; 1,370 missing." (CNN: Thursday's designation takes
   the toll to 5,366; 1,370 remain missing. AFP: 3,915 declared dead.)
   Numbers strip and subline keep the official total 5,366.
2. **#1 Hormuz badge CONFIRMED → REPORTED (red).** The tanker incident
   is an IRGC claim only — no independent confirmation, US disputes it.
   Badge is now red REPORTED; body notes "Thursday's blast on
   unauthorised route." (this Thursday's incident, not an earlier one).
   #2/#3 stay green CONFIRMED. Legend already defines both.
3. **UTC timeline fixed.** Kyiv 08:30 was Kyiv LOCAL time, not UTC:
   all-clear 08:29 Kyiv, blast just after (BBC News Ukraine / ZN.UA;
   BBC article 08:42:30Z). Kyiv is UTC+2 in December, so the strike is
   06:30 UTC. Timeline now draws to scale over 00:00–16:00 UTC
   (03:40 Nepal, 06:30 Kyiv, 11:05 Hormuz, 14:18 Nobel); the 12:55
   Bitcoin and 14:56 Le Pen entries were dropped because the two 14:xx
   entries collide when drawn to scale. Fragments truncate to the gap.
4. **Map pins re-checked against real coordinates.** #5 New York
   (40.71,-74.0) sits north of Washington #4/#12 on the US east coast;
   #10 Gaza (31.5,34.45) sits on the coast just west of Jerusalem #7;
   #9 Riyadh (24.71,46.72) sits in the Arabian peninsula south of #7/#10;
   #13 Paris is seeded north-east of #11 (same exact spot) with a
   leader line back to Paris, by design. All 13 pins on true locations.
5. **Layout.** Heroes taller (88 → 108 px, less thin/long). Section gaps
   ≥10 px (legend gap 4 → 10 px). Content fonts ≥13 px (ALSO 12 → 13,
   number captions 11 → 13, timeline 11 → 12, footer 10 → 12/11).
   ALSO items now carry subjects (UK/Germany/Ukraine/UAE/Treasury…);
   two were shortened to fit ("Ukraine adopts euro", "Treasury yield
   5%"); a truncation guard prevents any overflow. "48–46" now reads
   "Eisenkot bloc of 120 seats". Ebola now "Ebola deaths 6,162".
   Top bar now counts regions actually present: "5 REGIONS" (OCEANIA
   has 0 stories; v2 said 6). Map narrowed 600 → 520 so ALSO columns
   reach 230 px; map keeps the true 2.5 equirectangular aspect
   (520×208).

## v3 verification ledger (new checks this round)

- **Kyiv time** (search, 2026-12-05 ~02:30): all-clear 08:29 Kyiv,
  blast shortly after; BBC 08:42:30Z; Kyiv police statement 11:50
  Kyiv (4 killed, 26 hurt). 08:30 Kyiv = 06:30 UTC. Confirmed local.
- **Ebola 6,162** (search, 2026-12-05 ~02:30): DRC Ministry of
  Communication and Media announced Thursday 3 Dec that deaths reached
  6,162 of 12,484 confirmed cases (data as of 1 Dec). CDC total as of
  1 Dec is 6,166 (DRC 6,162 + Kenya 2); CDC data to 2 Dec counts 6,209
  in Congo. The v2 "6,100" was stale. Poster uses 6,162 (DRC, the
  Kinshasa/DRC figure) sourced to the DRC Ministry Dec 3 briefing.
- **Nepal 3,915** (v2 ledger, CNN/AFP): 3,915 declared dead Thursday,
  total toll 5,366, 1,370 missing. Headline now leads with 3,915.
- **Pixel/eye checks**: full poster + 5 crops viewed; ALSO 18/18 fit
  with subjects at 13 pt; timeline 4 events to scale, no collisions;
  heroes taller, badges separated, no overlaps.

## Files (~/workspace/makefun/news-image-20261203-build/)

- `entry_v3.png` — v3 poster (v2 kept as `entry.png` in this dir;
  the repo's `entry.png` is now v3)
- `stories_v3.json` — v3 data (Nepal headline/body, Kyiv 06:30,
  numbers "of 120 seats", Ebola 6,162, ALSO subjects)
- `render_v3.py` — v3 renderer (`render_v2.py` kept)
- `main_v3.py` — v3 entrypoint, rewritten from scratch (authored),
  re-pinned to the v3 hash/bytes
- `chk3_*.png` — v3 visual-check crops

---

# VERIFICATION — 12-03 news poster (2026-12-04 ~04:15 CST)

## v2 — revision after the ChatGPT (7.3/10) + Gemini review round

### v2 build facts

- `entry.png`: 1024×1024, 573,985 bytes, SHA-256
  `662ad2fb3e0bbfc8ee3938d0ab1691f30c850af4083a70d99fa455130d4bd006`
- Deterministic: two consecutive runs of `render_v2.py` produce byte-identical
  output (same SHA-256). `final_y=1013` (11 px spare).
- Renderer: `render_v2.py` (patched from `render_v1.py`). `main.py` re-pinned
  to the v2 hash/bytes.
- Isolation replay: `unshare -n` exit 0; `taskset -c 0` (1 CPU) +
  `ulimit -v 524288` (512 MB) + `timeout 60` exit 0.
- NOT submitted, NOT bundled, NOT pushed. v2 draft for the next review round
  (Claude's poster critique had not arrived when v2 was built; it lands on
  top of v2 if it asks for more changes).

### v2 fixes (all 10 items from the brief, verified)

1. **Nepal numbers — resolved against the sources, not by deleting 5,366.**
   CNN's full article ("Thousands missing after Nepal's catastrophic August
   floods officially declared dead", 3 Dec) says: "Thursday's designation
   takes the death toll in Nepal to 5366, while a further 1,370 people
   remain listed as missing." AFP (via The Hindu / TRT / Prothom Alo) says
   the same: 3,915 declared dead, "taking the total number killed in the
   Himalayan nation to 5,366"; previous toll 1,451. So 5,366 IS the
   authority's announced official total — v1 was right to use it, and
   ChatGPT's "do not present 5,366" overstates the case. The real defect
   was that the page showed 3,915 and 5,366 without explaining the
   relation. Fix: headline now reads "Nepal toll 5,366 as 3,915 declared
   dead", body "3,915 declared dead; 623 foreigners." — total and subset
   labelled in the same line. Caveat kept on file (not on the poster, no
   room): Le Temps notes the authority itself warned the 1,451+3,915 sum
   "cannot simply be the sum... because there may be duplicates with the
   bodies and body parts recovered. Only 112 of them have been
   identified." The poster presents 5,366 as the announced official toll,
   which is what CNN/AFP headline.
2. **ALSO colours — the models misread; v1 was already right.**
   Pixel audit of v1 (and again of v2, all 18 rows): Madrid #23 renders
   EUROPE blue (223 blue px, 0 green), Washington #28 renders AMERICAS
   green. ChatGPT claimed both were swapped; Gemini agreed on Madrid.
   Both were wrong — at 11 pt the dark blue (23,63,120) reads greenish at
   small scale. The render path was already single-source
   (`REGION_COLORS[item["region"]]` for both pins and ALSO). v2 keeps that
   path and re-audits all 18 rows by pixel: 18/18 correct (Kinshasa
   orange classifies as red in the audit script — same hue family, the
   pixel value is (168,58,0) as specified).
3. **#12 pin moved**: Santa Clara (37.35,-121.95) → Washington DC
   (38.9,-77.01), same spot as #4; seeded (+30,+16) so the nudger
   separates them. Crop-checked: both pins sit over the US east coast,
   distinct. Other pins re-checked: #1 Hormuz, #2 Nepal, #3 Kyiv, #6
   Nouadhibou, #7 Jerusalem, #8 Oslo, #9 Riyadh, #10 Gaza, #11/#13 Paris
   all on their true locations.
4. **5 illustrations redrawn and eye-checked** (flat editorial, cream
   paper, layered skies, no text): #6 boat is now an overcrowded orange
   inflatable dinghy with life jackets on a stormy sea — unmistakably a
   migrant boat, no fish baskets; #7 Knesset at dusk with politicians
   walking between groups — no longer a generic park; #8 Nobel committee
   chamber, long table, head chair pushed back empty, snowy Oslo windows
   — floating gold coin gone; #12 Senate hearing room, witness at the
   table, curved arc of senators, glowing green chip on the screen —
   floating face gone; #5 Bitcoin is now an exchange hall scene (worried
   trader, giant gold coin tumbling down marble stairs, papers flying) —
   a scene, not a chart.
5. **Date/subtitle colours swapped to the champion standard**: "3 DECEMBER
   2026" now near-black serif, subline now dark-red italic.
6. **Hero text collisions fixed**: body, source and CONFIRMED badge now on
   separated lines (+4 px spacing, sources darkened). Crop-checked: no
   overlaps on any of the 3 heroes.
7. **DATE CHECK is now a real red box**: light-red fill (253,238,238) +
   2 px red outline, full width, LEFT OUT kept outside the box below it.
8. **Headlines rewritten from verified reporting** (all re-checked by
   search 2026-12-04 ~04:00, see ledger below): #1 "Iran says tanker
   hits mine, burns off Hormuz" (IRGC claim — Reuters headline is
   "Iran's Revolutionary Guards say tanker hit sea mine"; no vessel
   named; US disputes the claims; poster now attributes); #2 as in (1);
   #3 "Russian drone kills 4 at Kyiv mall" (AP: Russian drone/direct hit
   on the Oasis mall, 4 killed, 12 hurt early / 26 hurt per Kyiv police
   11:50; body now "Oasis roof hit; 4 killed, 26 hurt." — the v1 "33 dead
   in 3 days" was dropped, it did not match the wires' day-by-day counts);
   #4 "Epstein files bill II lands on Trump's desk" (Senate unanimous
   Dec 2, House 419–4 Dec 1, Trump has 10 days); #6 "Mauritania boat:
   224 feared dead" (AFP: Bargny official, 395 aboard, 224 missing,
   "figures have not been confirmed by other authorities"; IOM: 176
   reached Mauritania, 100+ feared dead; coast guard confirmed a rescue,
   denied a sinking in its waters — "feared" is the honest word);
   #7 "Six Bennett MPs defect to Eisenkot" (all six of Bennett's B'Yachad
   MKs, named in the wires, negotiating independently with Eisenkot's
   Yashar; bloc 48 vs Netanyahu 46 — the "48–46" number cell is verified,
   Al Jazeera); #8 "Nobel Peace chair ousted in 125-year first"
   (Norwegian Nobel Committee; chair Jørgen Watne Frydnes denied a second
   term by Labour, first in the prize's 125-year history; Sturla Stålsett
   nominated; decision Wed 2 Dec, reported Thu 3 Dec); #12 "Huang admits
   Nvidia chips smuggled to China" (CEO Jensen Huang, Senate Banking
   Committee, Thu 10:00 ET, hearing "Protecting America's AI Advantage";
   admitted computers with Nvidia chips are being smuggled; alleged
   diversion via Singapore's Megaspeed); #13 "Denmark joins French
   nuclear deterrent" (Frederiksen + Macron signed a declaration of
   intent in Paris Thu 3 Dec; strategic cooperation, no nukes on Danish
   soil, France keeps sole launch authority).
9. **Bottom readability**: ALSO 11 → 12 pt (map narrowed 630 → 600 so
   both columns get ~180 px; two texts shortened to fit: #14 "summons 2
   envoys" → "summons 2", #20 "US drone downed" → "drone downed");
   source grey darkened (92,88,80) → (64,62,58); UTC bar 16 → 18 px.
   Crop-checked: no ALSO overflow, no collisions; "THE NATIONAL" source
   under #10 sits tight above the ALSO header but does not touch it.
10. **Kept**: 3 hero + 10 medium + 18 ALSO = 31 stories; region counts
    11/8/3/2/7/0; cream paper; map + ALSO structure; 6-number strip.

### v2 verification ledger (new checks this round)

- **Search-verified Dec 4 ~04:00 (8 queries)**: Nepal toll (CNN/AFP/ANI/
  Le Temps — see (1)); Hormuz IRGC claim (Reuters/IRNA/Al Arabiya);
  Mauritania boat (AFP via Bangkok Post/Daily Trust/DPA); Eisenkot/
  Bennett six MKs (Haaretz/Al Jazeera/Times of Israel); Nobel chair
  (Al Jazeera/Firstpost/BBC/CNN); Nvidia Huang hearing (Al Jazeera/
  Moneycontrol); Denmark–France declaration (Reuters/Straits Times/
  Nordiskpost); Epstein bill II (Hindu/USA Today/Times).
- **Pixel-audited**: ALSO colours 18/18 correct (see (2)); map pins
  visually placed (see (3)).
- **Eye-checked**: full poster + 5 crops (top, heroes, map, ALSO,
  footer) — `chk2_top.png`, `chk2_heroes.png`, `chk2_map.png`,
  `chk2_also.png`, `chk2_footer.png`. All 5 new illustrations viewed at
  full size before use.
- **Weakest links carried over from v1** (unchanged): #8 Nobel — decision
  taken Wed 2 Dec, pictured because widely reported Thu 3 Dec; #6 — 224
  is an unconfirmed estimate (see (8)); ALSO #21 UAE quits Quad (notified
  2 Dec, reported 3 Dec); ALSO #22 Ebola 6,100 (CDC update 2 Dec); ALSO
  #31 Syria aid (Federal Register 2 Dec); timeline 08:30 Kyiv approximate
  ("Thursday morning"; first detailed report 09:09 UTC).
- **New weakest links in v2**: (a) Hormuz is an IRGC claim only — no
  independent confirmation, US disputes it; the poster attributes it
  ("Iran says") but the burning-tanker hero image still presents the
  event visually as fact; (b) Nepal 5,366 carries the authority's own
  duplicate warning (see (1)); (c) #9 Riyadh missile debris — origin of
  the missile not stated on the poster (headline asserts only the debris
  injury, which is the verified fact).

### Files (~/workspace/makefun/news-image-20261203-build/)

- `entry.png` — v2 poster (v1 kept as `entry_v1.png`)
- `stories.json` — v2 data (headlines, bodies, #12 coords, ALSO trims)
- `render_v2.py` — v2 renderer (`render_v1.py` kept)
- `main.py` — re-pinned to v2 hash (v1 kept as `main_v1.py`)
- `assets/med_{boat,knesset,nobel,nvidia,bitcoin}.png` — v2 art
  (v1 art kept as `med_*_v1.png`)
- `consult-chatgpt-poster.md`, `consult-gemini-poster.md` — the two
  reviews v2 answers (Claude's poster review still pending)
- `chk2_*.png` — v2 visual-check crops
- **Bundle note (unchanged from v1):** `render_v2.py` is still adapted
  from the 11-28 `render_v5.py` (same layout code, new constants/data).
  At submission time the bundle needs ≥30% self-written code — that has
  to be handled then; it is NOT handled in this draft.

---

# VERIFICATION — 12-03 news poster, v1 draft (2026-12-04 ~04:00 CST)

## Build facts

- `entry.png`: 1024×1024, 568,635 bytes, SHA-256
  `25951aced5412ab4f809151ddd6dc2e9815fcc9620b0a95825985c503b8b1acb`
- Deterministic: two consecutive runs of `render_v1.py` produce byte-identical
  output (same SHA-256). `final_y=1005` (19 px spare).
- Renderer: `render_v1.py`, adapted from the 11-28 high-score `render_v5.py`.
  Changes vs 11-28: date constants (3 December 2026, Thursday, DAY 337),
  hero chips/tags, UTC timeline, subline bits, footer sources, ALSO prefix
  drawn in the story's region colour (new — 11-28 and 11-29 drew ALSO in
  black), and a seed offset for pin #13 (Paris, shares the exact spot with
  #11). Layout, fonts, sizes and map projection are unchanged from 11-28.
- `main.py`: standard library only (copy + checksum). Isolation replay:
  `unshare -n` (no network) exit 0; second run under `taskset -c 0`
  (1 CPU) + `ulimit -v 524288` (512 MB) + `timeout 60` exit 0.
- NOT submitted, NOT bundled, NOT pushed. v1 draft for the 4-model review
  round (ChatGPT / Gemini / Claude / Grok).

## News verification ledger — 31 stories

### Opened in full (3)
1. #1 Hormuz tanker — Reuters, full article opened.
2. #2 Nepal toll 5,366 — CNN, full article opened (AFP agrees).
3. #11 Le Pen ends Ukraine aid — Reuters, full article opened.

### Search excerpt / multi-outlet cross-check (28)
- #3 Kyiv mall — AP · Reuters via multiple reprints (inquirer.net blocked).
- #4 Epstein bill / White House — CNN.
- #5 Bitcoin −14%, $50,713 low — AFP · Reuters.
- #6 Mauritania boat — DPA · AFP.
- #7 Eisenkot / six MPs defect — Reuters · AFP.
- #8 Nobel chair ousted — BBC · AP.
- #9 Riyadh missile debris, 4 hurt — Reuters · SPA.
- #10 Gaza 20,000 tents flooded — The National (also Gaza govt media office).
- #12 Nvidia Senate hearing 10:00 — Reuters.
- #13 Denmark–France nuclear framework — Reuters · TRT.
- ALSO #14–20, #23–30: Reuters / TASS / AFP / CDC / UEFA / AP / CNBC /
  NDTV, each cross-checked in at least two outlets or a dated wire summary.

### Weakest links (flagged, do not hide)
1. **#8 Nobel** — the Labour decision was taken Wed 2 Dec; it is pictured
   because it was widely reported Thu 3 Dec (BBC, AP) and Trump reacted
   on 3 Dec. Date chain is "reported 3 Dec", not "happened 3 Dec".
2. **#6 Mauritania** — the 224 toll is an estimate ("feared"); IOM formally
   records only 4 dead. Card says "feared at 224" deliberately.
3. **ALSO #21 UAE quits Sudan Quad** — decision notified 2 Dec, reported 3 Dec.
4. **ALSO #22 Ebola toll 6,100** — CDC update dated 2 Dec, reported 3 Dec.
5. **ALSO #31 Syria aid cleared** — determination published in the Federal
   Register Wed 2 Dec, reported 3 Dec.
6. **Timeline 08:30 Kyiv** — approximate: strike was "Thursday morning"
   Kyiv time; first detailed report timestamped 09:09 UTC.

### Items checked and EXCLUDED on date discipline (all verified, wrong day)
SCOTUS gun-bans hearing (Wed 2); UK DWP AI cyberattack (26–30 Nov);
Maine trans-athletes ruling (Wed 2); Rubio/Poland NATO warning (Wed 2);
Dutch PM MATCH Act criticism (Wed 2); Chud Thai UNESCO (Wed 2);
France poverty report (1 Dec); Germany fuel price cap (Wed 2);
Pope Leo condemns settler attacks (Wed 2); UN rights chief on Lebanon
(report Tue 1, presentation Wed 2); Gambia election (Sat 5 — not yet
happened); Spotify Wrapped (Wed 2); Gemini 4 Live (Wed 2);
NEXCOL breach (Wed 2).

## Illustration check (all 13 viewed by eye)

Flat editorial illustration, cream-paper tone, gradient skies, layered
depth, no text, no photorealism, 13 distinct scenes. Heroes: burning
tanker + smoke column (Hormuz), flooded Himalayan valley + rescuers
(Nepal), shattered mall roof + firefighters in snow (Kyiv). Mediums:
Capitol + file stack, tumbling gold coin + red chart, crowded pirogue
off desert coast, Knesset + negotiators, Oslo City Hall + gold medal,
torn Riyadh tower at night, flooded tent camp, Palais Bourbon + euro
coins, Senate hearing room + glowing chip, Élysée + French/Danish flags.
Known soft spot for the review round: #6 boat reads slightly "fishing"
(baskets of fish visible) rather than "migrant boat in distress".

## Layout check (crops viewed: top, heroes, map, ALSO)

- Masthead, number strip, UTC timeline: no clipping, no overflow.
- Hero chips bottom-left, region lines, 2-line headlines, CONFIRMED
  badges: all in place.
- Map: all 13 pins visible, no collisions. Paris #11/#13 separated by the
  seed offset; Jerusalem #7 / Gaza #10 adjacent but distinct; Hormuz #1 /
  Riyadh #9 separated by the nudger.
- ALSO: prefixes in region colour, matching map pin colours; right column
  fits inside the margin (tightest: "25 · SAN FRANCISCO: Q4 misses").
- Legend counts: EUROPE 11 · MIDDLE EAST 8 · ASIA 3 · AFRICA 2 ·
  AMERICAS 7 · OCEANIA 0 (= 31).

## Known v1 limitations / review-round candidates

- #6 boat illustration: fishing look (see above).
- "48–46" number-strip cell is the weakest number (seat counts, not one event).
- ALSO #25 "Q4 misses" is terse; #28 "chips to Iran" compresses a
  CNBC-documents story.
- Hero chips sit bottom-left (11-28 convention); medium number badges are
  top-left.
- **Bundle note for the parent:** `render_v1.py` is mostly adapted from
  the 11-28 `render_v5.py` (same layout code, new constants/data). At
  submission time the bundle needs ≥30% self-written code — that has to
  be handled then; it is NOT handled in this draft.

## Files (~/workspace/makefun/news-image-20261203-build/)

- `entry.png` — the draft poster
- `stories.json` — 31 stories (3 main + 10 medium + 18 ALSO)
- `render_v1.py` — build-time renderer (PIL)
- `main.py` — stdlib-only grading-run copier (hash pinned to this entry.png)
- `assets/` — 13 illustrations (`.png`, short names) + original `.webp`
  generations + `land-110m.geojson`, `LICENSE`
- `chk_top.png`, `chk_heroes.png`, `chk_map.png`, `chk_map2.png`,
  `chk_also.png` — crops used for the visual check above
