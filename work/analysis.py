# %% md
# Group 8 | Bangladesh at Nepal
**CSE490D · International friendly · Kathmandu · 27 September 2022**

Keep `Group8.xlsx` beside this notebook. Run all cells in Python 3.10+ with pandas, numpy, matplotlib and IPython. The reader uses Python's standard library for XLSX data. The figures display here and save into `figures/` at print resolution. The report is a fixed snapshot. Repeat the analysis after any edits.

**Coverage.** The faculty video opens at match time 04:17. No events are inferred for the missing opening. The three sheets cover the available play only. Five AI labels denote proposed review intervals and do not identify students. The latest AI review sampled one frame per second across all 1:52:50, including the interval and post-match footage. Selected plays were checked at shorter intervals with replays and commentary from the same recording. Quick actions can fall between samples.

# %% md
## 1. Read the combined template and check the data
The code locates tabs by name, preserves time strings, skips the template example if present and checks coded values against the workbook's Lists sheet. It checks duplicate events within a task and pairs deliveries tagged in both A and C.
# %%
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import posixpath, re, html
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from IPython.display import display, Image, HTML

source = Path("Group8.xlsx")
figures = Path("figures")
figures.mkdir(exist_ok=True)
pd.set_option("display.max_columns", 25)

def read_tabs(file):
    with ZipFile(file) as z:
        def xml(name):
            return ET.fromstring(z.read(name))
        ss = ["".join(t.text or "" for t in item.findall(".//{*}t"))
              for item in xml("xl/sharedStrings.xml")] if "xl/sharedStrings.xml" in z.namelist() else []
        rels = {e.get("Id"):e.get("Target") for e in xml("xl/_rels/workbook.xml.rels")}
        tabs = {}
        for tab in xml("xl/workbook.xml").findall(".//{*}sheet"):
            name = tab.get("name")
            if name not in ["Players","Lists","A_BoxEntries","B_Fouls","C_ThrowIns"]:
                continue
            target = rels[tab.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")]
            path = posixpath.normpath(posixpath.join("xl", target)).lstrip("/")
            rows = []
            for row in xml(path).findall(".//{*}sheetData/{*}row"):
                record = {}
                for c in row.findall("{*}c"):
                    col = re.match("[A-Z]+", c.get("r"))[0]
                    val = c.findtext("{*}v")
                    if c.get("t")=="s":
                        val = ss[int(val)]
                    elif c.get("t")=="inlineStr":
                        val = "".join(t.text or "" for t in c.findall(".//{*}t"))
                    elif val and c.get("t","n")=="n":
                        val = int(float(val)) if float(val).is_integer() else float(val)
                    if val not in (None,""):
                        record[col] = val
                if record:
                    rows.append(record)
            tabs[name] = pd.DataFrame([{h:r.get(k) for k,h in rows[0].items()}
                                      for r in rows[1:] if r.get("A")!="EX"])
        return tabs

tabs = read_tabs(source)
P, L, A, B, C = [tabs[k] for k in ["Players","Lists","A_BoxEntries","B_Fouls","C_ThrowIns"]]
A = A.rename(columns={"zone_from":"zone"})
B = B.rename(columns={"team_fouling":"team"})
tasks = {"A":A,"B":B,"C":C}
teams = ["BD","OPP"]
assert not P.duplicated(["team","shirt_no"]).any()
assert P.groupby("team").minutes_played.sum().to_dict() == {"BD":990,"OPP":990}
assert P.position.isin(L.iloc[:,7].dropna()).all()
assert P.minutes_played.between(1,90).all()
common = {"boundary":0,"team":1,"half":2,"zone":3,"responsible":6}
extra = {"pass_type":4,"outcome":5,"fouled_position":7,"foul_type":8,"card":9,"length":10,"retained_5s":0}
def clock_seconds(value):
    match = re.fullmatch(r"(\d+)(?:\+(\d+))?:([0-5]\d)", value)
    if match is None:
        raise ValueError(f"Invalid match clock {value!r}")
    minute, added, second = match.groups()
    return 60 * (int(minute) + int(added or 0)) + int(second)

assert clock_seconds("45+1:45") == 46 * 60 + 45
assert clock_seconds("90+2:19") == 92 * 60 + 19
for key,d in tasks.items():
    assert d.event_id.is_unique and d.event_id.notna().all()
    assert d[["tagger_id","half","match_time","zone","team","boundary","note"]].notna().all().all()
    assert not d.duplicated(["half","team","match_time","zone"]).any()
    for col,ix in {**common,**extra}.items():
        if col in d:
            choices = set(L.iloc[:,ix].dropna().astype(str))
            assert set(d[col].dropna().astype(str)) <= choices, (key,col)
    assert d.note.str.startswith("TS ").all()
    d["check"] = d.note.str.contains("Check event.",regex=False)
    d["actor"] = d[{"A":"passer_no","B":"fouler_no","C":"thrower_no"}[key]]
    assert d.loc[d.actor.eq("unknown"),"note"].str.contains("unclear").all()
    for r in d.itertuples():
        at_split = any(abs(clock_seconds(r.match_time)-b)<=10 for b in (1200,2400,3600,4800))
        assert (r.boundary=="yes")==at_split
assert C.zone.mod(5).isin([0,1]).all()
keys = ["team","half","match_time","zone","actor"]
delivery = A[A.pass_type=="throw-in"]
paired = delivery[keys].merge(C[keys+["length"]],on=keys,how="left",validate="one_to_one")
assert paired.length.eq("long").all()
print(len(P),"players and",len(paired),"throws also counted in A")
display(paired)
display(pd.concat({k:d.groupby(["tagger_id","team"]).size() for k,d in tasks.items()},axis=1).fillna(0).astype(int))
# %% md
## 2. Box entries and fouls (Q1–Q3)
An attempt starts outside the attacking box. Success requires the first touch in the area by a teammate. A blank outcome stays in the attempt count and drops out of the observed success rate. The same approach applies to retention after five seconds. The two extreme rates set all missing outcomes to failure or success.

Foul locations describe the infringement. Entry locations describe the delivery. Overlap is the fraction of Nepal attempts starting in a zone with at least one Bangladesh foul. It cannot establish whether a particular foul led to that entry.
# %%
def rates(df,by,col,hit):
    grouped = df.groupby(by,dropna=False)[col]
    out = grouped.agg(total="size",known="count",positive=lambda x:int(x.eq(hit).sum()))
    out["unresolved"] = out.total-out.known
    out["observed %"] = (100*out.positive/out.known.replace(0,np.nan)).round(1)
    out["min %"] = (100*out.positive/out.total).round(1)
    out["max %"] = (100*(out.positive+out.unresolved)/out.total).round(1)
    return out

def zones(d):
    return d.groupby("zone").size().reindex(range(1,26),fill_value=0)
def pick(d,t):
    return d.loc[d.team.eq(t)]
bd,nep = [pick(A,t) for t in teams]
against,won = [pick(B,t) for t in teams]
display(rates(A,"team","outcome","success"))
display(rates(A,["team","pass_type"],"outcome","success"))
display(rates(bd,"zone","outcome","success"))
display(pd.crosstab(bd.zone,bd.pass_type,margins=True))
display(pd.crosstab(B.team,B.foul_type,margins=True))
display(against.fouled_name.fillna("Unidentified").value_counts().to_frame("Fouls drawn"))
comparison = pd.DataFrame({"Nepal entries":zones(nep),"BD conceded":zones(against),"BD won":zones(won)})
display(comparison.loc[comparison.sum(axis=1)>0])
overlap = nep.zone.isin(against.zone)
print("Shared zones", sorted(set(nep.zone)&set(against.zone)), "cover", int(overlap.sum()),"of",len(nep),f"({overlap.mean():.1%})")
# B6 and A9 are close to the extension of the penalty-area line.
# Vary this pair alone so the effect of the zone choice is visible.
for zone in (1, 6):
    starts = nep.zone.mask(nep.event_id.eq(9), zone)
    fouls = against.zone.mask(against.event_id.eq(6), zone)
    print(f"B6 and A9 in zone {zone}: {starts.isin(fouls).sum()} of {len(nep)} Nepal entries overlap")
display(A[A.outcome.eq("success")][["event_id","team","match_time","zone","pass_type","passer_name","receiver_name"]])
# %% md
## 3. Throw-ins (Q4)
A throw beyond approximately 15 m or into the box is long. Retention includes a foul won or the ball leaving play off a defender. A throw into a crowd may win a corner despite an uncertain first touch. For C33 (65:33) the five-second check falls during the header after A40. We left retention blank. The first touch on the cross still counts in A.
# %%
display(rates(C,"team","retained_5s","yes"))
display(rates(C,["team","length"],"retained_5s","yes"))
display(rates(C,["team","zone"],"retained_5s","yes"))
display(pd.crosstab([C.team,C.zone],C.length.fillna("unknown")))
box_keys = set(map(tuple,delivery[keys].to_numpy()))
C["into_box"] = [tuple(row) in box_keys for row in C[keys].to_numpy()]
display(rates(C,["team","into_box"],"retained_5s","yes"))
display(rates(C,["team","into_box","length"],"retained_5s","yes"))
display(rates(C,["team","thrower_name"],"retained_5s","yes"))
print("Share of classified throws by length")
display((pd.crosstab(C.team,C.length,normalize="index")*100).round(1))
# %% md
## 4. Six zone maps
Bangladesh attacks upwards in both panels. The small number in each corner is the zone ID. The central number is the event count. Both teams share the same scale within each figure.
# %%
def maps(left, right, titles, stem):
    # Zone 1 is at the bottom left in the course diagram.
    grids = [zones(team).to_numpy().reshape(5, 5)[::-1] for team in (left, right)]
    maximum = max(grid.max() for grid in grids)
    fig, axes = plt.subplots(1, 2, figsize=(8, 4.25))
    fig.subplots_adjust(left=.02, right=.91, top=.875, bottom=.09, wspace=.09)

    for ax, grid, title, team in zip(axes, grids, titles, (left, right)):
        assert grid.sum() == len(team)
        im = ax.imshow(grid, cmap="PuBuGn", vmin=0, vmax=maximum, interpolation="none")
        ax.set_title(f"{title} ($n={len(team)}$)", fontsize=13, pad=8)
        ax.set_xticks(np.arange(.5, 4.5))
        ax.set_yticks(np.arange(.5, 4.5))
        ax.tick_params(length=0, labelbottom=False, labelleft=False)
        ax.grid(color="0.65", linewidth=.45)

        for i, j in np.ndindex(grid.shape):
            n = grid[i, j]
            dark = n / maximum >= .58
            ax.text(j-.43, i-.41, str(21 - 5*i + j), va="top", fontsize=9,
                    color="white" if dark else "0.28")
            ax.text(j, i+.04, str(n), ha="center", va="center", fontsize=16,
                    color="white" if dark else ("black" if n else "0.48"))

    scale = fig.add_axes([.932, .09, .019, .785])
    fig.colorbar(im, cax=scale, ticks=range(maximum+1))
    fig.text(.465, .015, r"Bangladesh attacks $\uparrow$", ha="center", fontsize=11)
    path = figures / (stem + ".png")
    fig.savefig(path, dpi=300, facecolor="white")
    plt.close(fig)
    display(Image(filename=str(path), width=770))

with plt.rc_context({"font.family": "STIXGeneral", "mathtext.fontset": "stix", "axes.linewidth": .6}):
    maps(bd, nep, ["(a) Bangladesh entries", "(b) Nepal entries"], "entries")
    maps(against, won, ["(a) Bangladesh fouls", "(b) Nepal fouls"], "fouls")
    maps(pick(C, "BD"), pick(C, "OPP"), ["(a) Bangladesh throw-ins", "(b) Nepal throw-ins"], "throws")
# %% md
## 5. Involvement per 90 minutes (Q5)
A and C include the person delivering and any identified target. B includes fouler and player fouled. A player counts at most once per task event. The two teams can use the same shirt number. Unresolved shirts get no credit. Zero means no identified involvement.

The [11v11 match sheet](https://www.11v11.com/matches/nepal-v-bangladesh-27-september-2022-376884/) supplies substitution minutes. A change at the interval gives both players 45 minutes. The rate is count × 90 / minutes. The only recorded entry for Chaudhary and Dangi is provisional. We also show the players whose results change if the flagged rows are left out.
# %%
roster = P.set_index(["team","shirt_no"])
roles = {"A":["passer","receiver"],"B":["fouler","fouled"],"C":["thrower","receiver"]}
credits = []
for k,d in tasks.items():
    for _,r in d.iterrows():
        for role in roles[k]:
            number = r[role+"_no"]
            if pd.isna(number) or number=="unknown":
                continue
            team = ({"BD":"OPP","OPP":"BD"}[r.team] if role=="fouled" else r.team)
            ident = (team,int(number))
            assert ident in roster.index
            assert roster.at[ident,"name"]==r[role+"_name"]
            if role=="fouled":
                assert roster.at[ident,"position"]==r.fouled_position
            credits.append([k,r.event_id,*ident,role])
credit = pd.DataFrame(credits,columns=["task","id","team","shirt_no","role"])
by_player = ["team","shirt_no"]
counts = credit.drop_duplicates(["task","id"]+by_player).groupby(by_player+["task"]).size().unstack(fill_value=0)
players = roster[["name","position","minutes_played"]].join(counts).fillna(0)
for k in tasks:
    players[k] = players[k].astype(int)
    players[k+"/90"] = (90*players[k]/players.minutes_played).round(2)
players = players[["name","position","minutes_played","A","A/90","B","B/90","C","C/90"]]
display(players)
open_rows = {(k, int(i)) for k,d in tasks.items() for i in d.loc[d.check,"event_id"]}
affected = credit[credit.apply(lambda r:(r.task,r.id) in open_rows,axis=1)]
for (team,no,k),group in affected.groupby(["team","shirt_no","task"]):
    p = players.loc[(team,no)]
    clear = int(p[k]) - group.id.nunique()
    print(f"{p['name']} ({k}) without provisional rows: {clear} in {p.minutes_played} min, {90*clear/p.minutes_played:.2f} per 90")
display(credit.groupby(by_player+["role"]).size().unstack(fill_value=0).join(roster.name))
display(pd.DataFrame({k:d.groupby("team").actor.apply(lambda x:f"{sum(x!='unknown')}/{len(x)}") for k,d in tasks.items()}).rename_axis("Identified actors"))
# %% md
## 6. Differences by half (Q6) and sensitivity
Counts include added time. The clock in the T Sports feed appears late after half-time. Early estimates can overlap with subsequent displayed times. Use the half and source video timestamp for ordering. The last three tables exclude provisional entries and throws. A missing shirt number or an unclear first touch alone does not exclude a play.
# %%
half = pd.concat({"entries":A.groupby(["team","half"]).size(),
                  "success":A.outcome.eq("success").groupby([A.team,A.half]).sum(),
                  "known A":A.groupby(["team","half"]).outcome.count(),
                  "fouls committed":B.groupby(["team","half"]).size(),
                  "throws":C.groupby(["team","half"]).size(),
                  "long":C.length.eq("long").groupby([C.team,C.half]).sum(),
                  "kept":C.retained_5s.eq("yes").groupby([C.team,C.half]).sum(),
                  "known C":C.groupby(["team","half"]).retained_5s.count()},axis=1).fillna(0).astype(int)
display(half)
display(pd.crosstab([A.team,A.half],A.pass_type))
sensitive = pd.concat({k:pd.concat({"all":d.groupby("team").size(),
                         "without flagged":d[~d.check].groupby("team").size()},axis=1) for k,d in tasks.items()})
display(sensitive)
display(rates(A[~A.check],"team","outcome","success"))
display(rates(C[~C.check],"team","retained_5s","yes"))
# %% md
## 7. Evidence and review links
[Faculty video](https://www.youtube.com/watch?v=y6rqQDua9Oo) is the sole source of footage. First-half play ends around [43:05](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=2581s). Play resumes around [58:57](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=3533s). The last playing sequence ends around [1:48:13](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=6488s). Added-time boards show +2 and +4. The first-half clock freezes at 45:00. The returning second-half clock lags elapsed time by roughly 105 seconds. Use video timestamps to find incidents. The table links start four seconds early. The picture jumps at 59:19, freezes before signal loss around 1:15:39–1:16:08 and 1:19:11–1:19:23, and resets the clock after 89:59. No extra events are inferred from these gaps. The roster and nominal minutes come from the original preparation. All revised event decisions use the assigned recording, including its commentary.

The five review slots split at match minutes 20, 40, 60 and 80. Review the marked boundary with both adjacent members. Also check the throw at video 93:52 near elapsed minute 80. The display reads 78:10. Filter on **check** for uncertain inclusions. Student sign-off remains pending.

The long throw at [08:09](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=227s) counts in A4 and C1. The screen goes black during the first challenge, so A4 has no recorded result. We removed the supposed [Bangladesh cross](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=1766s) stopped by a tackle and the [scramble at 50:57](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=3994s) inside the box. Event numbers follow the revised workbook.

For A27, A38 and A49 the delivery falls short and its target is uncertain. A45 could be a shot. A57 could be a tackle that sent the ball to the keeper. A substitution hides C35. The table below flags all six and the shared C7 handover. C27 and C40 have identifiable first contacts in A29 and A53. The throwers’ intended targets in the crowd remain unclear.
# %%
feeds = {"TS":"y6rqQDua9Oo"}
def clip(note):
    src,ts = note.split()[:2]
    m,s = map(int,ts.split(":"))
    return f'<a href="https://www.youtube.com/watch?v={feeds[src]}&amp;t={max(0,m*60+s-4)}s">{src} {ts}</a>'
review = pd.concat([d.assign(task=k) for k,d in tasks.items()],ignore_index=True)
review["video"] = review.note.map(clip)
review["observation"] = review.note.map(lambda s:html.escape(s.split("|")[-1].strip()))
cols = ["task","event_id","half","match_time","team","zone","boundary","check","video","observation"]
priority = review.check | review.boundary.eq("yes")
display(HTML(review.loc[priority,cols].to_html(index=False,escape=False)))
display(HTML("<details><summary>All tagged rows with video links</summary>"+review[cols].to_html(index=False,escape=False)+"</details>"))
