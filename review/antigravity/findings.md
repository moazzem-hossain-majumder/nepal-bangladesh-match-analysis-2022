# Independent Audit Findings — Group 8 (Nepal 3–1 Bangladesh, 27 Sep 2022)

- **Reviewed commit:** `eca65d869d2ebea88a6adfdd889f68d0e4be3c59`
- **Source footage:** Only the faculty-assigned T Sports YouTube recording (`y6rqQDua9Oo`, `01:52:50.15`, 1280×720, 30 fps). No highlights, other uploads, or external play-by-play were used to establish events.
- **Blinding:** All 19 overlapping 5m10s chunks (`h1_01`–`h1_09`, `h2_01`–`h2_10`) plus the halftime probe (`0.1 FPS`) were analyzed and saved to `coverage.csv` and `independent_events.csv` (128 task rows, 119 plays) **before** opening any submitted file (`Group8.xlsx`, `Group8_report.pdf`, `Group8_analysis.ipynb`, `work/*`, `reviewlog.md`, `Member1_review.html`).
- **Actual viewing method & honesty note:** Video was inspected via sampled frames + continuous audio (`2 FPS` low-res Pass 1 across 18 chunks; `1 FPS` low-res direct parent scan on `h1_06` after subagent tool omission; `4–10 FPS` high-res verification zooms + audio on candidates/overlaps; 53 high-res 4×3 contact sheets for bidirectional reconciliation). This is **not** raw continuous 30 fps human playback. Opening `00:00–04:17` is unavailable in the recording. Three major H2 T Sports broadcast blackouts/splices further limit visibility (see `AG-015`, `AG-018`, `AG-022`).
- **Verifier consistency check:** `work/verify_v2.py` passed 100% in a disposable scratch copy, and all 6 ZIP entries in `outputs/Group8_files.zip` match `outputs/Group8-01a2b79f/` byte-for-byte. (Passing `verify_v2.py` confirms internal file consistency only, not video accuracy.)

## Quantitative Audit Summary (Original vs Confirmed Corrections vs Sensitivity)

| Task / Metric | Original (`Group8.xlsx`) | Confirmed Corrections Only | Sensitivity (incl. 6 unc. adds, drop A21/A31/A39) |
|---|---:|---:|---:|
| **A — Box entries (BD / OPP / Total)** | 31 / 29 / **60** | 32 / 32 / **64** | 33 / 32 / **65** |
| **B — Fouls committed (BD / OPP / Total)** | 14 / 9 / **23** | 14 / 8 / **22** | 15 / 8 / **23** |
| **C — Throw-ins (BD / OPP / Total)** | 21 / 19 / **40** | 20 / 22 / **42** | 22 / 22 / **44** |
| **Total task rows / Distinct plays** | 123 / 113 | 128 / 120 | 132 / 124 |
| **Shared A/C box throws (BD / OPP / Total)** | 7 / 3 / **10** | 5 / 3 / **8** | 5 / 3 / **8** |
| **A success / known (BD)** | 2/22 (**9.1%**, 9 unclear) | 6/32 (**18.8%**, 0 unclear) | — |
| **A success / known (OPP)** | 2/23 (**8.7%**, 6 unclear) | 6/31 (**19.4%**, 1 unclear: `A10`) | — |
| **C retained_5s / known (BD)** | 13/21 (**61.9%**, 0 unclear) | 12/20 (**60.0%**, 0 unclear) | — |
| **C retained_5s / known (OPP)** | 12/16 (**75.0%**, 3 unclear) | 13/21 (**61.9%**, 1 unclear: `C34`) | — |
| **BD box-throw 5s retention** | 1/7 (**14.3%**) | 2/5 (**40.0%**, `C2` & `C13`) | — |

### Key Positive Checks Confirmed
- **Baseline arithmetic & workbook schema:** `A=31/29/60`, `B=14/9/23`, `C=21/19/40`, 10 existing shared throws, 990 player-minutes per team, all 25 heatmap cells, player credits (1/event/task), and Q1–Q6 + `00:00–04:17` disclosures in the 4-page PDF are internally consistent.
- **Substitution minutes (`Players` sheet):** Double BD substitution at `79:09–80:04` (`t=5688–5743s`) confirmed on video: 4th official board `OUT 10 / IN 13`, graphic `IN 17 / OUT 15`, then graphic `IN 13 / OUT 10`. `BD #10=81, #13=9, #15=81, #17=9` are correct.
- **`49:30` collision (`t=3909s`, [link](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=3904s)) and restart (`t=3976s`, [link](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=3973s)):** Confirmed **NO foul** — referee restarted play with an uncontested dropped ball to OPP `#13` Tej Tamang.
- **`C7` at `20:02` (`t=944s`):** Valid single shared-boundary row (`boundary=yes`, `retained_5s=yes`; minor length note `short→long` recorded).
- **`A20` at `37:33` (`t=1996s`):** Confirmed `OPP #8` Bishal Rai stands over the ball on the free-kick delivery.
- **BD 3–1 goal (`54:29–54:32`):** Confirmed carry across 16.5m line + inside-box cut-back (`z24`), correctly excluded from Task A.
- **Honest reviewer Pass-1 omissions (`existing_only`, Group 8 correct):** `A18` (`t=1772s`, `33:49`), `A49` (`t=5320s`, `72:58`), `C17` (`t=1752s`, `33:29`), and probable off-camera `C19` (`t=1892s`, `35:49`) are preserved as valid in `reconciliation.csv` without error findings.

---

## 1. Confirmed Missed Events (Chronological)

### AG-001 | Missed BD through ball into Nepal box (05:04)
- Category — missing event
- Confidence — confirmed
- Location — Half 1, match `05:04`, video `00:00:46` (`t=46s`), exact
- Evidence — [t=41s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=41s); viewed in `h1_01` Pass 1+2 and verified on `M_IND001_t46.jpg`. BD midfielder in `z19` chips/plays a forward ball toward attacking runners; ball bounces inside Nepal's penalty area (`t=48.5–49.0s`) and OPP GK `#16` collects cleanly.
- Existing record — absent before `A1` (`06:23`).
- Rule — Brief Task A: any pass from outside intended to reach the attacking box.
- Proposed change — Add `NEW-A-01`: `H1, 05:04, no, BD, 19, through ball, unknown, fail` (`TS 00:46`).
- Reason — Ball clearly crosses into the penalty area aimed behind Nepal's back line; not a shot.
- Impact — BD A `+1`, fail `+1`, `z19` `+1`.
- Remaining doubt — Passer shirt number unreadable (`unknown`).

