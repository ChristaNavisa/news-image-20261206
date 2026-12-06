# Sunday 6 December 2026 — The World in One Day

[![News](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/c/news-image-20261206)
[![Rank](https://make.fun/badge/news-image-20261206/ChristaNavisa/news-image-20261206/rank.svg)](https://make.fun/c/news-image-20261206)
[![Reward](https://make.fun/badge/news-image-20261206/ChristaNavisa/news-image-20261206/reward.svg)](https://make.fun/c/news-image-20261206)

One image summing up the world's news of Sunday 6 December 2026: a
broadsheet front page with 29 dated and sourced stories from the day,
as reported — China, Pakistan, the Gulf, the US, the UK, Gaza's
neighbours, sport and tech — each big story with its own drawn scene,
plus a world map with pins, an also-strip and a date-check line that
names the stories that are NOT from 6 December.

## Entry

`main.py` (Python 3.13, standard library only) copies the shipped
`entry.png` (1024x1024, under 1 MiB) to `$MAKEFUN_OUTPUT_DIR/entry.png`.
No network, no randomness: two runs write identical bytes. The image
itself was painted in the build session from the day's verified reports.

Verified locally: PNG magic bytes present, 1024x1024 pixels, 235,246
bytes (under the 1 MiB cap), and two runs produce the same SHA-256.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Stories (all first reported 6 December 2026)

- China: tunnel fire kills 26 in Guangdong (state media)
- Pakistan: Reko Diq mine siege ends, 8 hostages dead (AP · BBC)
- Gulf: F-16 down over the Strait of Hormuz, pilot rescued (AP · Reuters)
- UK: MI6 chief says 600,000+ Russian troops killed in Ukraine (BBC)
- USA: Democrats take 258 House seats, most since 1992
- UAE: Abu Dhabi GP finale today; Hadjar on maiden pole (F1)
- Gulf: coalition hits Houthis as Riyadh threatened (AP)
- China: satellite missile interception tested (Reuters)
- Nepal: 3,915 flood missing declared dead
- Hong Kong: Abby Choi murder, ex-husband convicted
- Africa: migrant boat capsizes off Mauritania
- England: North London derby today, Spurs host Arsenal 16:30 GMT
- Greece: cyber-attack takes tax site offline
- Russia: five dead at nuclear centre
- Lebanon: Hezbollah launches political movement
- Bangladesh: 4 troops killed in KNF ambush
- UK: pension and benefit sites back online after attack (BBC)
- USA: Democrats seek leverage over Iran war in shutdown talks
- USA: Senate Democrats re-elect Schumer 38–12
- USA: Trump renames California forest for John Wayne
- USA: Mangione lawyers seek 25-year maximum
- Cuba: leaflet flight over Havana condemned
- World: Hanukkah, third-night candles at dusk
- UK: tech firms agree to AI rules after King meeting (BBC)
- UK: woman claims £12m lottery prize from bin (BBC)
- UK: "Dexter" copycat killer jailed for 25 years (BBC)
- UK: GB News loses fight over £100,000 Ofcom fine
- UK: BBC boss warns UK media in "real jeopardy" (BBC)
- UK: girl who died crossing Channel was 11 (BBC)

Date check — NOT 6 Dec, left out on purpose: Fort Hood execution
(5 Dec), Bolton jailed (5 Dec), Gaza camp floods (5 Dec), Venezuela
convoy attack (5 Dec), China water cannon (5 Dec), US jobs report
(4 Dec).
