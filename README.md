# Nepal 3–1 Bangladesh | Match analysis

**CSE490D · Group 8 · International friendly · 27 September 2022 · Kathmandu**

Bangladesh attempted 29 box entries and Nepal 31. Nepal scored twice from free kicks delivered from opposite flanks. Each side retained 12 of 18 throw-ins with a known five-second outcome. Bangladesh kept one of five throws into the area with a known result. One further Bangladesh box throw remains unresolved.

[Decisions on all 45 findings](review/decisions.md) · [Old and new event IDs](review/event-map.csv) · [Original independent audit](review/antigravity/findings.md)

## Reviewed files

[Four-page report](outputs/Group8-01a2b79f/Group8_report.pdf) · [Tagged workbook](outputs/Group8-01a2b79f/Group8.xlsx) · [Executed notebook](outputs/Group8-01a2b79f/Group8_analysis.ipynb) · [Download all six files](outputs/Group8_files.zip?raw=true)

| Task | Bangladesh | Nepal | Total |
|---|---:|---:|---:|
| Box entries | 29 | 31 | 60 |
| Fouls committed | 13 | 8 | 21 |
| Throw-ins | 21 | 21 | 42 |

Nine throw-ins also counted as box entries. The 123 rows describe **114 distinct plays**. Both teams use the same 25 zones with Bangladesh attacking upwards.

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

The five provisional match-clock intervals split at 20:00, 40:00, 60:00 and 80:00. C7 at 20:02 needs both M1 and M2 to review it. The AI labels identify time slots. Group details remain pending. Five uncertain inclusions remain flagged in the workbook. Removing A4, A28, A32, A40 and C35 gives 56 entries, 21 fouls and 41 throws. Six first touches and six five-second outcomes remain unknown. The group has not yet signed off.

The broadcast jumps at video 59:19, freezes and loses signal around 1:15:39–1:16:08 and 1:19:11–1:19:23, and resets after match 89:59. The second-half display lags elapsed play by roughly 105 seconds. Also check C38 around elapsed minute 80. Event revisions use targeted frames and selected commentary from the assigned video only. Player names and nominal minutes are carried forward from the original roster.

## Reproduce the analysis

Use Python 3.12 in a virtual environment. From the repository root, run the following commands to install the notebook dependencies and verify the saved deliverables.

```sh
python -m pip install -r requirements.txt
cd work
python verify_v2.py
```

To regenerate the executed notebook and figures from the workbook, run `python notebook.py` from `work/`. Alternatively, open the notebook in Jupyter with `Group8.xlsx` alongside it and run all cells. Full rebuild order from the work directory is `python prepare.py`, `node build.mjs`, `python notebook.py`, `python snapshot.py`, `python paper.py`, `python render.py`, `python package_review.py`, then `python verify_v2.py`. Review and revise the written conclusions in paper.py and last.py when data changes. The PDF and ZIP are fixed snapshots. The verifier compares the saved files with the packaged copies, so run it before regenerating outputs.

## Repository contents

- [Case study brief](CSE490D_Case_Study_Brief.pdf), [match assignments](match_assignments%20%281%29.pdf) and [original template](tagging_workbook.xlsx) contain the course materials.
- [outputs/](outputs/) contains the reviewed deliverables.
- [work/](work/) contains the event records, analysis, workbook and report builders, previews, logs and verification scripts. The spreadsheet builder uses Node.js and `@oai/artifact-tool`. The report builder uses ReportLab and Windows Times New Roman fonts. The frame sampling utility expects local video files.