### AG-002 | Missed OPP #8 cross from z1 (20:20)
- Category — missing event
- Confidence — confirmed
- Location — Half 1, match `20:20`, video `00:16:02` (`t=962s`), exact
- Evidence — [t=957s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=957s); viewed in `h1_04` Pass 1+2 and verified on `M_IND024_t962.jpg`. OPP `#8` Bishal Rai crosses left-footed from bottom-right wing outside BD box (`z1`) into box; BD defender clears inside box (`t=963.5–964.0s`).
- Existing record — absent between `A8` (`17:42`) and `A9` (`23:01`).
- Rule — Brief Task A: crosses from outside intended to enter attacking box.
- Proposed change — Add `NEW-A-02`: `H1, 20:20, no, OPP, 1, cross, 8 (Bishal Rai), fail` (`TS 16:02`).
- Reason — Clear unobstructed delivery and inside-box clearance.
- Impact — OPP A `+1`, fail `+1`, `z1` `+1`, Bishal Rai A `+1`.
- Remaining doubt — Intended target shirt unreadable (blank).

### AG-003 | Missed first of two consecutive OPP throw-ins (22:02)
- Category — missing event
- Confidence — confirmed
- Location — Half 1, match `22:02`, video `00:17:44` (`t=1064s`), exact
- Evidence — [t=1059s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=1059s); viewed in `h1_04` Pass 1+2 and verified on `M_IND027_t1067.jpg`. OPP throws short from top touchline (`z20`); BD deflects ball out within ~1–2s leading directly to the second OPP throw (`C9` at `22:05`, `t=1067s`).
- Existing record — absent between `C8` (`20:42`) and `C9` (`22:05`).
- Rule — Brief Task C: record every actual release; consecutive throws are separate rows; ball out off opponent counts as `retained_5s=yes`.
- Proposed change — Add `NEW-C-01`: `H1, 22:02, no, OPP, 20, unknown, short, yes` (`TS 17:44`).
- Reason — Two distinct overhead releases occur 3 seconds apart (`t=1064s` and `t=1067s`).
- Impact — OPP C `+1`, retained `+1`, `z20` `+1`.
- Remaining doubt — Thrower shirt unreadable (`unknown`).

### AG-004 | Missed OPP GK #16 long kick into BD box (24:22)
- Category — missing event
- Confidence — confirmed
- Location — Half 1, match `24:22`, video `00:20:04` (`t=1204s`), exact
- Evidence — [t=1199s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=1199s); viewed in `h1_04` Pass 1+2 and verified on `M_IND031_t1204.jpg`. OPP GK `#16` Kiran kicks long diagonal ball from outside his own box (`z16`) directly into BD box; BD CB dives to head clear inside box (`t=1208.0s`).
- Existing record — absent between `A10` (`24:09`) and `A11` (`24:57`).
- Rule — Brief Task A: any pass from outside intended to reach attacking box, including long kicks.
- Proposed change — Add `NEW-A-03`: `H1, 24:22, no, OPP, 16, lofted pass, 16 (Kiran Chemjong), fail` (`TS 20:04`).
- Reason — Release clearly outside OPP box, landing inside BD box with attacking runners contesting.
- Impact — OPP A `+1`, fail `+1`, `z16` `+1`, Kiran Chemjong A `+1`.
- Remaining doubt — None on event; target shirt unreadable.

### AG-005 | Missed OPP lofted entry pass preceding Nepal's 2nd goal (26:05)
- Category — missing event
- Confidence — confirmed
- Location — Half 1, match `26:05`, video `00:21:47` (`t=1307s`), exact
- Evidence — [t=1302s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=1302s); viewed in `h1_05` Pass 1+2 and verified on `M_IND034_t1307.jpg`. OPP player lofts pass from `z7` (outside BD box) to teammate inside box (`t=1308.6–1309.3s`), who shoots (`t=1310s`, parried), leading to Anjan Bista's rebound goal.
- Existing record — absent between `A12` (`25:33`) and `A13` (`27:53`). Report p. 2 notes only the rebound shot.
- Rule — Brief Task A: entry pass prior to the parried shot still qualifies independently of the rebound goal.
- Proposed change — Add `NEW-A-04`: `H1, 26:05, no, OPP, 7, lofted pass, unknown, success` (`TS 21:47`).
- Reason — Teammate receives first touch cleanly inside BD box before shooting.
- Impact — OPP A `+1`, success `+1`, `z7` `+1`.
- Remaining doubt — Passer and receiver shirt numbers unclear in crowd.

### AG-006 | Missed BD #11 lofted pass into box before offside flag (40:44)
- Category — missing event
- Confidence — confirmed
- Location — Half 1, match `40:44`, video `00:36:26` (`t=2186s`), exact
- Evidence — [t=2181s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=2181s); viewed in `h1_08` Pass 1+2 and verified on `M_IND052_t2186.jpg` and `E_B11_t2187.jpg`. BD `#11` Rakib chips over sliding Nepal defender from `z25` (outside box) into box; BD `#15` Sazzad gets first touch/shot (`t=2187.3s`), followed by AR offside flag (`t=2188.2s`).
- Existing record — absent between `A20` (`37:33`) and `A21` (`42:04`); Group 8 logged `B11` foul instead (see `AG-023`).
- Rule — Brief Task A: pass from outside entering box (note: verify course policy on offside-called plays).
- Proposed change — Add `NEW-A-05`: `H1, 40:44, no, BD, 25, lofted pass, 11 (Rakib Hossain), 15 (Sazzad Hossain), success` (`TS 36:26`).
- Reason — Clear box-entry pass and first touch occurred prior to the offside whistle.
- Impact — BD A `+1`, success `+1`, `z25` `+1`, Rakib A `+1`, Sazzad A `+1`.
- Remaining doubt — Human reviewers should confirm whether offside-cancelled entries are kept or excluded in Task A.

### AG-007 | Missed OPP #6 short throw-in on main camera (52:45)
- Category — missing event
- Confidence — confirmed
- Location — Half 2, display `52:45` (~`54:29` elapsed H2, ~104s broadcast lag), video `01:08:26` (`t=4106s`), exact
- Evidence — [t=4101s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=4101s); viewed in `h2_02` Pass 1+2 and verified on `M_IND073_t4106.jpg`. OPP `#6` Suman Aryal takes clear short throw from bottom touchline (`z10`); OPP keeps unpressured possession past `+5s` (`t=4111s`).
- Existing record — absent between `C27` (`48:57`) and `C28` (`53:09`).
- Rule — Brief Task C: every actual throw-in release.
- Proposed change — Add `NEW-C-02`: `H2, 52:45, no, OPP, 10, 6 (Suman Aryal), short, yes` (`TS 68:26`).
- Reason — Unobstructed overhead throw dead center on main camera.
- Impact — OPP C `+1`, retained `+1`, `z10` `+1`, Suman Aryal C `+1`.
- Remaining doubt — Receiver shirt unreadable.

