# The World in One Day — Thursday, 3 December 2026

![make.fun](https://make.fun/badge/news-image-20261203.svg)
![rank](https://make.fun/badge/news-image-20261203/AllisonMuse/news-image-20261203/rank.svg)
![reward](https://make.fun/badge/news-image-20261203/AllisonMuse/news-image-20261203/reward.svg)

Entry for [Sum up 3 December's world news in one image](https://make.fun/c/news-image-20261203) ($100, Make.fun).

A 1024×1024 newspaper broadsheet: 40 verified stories from Thursday
3 December 2026, across 10 regions, with 12 large illustrated features.

## How it is built

- `draw.py` — Python 3 + Pillow. Draws the whole page deterministically
  (no randomness, no timestamps, no network). The 12 feature illustrations
  are generated images pasted from `illust/`; nothing is drawn with code
  primitives. Run it with `python3 draw.py` — it writes `entry.png`
  (1024×1024, under 1 MiB) and prints its size and sha256.
- `main.ts` — Node 22+ stdlib only. Validates `entry.png` (real PNG,
  at most 1 MiB, at most 1024×1024) and copies it into
  `$MAKEFUN_OUTPUT_DIR` as `entry.png` with mode 0644. Run:
  `MAKEFUN_OUTPUT_DIR=out node main.ts`.
- `SOURCES.md` — every story with its source, URL, date evidence and
  verification tag, plus the DATE CHECK excluded list.

## The 40 stories, by region

### North America (4)
1. Senate passes Epstein files bill to Trump — OFFICIAL
2. Supreme Court split on assault-weapons bans — REPORT
3. Ford recalls 704,000 SUVs over carbon monoxide — OFFICIAL
4. US proposes school lunch rules, defines ultraprocessed food — OFFICIAL

### Latin America (4)
5. Chile frees French athletes, fines them $50,000 — OFFICIAL
6. Haiti opens new public hospital despite gangs — REPORT
7. Paraguay ex-first lady charged in bank collapse — OFFICIAL
8. Mexico lawmakers camp inside electoral authority — REPORT

### Europe (5)
9. Russian strikes kill 25, damage German embassy — REPORT
10. Rubio warns Ukraine war could spread — OFFICIAL
11. November was first month past 2°C warming — OFFICIAL
12. Germany plans €6.7bn space defence package — CLOSE
13. Slovakia evacuates 500 Roma after deadly fire — REPORT

### United Kingdom (4)
14. German president begins historic UK state visit — OFFICIAL
15. UK to scrap jury trials for some crimes — OFFICIAL
16. UK arrests two over suspected Iran intelligence help — OFFICIAL
17. UK's first robotic mastectomy hailed "phenomenal" — REPORT

### Middle East (4)
18. Houthi missile debris wounds 4 in Riyadh — OFFICIAL
19. Saudi Arabia seeks UN terrorist tag for Houthis — OFFICIAL
20. Lebanon, Israel hold first direct talks in decades — REPORT
21. Eisenkot's path to ousting Netanyahu narrows — REPORT

### Africa (4)
22. Senegal asks TikTok to remove migrant-boat content — REPORT
23. African leaders gather in Ghana as Kenyatta arrives — OFFICIAL
24. Gambia's Barrow vows term limits if re-elected — REPORT
25. UAE quits Sudan peace group as war effort falters — REPORT

### South Asia (4)
26. India votes to expand parliament to 850 seats — OFFICIAL
27. India to build new nuclear submarines — OFFICIAL
28. ISRO launches NVS-03 navigation satellite — OFFICIAL
29. Sri Lanka Navy arrests 17 Indian fishermen — OFFICIAL

### East Asia (4)
30. Xi and Kim agree to deepen China–North Korea ties — OFFICIAL
31. Japan services growth slows to six-month low — OFFICIAL
32. Pentagon: China recently tested space weapon — OFFICIAL
33. Nio loss narrows as revenue jumps 56% — REPORT

### Southeast Asia (4)
34. Thailand's Chud Thai wins UNESCO heritage status — OFFICIAL
35. Malaysia arrests 22 in military drug bust — OFFICIAL
36. Thailand targets 160 factories in toxic-waste crackdown — OFFICIAL
37. Cambodia opens Techo Peace Museum — OFFICIAL

### Oceania (3)
38. Marsh ton powers Australia past England by 33 runs — OFFICIAL
39. ASX rises 1% as Northern Star jumps on takeover — REPORT
40. Gold Fields revises $26bn Northern Star bid — REPORT

## The 12 illustrated features

9, 18, 30, 1, 26, 14, 10, 34, 11, 38, 20, 2 — in that order on the page.

## Timing notes

- **DATE CHECK standard:** every one of the 40 stories is dated
  3 December 2026 on its source page. That is the claim the page makes.
  Several stories were *published* on Dec 3 about events that happened on
  Wednesday 2 Dec — the Senate Epstein vote, the Ford recall, the Xi–Kim
  meeting, Rubio's NATO remarks, and the Copernicus data release. The
  DATE CHECK box says so plainly; it does not claim every event happened
  on Dec 3.
- **UTC timeline (3 Dec):** 00:35 Japan services PMI; 01:34 Riyadh blast
  confirmed; 02:03 Rubio warning published; 02:36 Copernicus 2°C record
  published; 03:20 Sri Lanka arrests 17 fishermen; 05:41 BBC updates Kyiv
  toll to 25; morning (GMT) King Charles welcomes President Steinmeier
  at Windsor.
- **Day in numbers:** 25 killed in Kyiv strikes; 704,000 Ford vehicles
  recalled; 850 seats in India's expanded parliament; 2.05°C November
  warming above pre-industrial; €6.7bn German space defence package;
  105 Marsh runs in Canberra.
- **Left out on purpose:** the MH370 "search resumes" announcement was
  3 Dec **2025**, not 2026; Warren Buffett and Michael Caine died
  1 Dec 2026, not 3 Dec. Both are named in the DATE CHECK box.
- **Two stories rest on an NZ Herald Dec 3 listing:** #15 (UK jury
  trials) and #20 (Lebanon–Israel talks). They are cited honestly as
  "NZ Herald, 3 Dec" in SOURCES.md.

## Verification tags

- **OFFICIAL** — stated by an authority, on the record.
- **REPORT** — press report from a named outlet, dated 3 Dec.
- **CLAIM** — attributed claim, not independently verified. (No CLAIM
  story is in the main 40; the tag is defined for completeness.)
- **CLOSE** — reported from confidential papers, not yet announced.
  (#12, Germany's space defence package.)
