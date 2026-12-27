# Nepal 3–1 Bangladesh | Match analysis

**CSE490D · Group 8 · International friendly · 27 September 2022 · Kathmandu**

Bangladesh attempted 33 deliveries into the box and Nepal attempted 29. Two Nepal free kicks from opposite flanks led to headed goals by Anjan Bista. Bangladesh kept possession for five seconds after just one of its nine throws into the box.

## Reviewed files

[Four-page report](outputs/Group8-01a2b79f/Group8_report.pdf) · [Tagged workbook](outputs/Group8-01a2b79f/Group8.xlsx) · [Executed notebook](outputs/Group8-01a2b79f/Group8_analysis.ipynb) · [Download all six files](outputs/Group8_files.zip?raw=true)

| Task | Bangladesh | Nepal | Total |
|---|---:|---:|---:|
| Box entries | 33 | 29 | 62 |
| Fouls committed | 14 | 9 | 23 |
| Throw-ins | 24 | 19 | 43 |

Twelve throw-ins also counted as box entries. The 128 rows describe **116 distinct plays**. Both teams use the same 25 zones with Bangladesh attacking upwards.

![Box entry origins for Bangladesh and Nepal](outputs/Group8-01a2b79f/figures/entries.png)

[Foul maps](outputs/Group8-01a2b79f/figures/fouls.png) · [Throw-in maps](outputs/Group8-01a2b79f/figures/throws.png)

## Evidence and limitations

The [assigned T Sports broadcast](https://www.youtube.com/watch?v=y6rqQDua9Oo) starts around 04:17 on the match clock. [Action Sports HD](https://www.youtube.com/watch?v=GT9g-MiCGfg) covers the opening. The second review sampled frames at 1.5-second intervals and examined disputed sequences more closely. Fast restarts and camera cuts may still conceal events.

The [review log](work/reviewlog.md) traces the original eight flags, five additions and one removal. Three cases remain provisional. A23 may be a shot, A41 may target a player outside the box, and a substitution cut hides C37. The notebook also reports results with those cases excluded. Seventeen entry outcomes remain unknown.

The AI tagger IDs identify time intervals. Group member details and the two adjacent reviewers’ check of A49 at 69:53 are pending.

## Reproduce the analysis

Use Python 3.12 in a virtual environment. From the repository root, run the following commands to install the notebook dependencies and verify the saved deliverables.

```sh
python -m pip install -r requirements.txt
cd work
python verify_v2.py
```

To regenerate the executed notebook and figures from the workbook, run `python notebook.py` from `work/`. Alternatively, open the notebook in Jupyter with `Group8.xlsx` alongside it and run all cells. The PDF and ZIP are fixed snapshots. The verifier compares the saved files with the packaged copies, so run it before regenerating outputs.

## Repository contents

- [Case study brief](CSE490D_Case_Study_Brief.pdf), [match assignments](match_assignments%20%281%29.pdf) and [original template](tagging_workbook.xlsx) contain the course materials.
- [outputs/](outputs/) contains the reviewed deliverables.
- [work/](work/) contains the event records, analysis, workbook and report builders, previews, logs and verification scripts. The spreadsheet builder uses Node.js and `@oai/artifact-tool`. The report builder uses ReportLab and Windows Times New Roman fonts. The frame sampling utility expects local video files.
- [work/v1/](work/v1/) and [work/v1.zip](work/v1.zip) preserve the earlier draft for comparison. Use the files in `outputs/` for the current analysis.