### AG-008 | Missed OPP long throw-in from z11 (73:10)
- Category — missing event
- Confidence — confirmed
- Location — Half 2, display `73:10` (~105s lag), video `01:28:51` (`t=5331s`), exact
- Evidence — [t=5326s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5326s); viewed in `h2_06` & `h2_07` and verified on `M_IND099_t5331.jpg`. OPP throws long from top touchline (`z11`) back across halfway; BD wins ball near center circle by `+5s` (`t=5336s`, `73:15`).
- Existing record — absent between `C34` (`69:46`) and `C35` (`75:09`).
- Rule — Brief Task C: every actual throw-in release (`long` >~15m).
- Proposed change — Add `NEW-C-03`: `H2, 73:10, no, OPP, 11, unknown, long, no` (`TS 88:51`).
- Reason — Clear overhead throw followed by BD control at `+5s`.
- Impact — OPP C `+1`, long `+1`, retained `+0` (loss), `z11` `+1`.
- Remaining doubt — Close-up hides thrower shirt (`unknown`).

### AG-009 | Missed BD #12 diagonal lofted pass into Nepal box (78:26)
- Category — missing event
- Confidence — confirmed
- Location — Half 2, display `78:26` (~`80:11` elapsed H2, ~105s lag), video `01:34:08` (`t=5648s`), exact
- Evidence — [t=5643s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5643s); viewed in `h2_08` Pass 1+2 and verified on `M_IND105_t5648.jpg`. BD `#12` Bishwanath hits long diagonal from behind halfway (`z11`) bouncing inside Nepal box (`t=5650.3s`), caught by GK `#16` (`t=5651.0–5651.6s`).
- Existing record — absent between `A53` (`77:09`) and `A54` (`80:16`).
- Rule — Brief Task A: pass from outside entering attacking box.
- Proposed change — Add `NEW-A-06`: `H2, 78:26, no, BD, 11, lofted pass, 12 (Bishwanath Ghosh), fail` (`TS 94:08`).
- Reason — Ball clearly lands inside penalty area targeting diagonal runner before GK claim.
- Impact — BD A `+1`, fail `+1`, `z11` `+1`, Bishwanath A `+1`.
- Remaining doubt — Target runner ID uncertain (`#19` Ibrahim in commentary).

### AG-010 | Missed OPP GK #16 long free kick into BD box (84:45)
- Category — missing event
- Confidence — confirmed
- Location — Half 2, display `84:45` (~105s lag), video `01:40:26` (`t=6026s`), exact
- Evidence — [t=6021s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=6021s); viewed in `h2_09` Pass 1+2 and verified on `M_IND111_t6026.jpg`. OPP GK `#16` Kiran takes long FK from `z17` into BD box (`t=6028.6s`); BD heads clear inside box (`t=6030.0s`).
- Existing record — absent between `A55` (`82:08`) and `A56` (`86:15`).
- Rule — Brief Task A: free kicks intended to enter attacking box.
- Proposed change — Add `NEW-A-07`: `H2, 84:45, no, OPP, 17, free kick, 16 (Kiran Chemjong), fail` (`TS 100:26`).
- Reason — Clear set-piece delivery entering BD penalty area and cleared by defense.
- Impact — OPP A `+1`, fail `+1`, `z17` `+1`, Kiran Chemjong A `+1`.
- Remaining doubt — None.

### AG-011 | Missed OPP #6 ground pass into BD box (84:57)
- Category — missing event
- Confidence — confirmed
- Location — Half 2, display `84:57` (~105s lag), video `01:40:38` (`t=6038s`), exact
- Evidence — [t=6033s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=6033s); viewed in `h2_09` Pass 1+2 and verified on `M_IND112_t6038.jpg`. OPP `#6` Suman Aryal passes forward along grass from `z10` toward box (`t=6039.0s`); BD `#2` Rahmat deflects/tackles inside box (`t=6040.3s`).
- Existing record — absent between `A55` (`82:08`) and `A56` (`86:15`).
- Rule — Brief Task A: passes intended to reach box, even if blocked/deflected.
- Proposed change — Add `NEW-A-08`: `H2, 84:57, no, OPP, 10, ground pass, 6 (Suman Aryal), fail` (`TS 100:38`).
- Reason — Clear ground entry pass ahead of separate subsequent carry and shot.
- Impact — OPP A `+1`, fail `+1`, `z10` `+1`, Suman Aryal A `+1`.
- Remaining doubt — Target shirt (`#21`/`#11`) unclear.

### AG-012 | Missed second live BD foul 17s after B23 (86:01)
- Category — missing event
- Confidence — confirmed
- Location — Half 2, display `86:01` (~105s lag), video `01:41:42` (`t=6102s`), exact
- Evidence — [t=6097s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=6097s); viewed in `h2_09` Pass 1+2 and verified on `M_IND114_t6102.jpg`. Completely separate live foul 17s after `B23` (`85:44`). BD defender trips OPP `#13` Tej Tamang in `z8`; referee whistles, raises arm (`t=6103.1s`), and ball is placed for Nepal FK (`t=6106.6s`).
- Existing record — absent after `B23` (`85:44`, last row in `B_Fouls`).
- Rule — Brief Task B: every foul awarded by referee.
- Proposed change — Add `NEW-B-01`: `H2, 86:01, no, BD, 8, unknown, 13 (Tej Tamang), CM, trip, none` (`TS 101:42`).
- Reason — Distinct live stoppage with referee FK placement confirmed on video.
- Impact — BD B `+1`, `z8` `+1`, Tej Tamang B drawn `+1`.
- Remaining doubt — BD fouler shirt unreadable (`#3` vs `#7`).

### AG-013 | Missed OPP short throw-in from z11 (89:06)
- Category — missing event
- Confidence — confirmed
- Location — Half 2, display `89:06` (~105s lag), video `01:44:48` (`t=6288s`), exact
- Evidence — [t=6283s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=6283s); viewed in `h2_10` Pass 1+2 and verified on `M_IND118_t6288.jpg`. OPP short throw from top touchline (`z11`) to `#14` Anjan Bista, passed safely back to CB past `+5s` (`t=6293s`).
- Existing record — absent after `C40` (`83:21`, last row in `C_ThrowIns`).
- Rule — Brief Task C: every actual throw-in release.
- Proposed change — Add `NEW-C-04`: `H2, 89:06, no, OPP, 11, unknown, 14 (Anjan Bista), short, yes` (`TS 104:48`).
- Reason — Clear short release and unpressured retention past `+5s`.
- Impact — OPP C `+1`, retained `+1`, `z11` `+1`, Anjan Bista C `+1`.
- Remaining doubt — Thrower shirt unreadable (`unknown`).

