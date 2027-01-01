# Antigravity review instructions — Group 8

**Your first job is to find qualifying plays that the previous reviewer missed anywhere in the available match.** Watch the recording independently before looking at the completed tags. Then check the existing decisions, calculations and submission files. A finding that the current work is correct is useful when you can show what you checked.

Work from the repository root. Record the current commit with `git rev-parse HEAD`. Write your findings in a new `review/antigravity/` directory. Preserve the submitted files, event IDs and earlier reviews. If a review already exists, create a dated subdirectory. Do not push changes or replace the submission during this audit.

## 1. Read these first

1. [Case study brief](CSE490D_Case_Study_Brief.pdf) — read both pages, especially the pitch diagram, six questions, boundary rule and uncertainty rule.
2. [Match assignments](match_assignments%20%281%29.pdf) — confirm Group 8, Nepal vs Bangladesh, 27 September 2022, and the assigned video ID.
3. [Original tagging template](tagging_workbook.xlsx) — read README, Codebook, Zones and Lists. Inspect the three task headers. Ignore the grey example records marked `EX`. Use the exact dropdown values.

The faculty brief and template govern scoring. If they conflict with the implementation, quote the relevant field or section in your finding. Leave the completed workbook, notebook, README and existing review notes closed until you have saved your independent event list.

## 2. Establish what is visible

