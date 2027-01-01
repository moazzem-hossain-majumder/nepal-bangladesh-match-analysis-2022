# Nepal 3–1 Bangladesh | Match analysis

**CSE490D · Group 8 · International friendly · 27 September 2022 · Kathmandu**

The revised workbook lists 28 box entries for Bangladesh and 31 for Nepal. Two of Bangladesh’s 16 crosses reached a teammate first (12.5%). Nepal scored twice from free kicks delivered from opposite flanks. Bangladesh kept possession on 11 of 17 throws with a clear five-second outcome (64.7%) and Nepal on 12 of 18 (66.7%).

[Review of the six flags and other corrections](review/full-recording.md) · [Video coverage](review/coverage.csv) · [Previous review](review/project-recheck.md) · [Earlier decisions on 45 findings](review/decisions.md) · [Old and new event IDs](review/event-map.csv) · [Original independent audit](review/antigravity/findings.md)

## Reviewed files

[Four-page report](outputs/Group8-01a2b79f/Group8_report.pdf) · [Tagged workbook](outputs/Group8-01a2b79f/Group8.xlsx) · [Executed notebook](outputs/Group8-01a2b79f/Group8_analysis.ipynb) · [Download all six files](outputs/Group8_files.zip?raw=true)

| Task | Bangladesh | Nepal | Total |
|---|---:|---:|---:|
| Box entries | 28 | 31 | 59 |
| Fouls committed | 13 | 8 | 21 |
| Throw-ins | 21 | 21 | 42 |

Nine throw-ins also counted as box entries. The 122 rows describe **113 distinct plays**. Both teams use the same 25 zones with Bangladesh attacking upwards.

![Box entry origins for Bangladesh and Nepal](outputs/Group8-01a2b79f/figures/entries.png)

[Foul maps](outputs/Group8-01a2b79f/figures/fouls.png) · [Throw-in maps](outputs/Group8-01a2b79f/figures/throws.png)

## Evidence and limitations

The [faculty video](https://www.youtube.com/watch?v=y6rqQDua9Oo) is the only footage used. **The first 4 minutes and 17 seconds are missing.** No events have been added for that period. Counts cover available play. Reported player minutes cover the full match, so rates for starters may be understated.

| Video position | Observation |
|---|---|
| 00:00 | Match clock reads 04:17 |
| About 43:05 | First half ends, +2 shown |
| About 58:57 | Second half begins |
| About 1:48:13 | Last visible play, +4 shown. The recording continues with post-match coverage. |

[Member 1 checklist](outputs/Member1_review.html) · [Review log and direct video links](work/reviewlog.md)

The five provisional match-clock intervals split at 20:00, 40:00, 60:00 and 80:00. C7 at 20:02 needs both M1 and M2 to review it. The AI labels identify time slots. Group details and student verification remain pending.

Of the six flags in `6b3a3ac`, A4 counts as a long throw into the area and A32 was removed. Four remain open. Two other plays now need a decision, a possible shot at 69:54 and a possible pass in added time. The [review](review/full-recording.md) links to the footage and shows the old and new numbers.

**The six current provisional rows are A27, A38, A45, A49, A57 and C35.** Excluding them leaves 28 Bangladesh entries and 26 Nepal entries, 21 fouls and 41 throws. Six first touches and seven five-second outcomes are unclear. The measured entry rates are 4/24 (16.7%) for Bangladesh and 6/29 (20.7%) for Nepal. The workbook counts the provisional attempts in these figures.

The first goal affects the zone comparison. Using zone 1 for B6 and A9 gives 21 of 31 Nepal attempts in zones where Bangladesh fouled. If both were in zone 6, the overlap would fall to 13 of 31. The notebook shows both calculations.

The broadcast jumps at video 59:19, freezes and loses signal around 1:15:39–1:16:08 and 1:19:11–1:19:23, and resets after match 89:59. The second-half display lags elapsed play by roughly 105 seconds. Also check C38 around elapsed minute 80. The latest AI review sampled one frame per second across the full 1:52:50, then checked selected sequences in closer detail with replays and commentary. Fast actions between samples or during camera cuts can be missed. Player names and nominal minutes are carried forward from the original roster.

## Reproduce the analysis

Use Python 3.12 in a virtual environment. From the repository root, run the following commands to install the notebook dependencies and verify the saved deliverables.

```sh
python -m pip install -r requirements.txt
cd work
python verify_v2.py
```

To regenerate the executed notebook and figures from the workbook, run `python notebook.py` from `work/`. Alternatively, open the notebook in Jupyter with `Group8.xlsx` alongside it and run all cells.

The full build **overwrites the workbook** from [coded.txt](work/coded.txt) and the roster in [prepare.py](work/prepare.py). Save any manual corrections in the source first. From the work directory run `python prepare.py`, `node build.mjs`, `python notebook.py`, `python snapshot.py`, `python paper.py`, `python render.py`, `python package_review.py`, then `python verify_v2.py`. Update the event map for retimed plays or changes in numbering. Review the written conclusions in paper.py and last.py and the expected counts in verify_v2.py when data changes. The PDF and ZIP are fixed snapshots.

## Repository contents

- [Case study brief](CSE490D_Case_Study_Brief.pdf), [match assignments](match_assignments%20%281%29.pdf) and [original template](tagging_workbook.xlsx) contain the course materials.
- [outputs/](outputs/) contains the reviewed deliverables.
- [work/](work/) contains the event records, analysis, workbook and report builders, previews, logs and verification scripts. The spreadsheet builder uses Node.js and `@oai/artifact-tool`. The report builder uses ReportLab and Windows Times New Roman fonts. The frame sampling utility expects local video files.