### AG-014 | Missed BD left-wing cross into box in stoppage time (90+1:45)
- Category — missing event
- Confidence — confirmed
- Location — Half 2, display `01:45 +4` after clock reset (`90+1:45`), video `01:47:28` (`t=6448s`), estimated due to reset
- Evidence — [t=6443s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=6443s); viewed in `h2_10` Pass 1+2 and verified on `M_IND119_t6448.jpg`. BD left winger swings cross from `z16` into Nepal box (`t=6450.0s`); Nepal defender heads clear inside 18-yd line (`t=6450.5s`).
- Existing record — absent between `A59` (`90+0:22`) and `A60` (`90+2:19`).
- Rule — Brief Task A: crosses from outside entering box (including stoppage time).
- Proposed change — Add `NEW-A-09`: `H2, 90+1:45, no, BD, 16, cross, unknown, fail` (`TS 107:28`).
- Reason — Clear cross entering box and headed clearance inside box.
- Impact — BD A `+1`, fail `+1`, `z16` `+1`.
- Remaining doubt — Crosser shirt unreadable (`#17` Fahim named on commentary).

---

## 2. Probable / Unresolved Omissions & Broadcast Blackout Gaps

### AG-015 | Probable hidden BD throw-in during black glitch+replay (29:00 est)
- Category — missing event / coverage
- Confidence — unresolved
- Location — Half 1, ~`29:00` est, video `00:24:39–00:24:46` (`t=1479–1486s`), estimated
- Evidence — [t=1474s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=1474s); AR points horizontally left (BD dir) at `t=1478.5s` right before black flash + replay overlay; live feed resumes at `t=1486s` (`29:04`) with BD controlling ball in own half.
- Existing record — absent between `C11` (`28:26`) and `C12` (`29:21`).
- Rule — Brief uncertainty rule: do not fabricate an unseen release.
- Proposed change — Candidate `NEW-C-U1` (`BD, z15, short, retained_5s=blank`) held in sensitivity only.
- Reason — Could be a hidden BD throw-in (`C`) or a BD free kick (`B`, OPP foul).
- Impact — Sensitivity BD C `+0..1` (or BD B won `+0..1`).
- Remaining doubt — Human check of audio/AR signal before glitch.

### AG-016 | Borderline BD #12 lofted pass depth (39:06)
- Category — missing event
- Confidence — unresolved
- Location — Half 1, `39:06`, video `00:34:48` (`t=2088s`), exact
- Evidence — [t=2083s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=2083s); `D_C20_t2082.jpg`. After `C20`, BD `#12` lofts ball forward from `z16`; OPP intercepts/clears just outside/near the 18-yd line (`t=2091.1s`).
- Existing record — absent between `A20` (`37:33`) and `A21` (`42:04`).
- Rule — Brief Task A: requires intended entry into attacking box.
- Proposed change — Candidate `NEW-A-U1` (`BD, z16, #12, lofted pass, fail`) in sensitivity only.
- Reason — Trajectory cut short outside box; intended depth borderline.
- Impact — Sensitivity BD A `+0..1`.
- Remaining doubt — Human judgment on intended landing spot.

### AG-017 | Hidden C23 throw-in release (possible box entry, 45+0:32 est)
- Category — missing linked row / coverage
- Confidence — unresolved
- Location — Half 1, `45+0:32` est, video `00:41:14.5–00:41:18.0` (`t=2474–2478s`), estimated
- Evidence — [t=2469s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=2469s); 3.5s cut to BD coach hides release of `C23`; resumes with BD `#9` controlling ~2m **outside** box (`t=2478s`).
- Existing record — `C23` exists; no linked `A` row.
- Rule — Brief Task C/A linkage + uncertainty rule.
- Proposed change — Candidate `NEW-A-U2` in sensitivity only (unlikely direct box entry).
- Reason — Distance & resume position outside box make direct entry unlikely but unverifiable.
- Impact — Sensitivity BD A `+0..1` and shared throw `+0..1`.
- Remaining doubt — Unrecoverable due to broadcast cut.

### AG-018 | Broadcast splice splits BD #2 throw-in into two partial views (45:22 est)
- Category — missing event / coverage
- Confidence — unresolved
- Location — Half 2, `45:22` est, video `00:59:19` (`t=3559s`), estimated (no scoreboard)
- Evidence — [t=3554s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=3554s); `D_C24_t3557.jpg`. At `t=3559.0s` BD `#2` releases at `z5`; at `t=3559.6s` feed splices ~35–40m upfield showing BD `#2` at `z15` with a **second** long throw already airborne (`OPP #13` controls at `t=3563.6s`).
- Existing record — `C24` (`z10`, blank length/retention) covers only one throw.
- Rule — Brief Task C + coverage honesty.
- Proposed change — Update `C24` to `z5` (`AG-044`); keep second partial throw `NEW-C-U2` (`z15, long, ret=no`) in sensitivity only.
- Reason — Genuine T Sports upload splice skipped ~15–25s of play.
- Impact — Sensitivity BD C `+0..1`.
- Remaining doubt — Unrecoverable missing seconds.

### AG-019 | Ambiguous BD #15 contact vs play-on (45:28 est)
- Category — missing event
- Confidence — unresolved
- Location — Half 2, `45:28` est, video `00:59:25` (`t=3565s`), estimated (no scoreboard)
- Evidence — [t=3560s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=3560s); `h2_01` zoom shows BD `#15` clipping OPP `#13`; ball rolls to rest and OPP `#4` plays it calmly at `t=3574s`, but no whistle or ref arm signal audible/visible.
- Existing record — absent before `B16` (`45:36` display).
- Rule — Brief Task B: fall alone is insufficient; must confirm referee awarded foul.
- Proposed change — Candidate `NEW-B-U1` (`BD, z19, #15->#13, trip, none`) in sensitivity only.
- Reason — Behaviour suggests quick FK or stoppage, but signal unconfirmed.
- Impact — Sensitivity BD B `+0..1`.
- Remaining doubt — Human check of audio/far-left ref position.

### AG-020 | Borderline OPP #23/#32 diagonal lofted ball depth (46:15 display)
- Category — missing event
- Confidence — unresolved
- Location — Half 2, display `46:15` (~105s lag), video `01:01:56` (`t=3716s`), exact
- Evidence — [t=3711s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=3711s); `M_IND068_t3716.jpg`. OPP `#23/#32` Rohit Chand hits long ball from `z14`; contested on/just outside BD 18-yd box edge (`t=3717.6–3719.0s`).
- Existing record — absent between `A26` (`46:03`) and `A27` (`46:35`).
- Rule — Brief Task A: requires intended entry into box.
- Proposed change — Candidate `NEW-A-U3` (`OPP, z14, #32->#14, lofted pass, fail`) in sensitivity only.
- Reason — Drops directly on the edge of the penalty area; borderline intended depth.
- Impact — Sensitivity OPP A `+0..1`.
- Remaining doubt — Human judgment on intended depth.

