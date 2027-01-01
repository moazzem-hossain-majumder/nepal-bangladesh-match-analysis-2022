# Group 8 | Corrections after the second review

> Historical review at `6b3a3ac`. For current totals and event numbers see the [full recording review](full-recording.md) and [ID map](event-map.csv). The comparisons below use the old workbook.

**22 workbook rows changed from commit `29abf35`.** Eight changes were in box entries, six in fouls and eight in throws. The totals remain 60 entries, 21 fouls and 42 throws. A51 now covers a different action. The carry has been removed and the earlier chip is marked for review.

The [report](../outputs/Group8-01a2b79f/Group8_report.pdf), [workbook](../outputs/Group8-01a2b79f/Group8.xlsx), [notebook](../outputs/Group8-01a2b79f/Group8_analysis.ipynb), figures, [ZIP](../outputs/Group8_files.zip) and [member checklist](../outputs/Member1_review.html) use the revised rows. Use the [event map](event-map.csv) for earlier IDs. The old A52 has been removed. IND-102 is the source of the new A51.

The [48-row comparison](field-recheck.csv) covers the 47 plays with field differences that had no finding number in the [earlier audit](antigravity/reconciliation.csv). A22 and C18 refer to the same throw. Twenty rows changed, seven kept their earlier values, C7 had already been corrected and 20 lack enough evidence for the proposed changes. The CSV keeps the earlier observations beside the applied decisions. Two further corrections, B19 and C39, came from checks outside these 48 rows.

I checked selected sequences around all 47 plays, the five open inclusions and several linked events using only the faculty's [T Sports recording](https://www.youtube.com/watch?v=y6rqQDua9Oo). This was a targeted visual check at up to 360p without audio. I did not watch all 114 plays continuously or independently verify the roster minutes. The recording begins at match 04:17. The missing opening, cuts and freezes prevent a complete count.

## Changes in the first 20 minutes

1. **B5, match 14:23.** [Watch the challenge](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=602s) and [watch the player stand up](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=628s). The Bangladesh player getting up beside the penalty arc wears **No. 10**. The revised `B_Fouls!J6:L6` gives 10, Hemanta Biswas and AM. I could not separate Nepal Nos. 4 and 32 well enough to identify the fouler.
2. **B6 and A9, match 17:01 and 17:42.** Pause at [the foul](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=761s) and [the stationary ball](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=801s). Extend the front edge of Bangladesh's penalty area to the near touchline. Both positions appear closer to the goal line than that extension. I changed `B_Fouls!G7` and `A_BoxEntries!G10` to zone 1. The camera angle makes the exact boundary uncertain.
3. **A4 and C7.** The picture goes black around [03:53](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=230s). Leave A4's first touch unresolved. Check [C7 at match 20:02](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=939s) with M2 and keep one combined row. The current length is already long.

The [M1 checklist](../outputs/Member1_review.html) covers 23 task rows across 21 plays, plus the shared C7 check. The 11 M1 lines in the new CSV cover only the earlier differences.

## Player credits supported by the footage

Names and positions come from the workbook's Players sheet. A foul counts once for each player involved. Only the first player committed it.

| Event and match time | Excel cells | What to look for |
|---|---|---|
| [B16 · 53:19](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=4137s) | `B_Fouls!H17:L17` | Green No. 11 Rakib Hossain challenges red No. 13 Tej Tamang (CM). The shirts are clearest just before the fall. |
| [B17 · 57:04](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=4363s) | `B_Fouls!H18:L18` | Follow both players until video 1:12:58. Rakib Hossain (11) sits up. Suman Aryal (6, FB) gets up next to him. The exact contact remains unclear. |
| [B18 · 60:49](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=4588s) | `B_Fouls!H19:L19` | Bishwanath Ghosh (12) makes the challenge. Rakib (11) takes the loose ball. The close-up shows Bimal Gharti Magar (10, ST) sitting on the ground. |
| [C37 · 75:09](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5448s) | `C_ThrowIns!H38:I38` | Pause at 1:30:51. Nepal No. 6 Suman Aryal holds the ball overhead. No. 21 Manish Dangi is already infield. Aryal now has the thrower credit. |
| [C39 · 80:16](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5755s) | `C_ThrowIns!J40:K40` | Ghosh throws directly to unmarked No. 2 Rahmat Mia outside the area. The note, A54 and page 3 already describe him receiving it. Mia now has the receiver credit. |
| [C41 · 83:21](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5937s) | `C_ThrowIns!H42:I42` | Follow No. 14 Tariq Kazi as he chases the ball out, picks it up and throws back to his goalkeeper. Keep the goalkeeper as receiver. |