Use **only the [faculty-assigned T Sports recording](https://www.youtube.com/watch?v=y6rqQDua9Oo)**, video ID `y6rqQDua9Oo`. Do not use highlights, other uploads, older repository drafts or external play-by-play to fill missing action. A written team sheet may support a name or minutes played. It cannot establish an event. Identify any metadata you could not verify.

| Video position | What to check |
|---|---|
| [00:00](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=0s) | The match clock starts around 04:17. The opening 4:17 is unavailable. Leave it unobserved. |
| [Around 43:05](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=2575s) | Watch the last attack and the stoppage. The graphic shows +2. |
| [Around 58:57](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=3527s) | Locate the second-half kick-off. Include play before the clock returns. |
| [Around 1:48:13](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=6483s) | Check the last visible play and transition to post-match scenes. The graphic shows +4. |

Treat these as navigation estimates. Record both elapsed video time and the broadcast match clock. The first-half display freezes at 45:00. The returning second-half display appears to lag elapsed play by about 105 seconds. Check the display at each incident. Mark estimates explicitly. Do not apply one offset to the whole recording or infer an exact whistle from the added-time board.

**If you cannot view the video**, complete the file checks, label the video review incomplete and list inaccessible intervals. Never present a spreadsheet comparison, transcript or frame sample as a continuous viewing.

## 3. Search for missing events first

1. Watch both playing periods continuously in blocks of about five video minutes. Overlap adjacent blocks by ten seconds. Include stoppage time, the start and end of each half, and the moments immediately after camera cuts. Skip the interval only after confirming where play stops and resumes.
2. Save `coverage.csv` with columns `half,video_start,video_end,method,status,gaps,notes`. Record what you actually viewed. Distinguish continuous playback, sampled frames, replay-only material and inaccessible footage. Account for every gap.
3. Log each candidate immediately in `independent_events.csv`. Use your own IDs. Give linked A and C records the same play ID. Record the following fields.

   ```csv
   play_id,task,half,video_time,match_time,time_estimated,team,zone,actor_no,other_player_no,fouled_position,type,card,outcome,retained_5s,boundary,observation,video_url
   ```

4. Rewind at least five seconds before a doubtful event. Slow down or step through frames. Follow the ball to first contact, the five-second mark or the next restart as appropriate. Rewatch from before the cut if the camera switches. Count a replay only once, at the original play.
5. Before opening the existing tags, do another focused sweep of touchline exits, free kicks, referee signals and balls played toward the area. The latest review sampled one frame per second across the full file and examined selected plays more closely. Quick restarts and short exchanges are especially easy to miss.

### What qualifies

| Task | Record | Common mistakes to check |
|---|---|---|
| A — Box entries | A pass from outside intended to reach the attacking box, even if blocked. Include qualifying corners, free kicks and throws. Success requires a teammate to touch it first inside the area. | Check early crosses, cut-backs, chipped passes, blocked deliveries and a second delivery after a clearance. Exclude shots, carries and passes originating inside. A short corner and the subsequent cross are separate decisions. |
| B — Fouls | Every foul given or signalled advantage. Record the team committing it, contact location, both players, fouled player’s position, type and card. | Look for advantage followed by a delayed booking. Follow the restart to distinguish a foul from offside, a throw, treatment or a dropped ball. A fall alone is insufficient. |
| C — Throw-ins | Every actual release by either team. Long means over roughly 15 m or into the box. Check possession five match seconds after release. Winning a foul or a restart off the opponent counts as retained. | Look for quick throws, consecutive throws, throws back to defenders and substitutions hiding the release. A throw into the box also needs an A row. First touch and five-second retention are separate decisions. |

Bangladesh wears green and Nepal red. Use Bangladesh’s frame for both teams. Bangladesh attacks screen left before half-time and screen right after it. Check the pitch lines against the diagram. Use the release zone for A and C, and the infringement zone for B. On a zone line, choose the zone nearer the acting team’s attacking goal. Throws must originate in an outside column.

Use `unknown` for unreadable shirts, leave an unclear target blank as instructed, and write `unclear` with the reason in the note. Distinguish an uncertain event from a certain event with an uncertain detail. Never convert a hidden first touch into a failure solely because it is hidden.

## 4. Reconcile your list with the current work

Open these files only after saving your independent list.

| File | Review action |
|---|---|
| [Group8.xlsx](outputs/Group8-01a2b79f/Group8.xlsx) | Compare Players, A_BoxEntries, B_Fouls and C_ThrowIns row by row. Column O contains the TS video position. Use task plus event ID, not the Excel row number. |
| [Review log](work/reviewlog.md) and [Member 1 checklist](outputs/Member1_review.html) | Revisit earlier judgment calls in the [full recording review](review/full-recording.md) and use the [event map](review/event-map.csv) for previous IDs. The checklist covers only Member 1 and one shared event. |
| [Executed notebook](outputs/Group8-01a2b79f/Group8_analysis.ipynb) | Section 7 links to the plays. Check sections 1–6 against your own counts. |
| [Report](outputs/Group8-01a2b79f/Group8_report.pdf), [figures](outputs/Group8-01a2b79f/figures/) and [ZIP](outputs/Group8_files.zip) | Check every result, event reference, map and packaged copy. |
| [Raw tags](work/coded.txt), [preparation](work/prepare.py), [prepared data](work/data.json) and [analysis](work/analysis.py) | Trace differences to their source. Check manual overrides, clock conversion, half, zone, team and player lookups. The prepared workbook can differ from the raw text. |

Match by half, task, TS video time, team and play sequence. Begin within about five seconds, then widen manually if clocks drift. Search nearby rows and the other tasks before proposing an addition. A wrong timestamp or team may explain a mismatch. Keep separate releases close together distinct.

Save `reconciliation.csv` with `play_id,task,existing_id,result,finding_id,reason`. Cover every independent candidate and every existing row. Use `matched`, `missing`, `existing_only`, `duplicate`, `field_difference` or `uncertain`. Rewatch unmatched plays in both directions. Give priority to confirmed omissions and missing A/C counterparts.

### Targeted checks after the independent pass

- Reconsider [the excluded shot at 42:04](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=2263s) for shot versus cross, [A40 at 62:31](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=4690s) for intended depth and [C35 near 69:46](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5103s) for a hidden throw. Preserve unresolved judgments where evidence is insufficient.
- Check [the 49:30 collision](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=3909s) together with [the restart](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=3976s). Determine independently whether a foul was awarded.
- Filter every blank outcome, length, retention and fouled position, plus unknown shirts and card decisions. Check player availability against substitutions. Do not assume matching shirt numbers across teams identify the same player.
- Check ten seconds on both sides of 20:00, 40:00, 60:00 and 80:00 on the match clock. These are provisional five-member splits. Check A4, A28 and A32 for uncertain inclusion. Check C38 near elapsed minute 80 and C7 at 20:02 and look for other boundary plays. Keep one combined row per task with `boundary=yes`. Human reviewers still need to sign off.
- Check the [chip at 76:08](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5506s) separately from the [carry at 76:20](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5518s). Only the chip is included as A51. Check the intended depth. Reconsider the first goal’s zone using the extended penalty-area line for both B6 and A9. Start the five-second check for C33 at video 1:21:14.5.
- After the independent pass, compare your calls with the [latest decisions](review/project-recheck.md) and [field comparisons](review/field-recheck.csv). The earlier proposals use different event IDs. Use the [event map](review/event-map.csv) to find the matching plays.

## 5. Write every anomaly so Group 8 can reproduce it

Create `findings.md`. Start with confirmed missed events in chronological order, then possible omissions, incorrect or duplicate tags, and calculation or report problems. Give each issue a stable ID such as `AG-001`. Use this template once per issue. Replace the placeholders with observed facts.

```md
### AG-___ | Short description
- Category — missing event / missing linked row / duplicate / wrong field / calculation / report / coverage
- Confidence — confirmed / probable / unresolved
- Location — half, match clock, elapsed video time, and whether estimated
- Evidence — timestamped faculty link, viewing window, visible sequence and restart or first touch
- Existing record — sheet and event ID, or “absent between [IDs]”. For a report issue give page and table.
- Rule — applicable codebook field or brief section
- Proposed change — exact old and new values, or complete proposed row with unknowns labelled
- Reason — why the evidence supports the change and which alternative explanations were checked
- Impact — affected counts, denominators, player credits, maps, tables and conclusions
- Remaining doubt — what a human still needs to check
```

For each video link use `https://www.youtube.com/watch?v=y6rqQDua9Oo&t=SECONDSs`. Replace `SECONDS` with elapsed video seconds about five seconds before the action. For a delayed restart, include a second link. For file-only discrepancies, give the exact sheet, cell, notebook section or PDF page instead.

Also save `proposed_changes.csv` with the header below. Use one row per changed field. For an addition, put the complete row in the sheet’s column order in `proposed_value`, quote it as a CSV field, and use a temporary ID such as `NEW-A-01`. Link related A/C proposals through the same finding ID. Preserve the current IDs for comparison.

```csv
finding_id,confidence,action,sheet,event_id,field,current_value,proposed_value,video_time,match_time,evidence_url,reason
```

## 6. Audit the numbers and finish

Recalculate from the workbook independently before comparing with these **baseline values**. Differences require investigation. Never adjust observations to force agreement.

| Task | Bangladesh | Nepal | Total |
|---|---:|---:|---:|
| A | 28 | 31 | 59 |
| B committed | 13 | 8 | 21 |
| C | 21 | 21 | 42 |

- Check the nine shared throws individually. The current 122 task rows represent 113 distinct plays. A missing linked row changes task totals without necessarily adding another play.
- Reconcile the six provisional rows separately. Without them the workbook has 54 entries, 21 fouls and 41 throws. Check success rates using known outcomes only. Six A outcomes and seven C outcomes are unresolved. Recompute percentages after changes. Compare original totals, confirmed corrections only, and the possible impact of unresolved cases separately.
- Check all 25 cells in each map, both halves, player credits and per-90 rates. Count each named player once per event within a task. Confirm the 990 player-minutes per team convention and the missing-opening limitation. Check that the four-page report answers Q1–Q6 and states that 00:00–04:17 is unavailable.
- Inspect [the verifier](work/verify_v2.py) before running it in a disposable copy with the project dependencies. It executes notebook code and checks fixed baseline values. From the copy’s root run `cd work` followed by `python verify_v2.py`. A pass establishes file consistency only. If rerunning the notebook, use a copy because it writes figures.

Finish with a short summary for Group 8. Give the commit reviewed, actual viewing method and coverage gaps, confirmed misses by task, unresolved candidates, proposed before/after totals, and links to all five audit files. If no confirmed misses were found, say so and state what you could not check. Do not invent anomalies, claim human sign-off or claim complete coverage without evidence.