### AG-022 | Major 29.5s AVIWEST blackout hides probable BD corner kick (59:58–60:28)
- Category — coverage
- Confidence — confirmed (gap) / unresolved (event)
- Location — Half 2, display `59:58–60:28` (true `60:00` boundary window elapsed earlier), video `01:15:39–01:16:08` (`t=4539–4568s`)
- Evidence — [t=4534s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=4534s); feed freezes on BD player setting up a corner kick at `z25`, drops to `AVIWEST` black screen, and resumes at `60:27–29` with BD `#12` preparing `C30` throw-in.
- Existing record — unmentioned in `README.md`, `reviewlog.md`, and `Group8_report.pdf`.
- Rule — Brief uncertainty rule & coverage honesty.
- Proposed change — Document gap in `coverage.csv` and report limitations; do **not** fabricate unseen corner event.
- Reason — Release and outcome of probable BD corner kick (`A, z25`) are completely missing from footage.
- Impact — Undercounts BD Task A by ≥1 unobserved set piece.
- Remaining doubt — Unrecoverable in faculty upload.

---

## 3. Incorrect / Excluded Existing Events & Unresolved Existing Judgments

### AG-021 | A27 misclassified (`ground pass` z21 vs curling `cross` / shot z16, 46:35 est)
- Category — wrong field / unresolved event
- Confidence — unresolved
- Location — Half 2, `46:35` est (no scoreboard), video `01:00:32` (`t=3632s`), estimated
- Evidence — [t=3627s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=3627s); `h2_01` zoom shows BD `#9` Motin curling right-footed effort from **outside corner of 18-yd box (`z16`)** straight into GK `#16`'s chest ("Motin... shot" in commentary).
- Existing record — `A_BoxEntries` `A27` (`BD, z21, ground pass, fail`).
- Rule — Brief Task A: exclude direct shots; use release zone.
- Proposed change — If kept, change `zone_from: 21→16`, `pass_type: ground pass→cross`; human review shot vs cross.
- Reason — Definitely not a `ground pass` from `z21`; borderline shot on target vs far-post cross.
- Impact — BD A zone/type distribution (or `-1` if excluded as shot).
- Remaining doubt — Human shot-vs-cross call.

### AG-023 | B11 is NOT a foul (actually offside indirect FK, 40:44)
- Category — wrong field / false event
- Confidence — confirmed
- Location — Half 1, `40:44`, video `00:36:27` (`t=2187s`), exact
- Evidence — [t=2182s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=2182s); `E_B11_t2187.jpg` + `h1_08` 4 FPS zoom. AR raises flag straight up and referee signals indirect FK for **offside** after `AG-006` (`IND-052`).
- Existing record — `B_Fouls` `B11` (`BD, z24, other, none`).
- Rule — Brief Task B: follow restart to distinguish fouls from offside.
- Proposed change — Delete `B11` (and record `IND-052` under `AG-006`).
- Reason — Clean sliding block on an offside chance; no foul awarded.
- Impact — BD B `-1`, `z24` `-1`.
- Remaining doubt — None.

### AG-024 | B21 is NOT a foul (actually BD goal kick, 76:22)
- Category — wrong field / false event
- Confidence — confirmed
- Location — Half 2, display `76:22`, video `01:32:04` (`t=5524s`), exact
- Evidence — [t=5519s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5519s); [restart](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5535s); `E_B21_t5524.jpg`. Clean BD `#14` shield over goal line; referee points downward into 6-yd box for **goal kick** and GK Zico places ball for goal kick.
- Existing record — `B_Fouls` `B21` (`OPP, z4, push, none`).
- Rule — Brief Task B: follow restart to distinguish fouls from goal kicks.
- Proposed change — Delete `B21`.
- Reason — Restart is unequivocally a goal kick, not a free kick.
- Impact — OPP B `-1`, `z4` `-1`.
- Remaining doubt — None.

### AG-025 | C25 is NOT a throw-in (open-play aerial ball, 46:17 est)
- Category — wrong field / false event
- Confidence — confirmed
- Location — Half 2, `46:17` est (no scoreboard), video `01:00:14` (`t=3614s`), estimated
- Evidence — [t=3605s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=3605s); direct `read_file` of `h2_01` (`80–90s`, 2 FPS + audio). Nepal `#2` kicks high (`t=3606s`), BD `#3` Yeasin Arafat controls with chest/foot in play (`t=3609–3610s`) and passes back (`t=3614s`). Ball never exited pitch.
- Existing record — `C_ThrowIns` `C25` (`BD, z11, short, yes`).
- Rule — Brief Task C: record actual throw-in releases only.
- Proposed change — Delete `C25`.
- Reason — Continuous open play; no touchline exit or throw-in occurred.
- Impact — BD C `-1`, short `-1`, retained `-1`, `z11` `-1`.
- Remaining doubt — None.

### AG-026 | C37 is NOT a throw-in (post-injury indirect FK pass, 79:31)
- Category — wrong field / false event
- Confidence — confirmed
- Location — Half 2, display `79:31`, video `01:35:13` (`t=5713s`), exact
- Evidence — [t=5708s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5708s); `E_C37_t5713.jpg` & `D_SUB79_t5688.jpg`. Resumes after offside indirect FK (`78:50`) and injury treatment (`79:03–79:30`); BD passes calmly with feet from own back.
- Existing record — `C_ThrowIns` `C37` (`BD, z11, short, yes`).
- Rule — Brief Task C: record actual throw-in releases only.
- Proposed change — Delete `C37`.
- Reason — Not a touchline restart.
- Impact — BD C `-1`, short `-1`, retained `-1`, `z11` `-1`.
- Remaining doubt — None.

### AG-027 | A43 is NOT a box entry (wide ball cleared ~10m outside box, 66:42)
- Category — wrong field / false event
- Confidence — confirmed
- Location — Half 2, display `66:42`, video `01:22:24` (`t=4944s`), exact
- Evidence — [t=4939s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=4939s); `E_A43_t4944.jpg`. Long ball sails wide toward top touchline; yellow BD GK Zico slides ~10m **outside** his penalty box to knock it out for a throw-in.
- Existing record — `A_BoxEntries` `A43` (`OPP, z11, through ball, fail`).
- Rule — Brief Task A: must be intended to reach attacking penalty box.
- Proposed change — Delete `A43`.
- Reason — Ball stayed far outside penalty area near touchline.
- Impact — OPP A `-1`, fail `-1`, `z11` `-1`.
- Remaining doubt — None.