**Effect on page 2.** With B16–B18 credited, we can identify the Nepal player in 12 of Bangladesh's 13 fouls, up from nine. Magar draws four, Bista and Tamang three each, Shrestha and Aryal one each. Only B8 remains unidentified in zone 20. Table II and the paragraph below it now reflect these changes.

**Effect on page 4.** The following figures are a recalculation using B5, B16–B18, C37, C39 and C41 only. The minutes are unchanged. Three more foulers become known, taking the total to 13 of 21. Identified throwers rise to 29 of 42.

| Player | Task | Previous count / per 90 | Revised count / per 90 |
|---|---|---:|---:|
| Hemanta Biswas | B | 2 / 2.22 | 3 / 3.33 |
| Rakib Hossain | B | 1 / 1.00 | 3 / 3.00 |
| Bishwanath Ghosh | B | 2 / 2.00 | 3 / 3.00 |
| Tej Tamang | B | 3 / 3.00 | 4 / 4.00 |
| Bimal Gharti Magar | B | 3 / 3.21 | 4 / 4.29 |
| Suman Aryal | B | 1 / 1.00 | 2 / 2.00 |
| Suman Aryal | C | 3 / 3.00 | 4 / 4.00 |
| Manish Dangi | C | 1 / 3.46 | 0 / 0.00 |
| Rahmat Mia | C | 10 / 10.00 | 11 / 11.00 |
| Tariq Kazi | C | 0 / 0.00 | 1 / 3.00 |

Mia still took ten throws. His extra involvement comes as the receiver. Page 4 now compares Magar, Bista and Tamang.

## Timing and event definitions

| Event | Decision and evidence |
|---|---|
| **A51** | [At 76:20](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5518s) the runner takes the ball over the line at his feet. The codebook excludes carries. [At 76:08](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5506s) the passer chips towards a runner entering the box. A defender cuts the ball out near the arc. The two actions are 13 video seconds apart. Only the chip counts, as a failed lofted pass from estimated zone 9. The intended depth remains uncertain. |
| **C33** | [The throw](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=4864s) was tagged at 65:24. Release is about video 1:21:14.5, displayed 65:33. The ball travels down the far side towards the corner. The length is now long. Five seconds after release, the ball is in flight around the header following A42. Possession is blank. A42 remains a successful cross. |
| **B19** | [Contact by the boards](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5033s) occurs around video 1:23:56, displayed 68:14–15. The players are down by the former tag of 68:18. The report and workbook now use 68:14. |
| **C27 and C40** | The C27 note now agrees with [A30](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=3876s). Rakib heads wide and Nepal take a goal kick. The C40 note includes [Khadka’s header in A55](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5867s). These are observed first touches in crowded areas. Both throwers’ intended targets remain unclear, so the C receiver fields stay blank. |
| **Other timing changes** | C12 now uses 29:20, A20 uses 31:49, A36 uses 56:53 and C30 uses 58:27. Video links now follow the releases more closely. The displayed clock can change within a single video second. |

## Changes to the results

* **Crosses.** [A35](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=4329s) and [A36](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=4352s) come through the air from the Bangladesh left. Both are failed crosses from estimated zone 16. This changes the rate from 2/15 (13.3%) to **2/17 (11.8%)**. A20 starts farther back in zone 20. A26 and A41 are high deliveries from deep and are now lofted passes. A27’s note now describes the airborne cross.
* **First goal.** Using zone 1 for B6 and A9 gives **20/31** Nepal entries in zones where Bangladesh fouled. Nine other attempts start in zone 1. With the pair in zone 6, the overlap would fall to **12/31**. The notebook tests both positions. The goals from the two free kicks remain the same.
* **Throws.** Bangladesh took 17 long throws out of 20 classified (85%). They kept 11 of 17 with a known five-second result (64.7%). Nepal kept 12 of 18 (66.7%). The earlier comparison gave both teams 12 of 18.
* **Uncertain inclusions.** A4, A28, A32, A40, A51 and C35 are flagged. Leaving all six out gives 55 entries, 21 fouls and 41 throws. The saved rows have six blank first touches, four blank fouled-player positions, one blank card, two blank throw lengths and seven blank possession outcomes. The notes explain each gap.

## File checks

* The [brief](../CSE490D_Case_Study_Brief.pdf) asks for the time split in the report. Page 1 now includes all five provisional intervals and identifies the missing opening. Names, section and group sign-off remain pending.
* The notebook now handles added minutes and seconds separately. For example, 45+1:45 represents 46 minutes and 45 seconds after kickoff. C7 remains the only row within ten seconds of the four handovers.
* The [verification script](../work/verify_v2.py) checks the workbook against the data, the 32 player rows, both teams in both halves, the three figures in the notebook and PDF, and the six packaged files. The figures and tables reflect the current data. No file check establishes whether a camera cut hid a play.
