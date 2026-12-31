> Historical preliminary review. See [final decisions](decisions.md) for the completed audit and [ID lookup](event-map.csv) for renumbering.

# Group 8 review of Antigravity's findings

**Recommendation — apply corrections individually.** The [audit](antigravity/findings.md) identified genuine omissions. Its proposed totals are unsafe to submit because one addition is a replay and several other decisions remain open.

I compared the [proposed changes](antigravity/proposed_changes.csv) with the baseline data at `eca65d8`, checked the arithmetic in memory and inspected sampled frames from the faculty T Sports recording at all 14 claimed additions and selected disputes. This was a targeted 360p visual review. I did not independently verify every deletion, player, outcome or second of play. The opening through approximately 04:17 on the match clock is absent. All links below use **video time**, with a short lead-in.

## Decisions on the 14 proposed additions

| ID | Video | Recommendation and evidence |
|---|---|---|
| AG-001 | [00:46](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=41s) | Likely Bangladesh entry. The ball travels through to Nepal's keeper. Check the intended target before assigning the pass type. This is in the first member's section at match 05:04. |
| AG-002 | [16:02](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=957s) | Plausible Nepal delivery. Check the position of the interception across the camera cut and confirm the passer before adding #8. |
| AG-003 | [17:44](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=1059s) | Hold. I could distinguish one clear restart near 17:47. A second row needs a separate release and another ball out before C9. |
| AG-004 | [20:04](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=1199s) | Hold. The long kick is visible. The aerial contest appears short of the area. Check intended depth. |
| AG-005 | [21:47](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=1302s) | Hold. The shot and rebound do not establish that the preceding pass was received inside. Check the first touch against the penalty line. |
| AG-006 | [36:26](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=2181s) | Hold. Check whether the delivery started outside the box. Decide the offside question separately from B11. |
| AG-007 | [1:08:26](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=4101s) | Support adding a Nepal throw. #6 receives the ball at the line, lifts it overhead and releases around 1:08:26.5. |
| AG-008 | [1:28:51](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5326s) | Support adding a Nepal throw. The close view shows the release. Verify length and possession at five seconds separately. |
| AG-009 | [1:34:08](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5643s) | Plausible Bangladesh entry. The keeper collects the long delivery. Check the target and passer number. |
| AG-010 | [1:40:26](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=6021s) | Hold. The free kick is visible. Check the landing point near the edge and the taker's identity. |
| AG-011 | [1:40:38](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=6033s) | Hold. The sampled action is wide. I could not establish a pass aimed into the box. |
| AG-012 | [1:41:42](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=6097s) | **Reject.** This repeats [B23](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=6082s) in slow motion. The frame at 1:41:42 matches about 1:41:25.17. The surrounding players and challenge repeat in the same order. Count the foul once. |
| AG-013 | [1:44:48](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=6283s) | Support adding a Nepal throw. At the far AFC board the player picks up the ball, raises it overhead and throws to a nearby teammate. |
| AG-014 | [1:47:28](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=6443s) | Strong candidate. Bangladesh deliver from the far wing and Nepal clear. Check the contact point and origin zone before final coding. |

## Other corrections that matter

- **AG-036** — I incorrectly linked A54 and C38. [Watch #12 throw](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5756s) around 1:35:58. The ball reaches #2 outside the area, then he crosses around 1:36:02. Keep both task rows and separate their times, players and descriptions. Recheck C38 possession five seconds after release. For **AG-035**, the [interruption around A3/C1](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=228s) leaves that split uncertain.
- **AG-037** — [Watch 1:02:20–1:02:49](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=3740s). Bangladesh take a clear throw around 1:02:35 between the earlier C26 sequence and a later Nepal delivery near 1:02:44. Log the Bangladesh throw. Review C26 and A28 separately before replacing either. The proposed team changes alone would leave old timestamps attached.
- **AG-038** — [A57](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=6120s) comes from the near, lower side as Bangladesh attack right. Keep zone 5 unless stronger evidence supports zone 1.
- **AG-041/042** — The actor override for source 3678 exists in `work/prepare.py`. It cannot establish the shirt number. Verify B16, B20 and B22 against visible evidence and leave unsupported details unknown.
- **AG-022/045** — [59:58](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=4537s) and [63:29](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=4749s) freeze before the feed goes black. Disclose the missing play. A hidden corner remains hypothetical. The [clock resets after 89:59](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=6339s). Keep video and broadcast times separate.

## Arithmetic and file checks

The current 60 A + 23 B + 40 C = 123 task rows represent 113 plays under the existing links. Applying the audit's confirmed proposals mechanically gives 64 A + 22 B + 42 C = 128. Removing only the replay from that scenario gives 127 rows, **not a final total**.

The sensitivity scenario as written gives **128 + 6 − 3 = 131**, not 132. Task A starts at 32 Bangladesh and 32 Nepal. AG-016/017 add two Bangladesh entries and AG-020 adds one Nepal entry. Removing A21, A31 and A39 leaves **33 Bangladesh and 31 Nepal**, or 64 A, alongside 23 B and 44 C. Recalculate distinct plays after resolving AG-017 against C23 and AG-018 against C24.

Before rebuilding, reconcile time, player name, number and notes together. AG-044 mentions C7 without a matching change row. Recalculate the shared throws and retention denominators from the reviewed events before quoting 2/5. The nine proposed deletions and remaining outcome edits still need individual decisions. No submission files or original audit files were changed in this check.