### AG-028 | A59 is NOT a box entry (backward pullback outside box, 90+0:22)
- Category — wrong field / false event
- Confidence — confirmed
- Location — Half 2, display `00:22 +4` (`90+0:22`), video `01:46:06` (`t=6366s`), estimated due to reset
- Evidence — [t=6362s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=6362s); `E_A59_t6366.jpg`. BD left winger chips backward parallel to box edge; ball bounces ~5m outside D (`t=6370.0s`).
- Existing record — `A_BoxEntries` `A59` (`BD, z21, cross, fail`).
- Rule — Brief Task A: must be intended to enter penalty box.
- Proposed change — Delete `A59`.
- Reason — Trajectory moved away from/outside the penalty box.
- Impact — BD A `-1`, fail `-1`, `z21` `-1`.
- Remaining doubt — None.

### AG-029 | A60 is NOT a box entry (landed ~8–10m short/outside box, 90+2:19)
- Category — wrong field / false event
- Confidence — confirmed
- Location — Half 2, display `02:19 +4` (`90+2:19`), video `01:48:03` (`t=6483s`), estimated due to reset
- Evidence — [t=6478s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=6478s); `E_A60_t6483.jpg`. Final BD lofted ball drops ~8–10m short/outside Nepal box (`fonepay` board), chest-trapped by OPP `#24` (note `Group8` note misidentified `#32` "inside area").
- Existing record — `A_BoxEntries` `A60` (`BD, z16, cross, fail`).
- Rule — Brief Task A: must be intended to enter penalty box.
- Proposed change — Delete `A60`.
- Reason — Ball clearly never approached the 18-yd box line.
- Impact — BD A `-1`, fail `-1`, `z16` `-1`.
- Remaining doubt — None.

### AG-030 | A23 is a direct shot, NOT a cross (44:57)
- Category — wrong field / false event
- Confidence — confirmed
- Location — Half 1, `44:57`, video `00:40:40` (`t=2440s`), exact
- Evidence — [t=2435s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=2435s); `h1_09` 3 FPS high-res zoom + Bengali audio ("Rakib took a left-footed shot"). BD `#11` hits weak left-footed shot straight at GK while teammates stand static.
- Existing record — `A_BoxEntries` `A23` (`BD, z25, cross, fail`).
- Rule — Brief Task A: exclude direct shots.
- Proposed change — Delete `A23`.
- Reason — Audio, body angle, and static teammates all confirm a direct shot.
- Impact — BD A `-1`, fail `-1`, `z25` `-1`.
- Remaining doubt — Minor shot-vs-cross subjectivity.

### AG-031 | A50 is a direct shot from outside box, NOT a through ball (73:20)
- Category — wrong field / false event
- Confidence — confirmed
- Location — Half 2, display `73:20`, video `01:29:02` (`t=5342s`), exact
- Evidence — [t=5337s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5337s); `E_A50_t5342.jpg` + `h2_07` zoom. Preceding pass to `#15` Sazzad landed outside box; Sazzad struck left-footed shot saved by GK `#16`.
- Existing record — `A_BoxEntries` `A50` (`BD, z16, through ball, fail`).
- Rule — Brief Task A: exclude direct shots.
- Proposed change — Delete `A50`.
- Reason — Ball was struck directly on goal from outside the box.
- Impact — BD A `-1`, fail `-1`, `z16` `-1`, Sazzad A `-1`.
- Remaining doubt — None.

### AG-032 | Mandatory targeted check — A21 shot vs cross (42:04)
- Category — wrong field / unresolved event
- Confidence — unresolved
- Location — Half 1, `42:04`, video `00:37:47` (`t=2267s`), exact
- Evidence — [t=2262s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=2262s); `E_A21_t2267.jpg`. BD `#11` strikes firmly right-footed from `z25` straight past near post into side netting; only one attacker (`#9`) positioned deeper near penalty spot.
- Existing record — `A_BoxEntries` `A21` (`BD, z25, cross, fail`, `Check event.`).
- Rule — Brief Task A: exclude direct shots.
- Proposed change — Leave open pending human sign-off (appears more likely a shot than a cross).
- Reason — Steep angle/power and lack of near-post runner point slightly toward a shot, but intent cannot be proved conclusively.
- Impact — Sensitivity BD A `−1` if excluded.
- Remaining doubt — Human shot-vs-cross decision.

### AG-033 | A31 edge-of-box scramble / rebound (50:57)
- Category — duplicate / unresolved event
- Confidence — unresolved
- Location — Half 2, display `50:57`, video `01:06:39` (`t=3999s`), exact
- Evidence — [t=3994s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=3994s); `E_A31_t3999.jpg`. Melee/50-50 ricochet just outside BD box following `A30`, leading to OPP `#13` shot wide.
- Existing record — `A_BoxEntries` `A31` (`OPP, z7, through ball, fail`).
- Rule — Brief Task A: exclude non-pass ricochets and shots.
- Proposed change — Leave flagged for human review (appears to be a 50-50 scramble rather than a deliberate pass).
- Reason — No clean controlled pass visible at `t=3999s`.
- Impact — Sensitivity OPP A `−1` if excluded.
- Remaining doubt — Human check of ball touch order.

### AG-034 | Mandatory targeted check — A39 intended depth (62:31)
- Category — wrong field / unresolved event
- Confidence — unresolved
- Location — Half 2, display `62:31`, video `01:18:12` (`t=4692s`), exact
- Evidence — [t=4688s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=4688s); `h2_04` Pass 2 zoom confirmed Nepal `#4` indirect FK from `z18` landed near/just inside BD 18-yd box line where BD headed clear.
- Existing record — `A_BoxEntries` `A39` (`OPP, z18, free kick, fail`, `Check event.`).
- Rule — Brief Task A: requires intended entry into box.
- Proposed change — Retain `A39` with existing `Check event.` flag until human sign-off.
- Reason — Independent blinded pass (`h2_04`) logged it as a box entry (`fail`), though landing sits right at the box edge.
- Impact — Sensitivity OPP A `−1` if excluded.
- Remaining doubt — Human confirmation of landing spot relative to 18-yd line.

---

## 4. Field, Misattribution, Shared-Throw, Pipeline & Report Findings

### AG-035 | False shared throw-in: A3/C1 are separate plays (08:07–08:12)
- Category — wrong field / linked row
- Confidence — confirmed
- Location — Half 1, `08:07` (`C1`) and `08:12` (`A3`), video `00:03:49` (`t=229s`) & `00:03:54` (`t=234s`), exact
- Evidence — [t=224s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=224s); `D_A3_C1_t227.jpg`. BD `#12` long throw (`C1`, `z20`) lands **outside** Nepal box (`t=231–232.8s`); BD retains possession past `+5s` (`ret=yes`). After a `0.5s` black cut (`t=233.6s`), a **separate** open-play lofted pass from `z19` (`A3`) goes straight to GK `#16` (`fail`).
- Existing record — `C1` (`ret=no`); `A3` (`z20, throw-in, passer=12, outcome=BLANK`).
- Rule — Brief Task A & C separation + linked-play definition.
- Proposed change — Update `C1`: `retained_5s: no→yes`. Update `A3`: `zone_from: 20→19`, `pass_type: throw-in→lofted pass`, `passer_no: 12→unknown`, `outcome: BLANK→fail`.
- Reason — Throw-in never entered the box; removes 1 of 2 false shared throws.
- Impact — Shared throws `−1` (BD box throws `−1`); BD A known outcomes `+1` (`fail`); BD C retained `+1`.
- Remaining doubt — `0.5s` black cut obscures `A3` passer ID (`unknown`).

### AG-036 | False shared throw-in: A54/C38 are separate plays (80:16–80:20)
- Category — wrong field / linked row
- Confidence — confirmed
- Location — Half 2, display `80:16` (`C38`) and `80:20` (`A54`), video `01:35:58` (`t=5758s`) & `01:36:01` (`t=5761s`), exact
- Evidence — [t=5753s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5753s); `D_A54_C38_t5756.jpg`. BD `#12` throws (`C38`, `z25`) downline to BD `#2` Rahmat **outside** box (`z20`, `t=5760s`). Rahmat then delivers a separate right-footed `cross` (`A54`, `z20`, `t=5761s`), cleared by OPP (`fail`).
- Existing record — `A54` (`z25, throw-in, passer=12, fail`).
- Rule — Brief Task A & C separation.
- Proposed change — Update `A54`: `zone_from: 25→20`, `pass_type: throw-in→cross`, `passer_no: 12→2 (Rahmat Mia)`.
- Reason — Throw stayed outside box; removes 2nd false shared throw.
- Impact — Shared throws `−1` (BD box throws drop from 7 to **5**); Rahmat Mia A `+1`, Bishwanath A `−1`.
- Remaining doubt — None.

### AG-037 | Wrong team (`OPP→BD`) & timestamps on C26 and A28 (46:41–47:02)
- Category — wrong field
- Confidence — confirmed
- Location — Half 2, display `46:54` (`C26`) and `46:56` (`A28`), video `01:02:35` (`t=3755s`) & `01:02:37` (`t=3757s`), exact
- Evidence — [t=3740s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=3740s); `D_C26_A28_t3740.jpg`. `t=3743s` is an OPP `#32` **foot back-pass** to GK `#16` (NOT a throw). Actual throw is **BD `#2`** (`C26`, `t=3755s`, `z20`, `long`, `ret=no`) followed by **BD** right-wing `cross` (`A28`, `t=3757s`, `z25`, `fail`, caught by GK `#16` at `t=3760s`).
- Existing record — `C26` (`OPP, z25, unknown, ret=yes, TS 62:23`); `A28` (`OPP, z13, lofted pass, fail, TS 62:44`).
- Rule — Brief Task A/C team, zone, and release accuracy.
- Proposed change — Update `C26` (`team: OPP→BD, zone: 25→20, thrower: unknown→2, ret: yes→no`) and `A28` (`team: OPP→BD, zone: 13→25, pass_type: lofted pass→cross`).
- Reason — Both events belong to Bangladesh, not Nepal.
- Impact — Moves `1 C` and `1 A` from OPP to BD; updates Rahmat Mia C `+1` and zone maps.
- Remaining doubt — `A28` passer shirt unreadable.

### AG-038 | H2 left/right zone flip on A57 (`z5→z1`, 86:24)
- Category — wrong field
- Confidence — confirmed
- Location — Half 2, display `86:24`, video `01:42:05` (`t=6125s`), exact
- Evidence — [t=6120s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=6120s); `D_A57_t6123.jpg`. In H2, top touchline is BD Left (`Col 1`). OPP `#6` Suman Aryal clearly crosses from top touchline near corner flag = **`z1`**, not `z5`.
- Existing record — `A_BoxEntries` `A57` (`OPP, z5, unknown, fail`).
- Rule — Brief 25-zone grid (always BD's frame).
- Proposed change — Update `A57`: `zone_from: 5→1`, `passer_no: unknown→6 (Suman Aryal)`.
- Reason — H2 touchline flip mis-mapped `z1` to `z5`.
- Impact — Zone map `z1` `+1`, `z5` `−1`; Suman Aryal A `+1`.
- Remaining doubt — None.

### AG-039 | A14 mis-timed to midfield ball (`z13→z1`, `BLANK→fail`, 28:47)
- Category — wrong field
- Confidence — confirmed
- Location — Half 1, `28:47`, video `00:24:29` (`t=1469s`), exact
- Evidence — [t=1464s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=1464s); `F_A14_t1466.jpg`. Workbook logged `t=1466s` midfield pass (`z13`); actual box entry is OPP `#2` sliding cross from `z1` at `t=1469.0s`, rolling untouched across box (`fail`).
- Existing record — `A_BoxEntries` `A14` (`OPP, z13, lofted pass, unknown, BLANK`).
- Rule — Brief Task A release zone, type, and outcome.
- Proposed change — Update `A14`: `zone_from: 13→1`, `pass_type: lofted pass→cross`, `passer_no: unknown→2 (Dinesh Rajbanshi)`, `outcome: BLANK→fail`.
- Reason — Actual entry is 3s later on the wing.
- Impact — Zone map `z1` `+1`, `z13` `−1`; OPP A known outcomes `+1` (`fail`); Dinesh Rajbanshi A `+1`.
- Remaining doubt — None.

### AG-040 | A51 outcome reversed (`fail→success`, 75:42)
- Category — wrong field
- Confidence — confirmed
- Location — Half 2, display `75:42`, video `01:31:23` (`t=5483s`), exact
- Evidence — [t=5478s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5478s); `F_A51_t5483.jpg`. OPP `#14` Anjan Bista receives clean uncontested first touch inside BD 18-yd box (`t=5485.5–5486.0s`).
- Existing record — `A_BoxEntries` `A51` (`OPP, z6, cross, fail`).
- Rule — Brief Task A: success = teammate first touch inside box.
- Proposed change — Update `A51`: `outcome: fail→success`.
- Reason — Clearly uncontested OPP control inside penalty area.
- Impact — OPP A success `+1`.
- Remaining doubt — Crosser shirt unreadable.

### AG-041 | B16 hardcoded `prepare.py` override (`a='5'` vs `#6`, 45:36)
- Category — wrong field / pipeline
- Confidence — probable
- Location — Half 2, display `45:36`, video `01:01:17` (`t=3677s`), exact
- Evidence — [t=3672s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=3672s); `D_B16_t3678.jpg` & `work/prepare.py` line 46 (`if src=='3678': a='5'`). BD `#5` Tutul Badsha appears in the back line left of halfway, while `#6` Jamal Bhuyan challenges OPP `#10` inside center circle.
- Existing record — `B_Fouls` `B16` (`BD, z13, #5 Tutul Badsha, other`).
- Rule — Codebook actor accuracy; no unsupported manual override.
- Proposed change — Update `B16`: `fouler_no: 5→6 (Jamal Bhuyan)` pending human shirt confirmation.
- Reason — Manual override in `prepare.py` contradicts visible player positions.
- Impact — Badsha B `−1`, Bhuyan B `+1`.
- Remaining doubt — Confirm exact jersey digit `#6` on full-res replay.

### AG-042 | External-record card/actor attributions without visible video proof (B20, B22)
- Category — report / attribution transparency
- Confidence — probable
- Location — Half 2, `68:14` (`B20`, `t=5036s`) and `84:14` (`B22`, `t=5995s`)
- Evidence — [t=5031s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5031s) (`D_B20_t5035.jpg`) & [t=5990s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5990s) (`D_B22_t5994.jpg`). On `B20`, commentary confirms yellow card off-camera during close-up cut, but `#24` Thakuri fouling identity relies on external match log (`#14` stood closest). On `B22`, replay clearly confirms **`#17` Fahim** pushed opponent, **but no yellow card is shown on video**.
- Existing record — `B20` (`OPP #24, yellow`), `B22` (`BD #17, yellow`).
- Rule — Antigravity / brief footage-evidence rule: distinguish video-verified facts from external-record support.
- Proposed change — Retain with explicit caveat in report/notes that `B20` actor and `B22` booking rely on external match sheet rather than visible card frames.
- Reason — Footage alone cannot independently verify `B20` actor or `B22` card timing.
- Impact — No total change; improves audit honesty.
- Remaining doubt — Check later dead-ball window for delayed card display on `B22`.

### AG-043 | 12 additional previously blank Task A outcomes resolved on video
- Category — wrong field (unnecessary blanks)
- Confidence — confirmed
- Location — Across H1 & H2 (`A1, A6, A9, A11, A15, A24, A29, A38, A41, A44, A53, A55` — plus `A3` in `AG-035` & `A14` in `AG-039`, resolving **14 of 15** blank A outcomes; only **`A10` at `24:09` broadcast splice** stays truly blank!).
- Evidence — Verified across `h1_01`–`h2_08` 4–10 FPS zooms and `F_A1_t126.jpg`. See `proposed_changes.csv` for exact per-row links and timestamps. Also note `A56` (`86:15`, `t=6117s`) remains borderline between `fail` (workbook) and `success` (`h2_09`) — keep flagged for human review.
- Existing record — `A_BoxEntries` 15 blank `outcome` cells.
- Rule — Brief Task A: mark known first touch as `success` or `fail`; leave blank only when genuinely hidden.
- Proposed change — Update 12 rows (`A1, A6, A11, A15, A24, A44, A53 → fail`; `A9, A29, A38, A41, A55 → success`), plus `A1` `zone_from: 11→16`.
- Reason — High-res frame-stepping resolves crowded first touches that 1.5s sampling missed.
- Impact — Dramatically shrinks unknown-outcome range from `6.5–35.5%` / `6.9–27.6%` to **`18.8%`** (BD) and **`18.8–21.9%`** (OPP).
- Remaining doubt — Human spot-check crowded aerial headers (`A6, A29, A38, A55, A56`).

### AG-044 | Task C zone, length, retention, and boundary corrections (C2, C10, C11, C20, C24, C28, C31, C34, C36)
- Category — wrong field
- Confidence — confirmed (except `C34` zone & `C36` boundary = probable)
- Location — Multiple timestamps; see `proposed_changes.csv` for exact row-level URLs. Key highlights: **`C36`** ([t=5627s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5627s)): directly verified `z15→z10`, `retained_5s: yes→no`, and note display `78:11 ≈ 79:56` true elapsed H2 (`boundary=yes` on elapsed clock!); **`C34`** ([t=5113s](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5113s), `D_C34_t5116.jpg`): mandatory targeted check confirms BD sub cut (`69:37–69:48`) hides OPP throw from **`z5`** (workbook wrote `z10` where play resumed), length & retention stay blank; **`C20`** (`39:02`, `D_C20_t2082.jpg`): `long→short`; **`C10`** (`24:58`): `z6→z1, ret: yes→no`; **`C28`** (`53:09`): `ret: yes→no` (borderline tackle at +5s).
- Existing record — `C_ThrowIns` rows listed above.
- Rule — Brief Task C rules (outside column release zone, 15m threshold, 5s retention, 10s boundary rule).
- Proposed change — Apply 12 field updates listed under `AG-044` in `proposed_changes.csv`.
- Reason — Direct video verification of release positions, lengths, and `+5s` possession.
- Impact — Reduces OPP retention from `75.0%` to **`61.9%`** (narrowing gap vs BD's `60.0%` to `+1.9 pp`).
- Remaining doubt — `C34` hidden by sub cut; `C2` & `C28` are close `±0.5s` retention calls.

### AG-045 | Report & pipeline disclosures (shared-throw claim, H2 broadcast dropouts, clock reset)
- Category — report / calculation / coverage
- Confidence — confirmed
- Location — `Group8_report.pdf` p. 1 Table I, p. 3 IV.B, p. 4 V.C; `README.md`; `work/prepare.py`
- Evidence — File audit + `h1_02`, `h1_05`, `h2_01`, `h2_04`, `h2_05`, `h2_10` logs.
- Existing record — Report & README claim **10 shared throws / 7 BD box throws (`1/7 = 14.3%` kept)** and omit major H2 dropouts (`00:59:19` splice, `01:15:39–01:16:08` 29.5s `AVIWEST` blackout, `01:19:11–01:19:22` 12s `AVIWEST` blackout) and the `89:59→00:00` scoreboard reset at `t=6341s`. Also note `A_BoxEntries` / `C_ThrowIns` `boundary` checks rely on the lagging display clock, missing `C36` near true `80:00`.
- Rule — Brief reporting accuracy & coverage transparency.
- Proposed change — Update report text/tables/figures after human sign-off on `AG-001`–`AG-044`: revise shared-throw narrative to **8 shared / 5 BD box throws (`2/5 = 40.0%` kept)**, document all broadcast outages/splices, and explain the `89:59→00:00` clock reset.
- Reason — Eliminating `A3` & `A54` false throw-in links directly alters the headline abstract and Q4 takeaway.
- Impact — Headline abstract, Table I, Table V, Table VI, and Q4/Q6 conclusions.
- Remaining doubt — Group 8 human reviewers must sign off on all proposed edits and regenerate the notebook, figures, PDF, and ZIP from the updated workbook.
