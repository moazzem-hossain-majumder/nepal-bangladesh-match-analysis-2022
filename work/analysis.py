# %% md
# Group 8 | Bangladesh at Nepal
**CSE490D · International friendly · Kathmandu · 27 September 2022**

Keep `Group8.xlsx` beside this notebook. Run all cells in Python 3.10+ with pandas, numpy, matplotlib and IPython. The reader uses Python's standard library for XLSX data. The figures display here and save into `figures/` at print resolution. The report is a fixed snapshot. Repeat the analysis after any edits.

The four AI tags refer to review intervals. They do not identify students. Coverage uses sampled video frames with closer checks of selected sequences. Quick restarts, overlapping players and cuts can lead to missed or disputed events. Use the final review table to inspect the source footage.
# %% md
## Second video review

The second pass sampled both halves at 1.5-second intervals, starting with the missing opening on Action Sports HD and switching to T Sports. Selected sequences received denser checks, including HD crops, the restart after a stoppage and comparisons across feeds. The two broadcasts often use the same pictures. A replay on both feeds cannot verify the live action. The sampling may still miss quick events.

### Eight original flags

The first column preserves the IDs before additions and removals. Current IDs match the workbook. **Open** means the event remains in the primary counts under the brief’s uncertainty rule. The sensitivity table in §6 excludes those three rows. Unreadable shirts or first touches are separate from uncertain inclusion.

| Original | Current | Match clock | Decision and video evidence |
|:---|:---|:---|:---|
| A5, linked C4 | A5, C4 | 08:09 | **Corrected.** [Ghosh, No. 12](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=225s) throws directly into the area. The [other feed](https://www.youtube.com/watch?v=GT9g-MiCGfg&t=954s) covers the blackout. First contact remains unclear, but the keeper has the ball within five seconds. Count one long throw in both tasks. |
| A11 | A12 | ~24:09 | **Retained.** [T Sports](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=1183s) and [Action Sports](https://www.youtube.com/watch?v=GT9g-MiCGfg&t=1907s) show the wall, then replay earlier contact. At TS 19:52 the camera picks up the ball in flight. It drops among the waiting players inside the area and comes back out. This supports a delivery. Release time is estimated and first contact unclear. |
| A22 | A23 | 42:04 | **Open.** The [near-post ball](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=2263s) reaches the side netting untouched. Moved from 42:01 to the release. If a cross, it failed. It could have been a shot. |
| A40 | A41 | 62:31 | **Open.** [Tamang’s free kick](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=4690s) is headed away outside the area. The intended depth is unclear. It failed if aimed into the box. |
| A61 | A62 | 90+2:19 | **Confirmed.** [Nepal No. 32](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=6479s) heads clear inside the area before the striker. Classified as a failed cross from the flank. |
| B14 | Removed | 49:30 | **Excluded.** Play continues after the [collision](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=3909s). After treatment the [referee drops the ball](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=3976s) and a Nepal player takes consecutive touches. No clear foul award or advantage. |
| C19 | C20 | 33:29 | **Corrected.** The [red thrower](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=1748s) sends the ball back past halfway. Nepal retain possession. Reassigned from Bangladesh to Nepal. Distance estimated as long. |
| C36 | C37 | ~69:46 | **Open.** [Bangladesh play the ball out](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=5103s). Both feeds show [substitutions](https://www.youtube.com/watch?v=GT9g-MiCGfg&t=5832s) over the likely Nepal throw. Release, length and five-second possession cannot be established. |

### Five additional plays

| Current | Match clock | Why the event counts |
|:---|:---|:---|
| A6 | 08:28 | [Magar crosses](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=247s) from zone 1. Bangladesh clear at the box line. |
| B7 | 19:00 | [Far-side challenge](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=880s) on Rakib. The referee points in Bangladesh’s direction and Bangladesh take the free kick. |
| B8 | 19:18 | [Aerial contest](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=897s) with arm contact. The assistant signals the direction of the restart and Nepal’s goalkeeper takes it. Exact infringement unclear. |
| C12 | 22:05 | [Nepal throw](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=1063s) towards Magar on the far side. Bangladesh recover within five seconds. |
| B12 | 41:57 | [Holding from behind](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=2257s) by Nepal No. 12. The referee signals advantage as Biplu advances. |

The original 124 rows plus five additions minus one removal give **128 task rows**. The newly linked A5/C4 brings the overlap to 12, giving **116 distinct plays**. No replay is counted as a separate event.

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
from matplotlib.colors import LinearSegmentedColormap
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
for key,d in tasks.items():
    assert d.event_id.is_unique and d.event_id.notna().all()
    assert d[["tagger_id","half","match_time","zone","team","boundary","note"]].notna().all().all()
    assert not d.duplicated(["half","team","match_time","zone"]).any()
    for col,ix in {**common,**extra}.items():
        if col in d:
            choices = set(L.iloc[:,ix].dropna().astype(str))
            assert set(d[col].dropna().astype(str)) <= choices, (key,col)
    d["check"] = d.note.str.contains("Check event.",regex=False)
    d["actor"] = d[{"A":"passer_no","B":"fouler_no","C":"thrower_no"}[key]]
    assert d.loc[d.actor.eq("unknown"),"note"].str.contains("unclear").all()
    for r in d.itertuples():
        m,s = map(int,r.match_time.replace("+",":").split(":")[:2])
        at_split = abs(m*60+s-(1410 if r.half==1 else 4200))<=10
        assert (r.boundary=="yes")==at_split
assert C.zone.mod(5).isin([0,1]).all()
keys = ["team","half","match_time","zone","actor"]
delivery = A[A.pass_type=="throw-in"]
paired = delivery[keys].merge(C[keys+["length"]],on=keys,how="left",validate="one_to_one")
assert paired.length.eq("long").all()
print(len(P),"players and",len(paired),"throws also counted in A")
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
display(A[A.outcome.eq("success")][["event_id","team","match_time","zone","pass_type","passer_name","receiver_name"]])
# %% md
## 3. Throw-ins (Q4)
A throw beyond approximately 15 m or into the box is long. Retention includes a foul won or the ball leaving play off a defender. A throw into a crowd may win a corner despite an uncertain first touch. Such cases can have a known answer in C and an unknown outcome in A.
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
Bangladesh attacks upward in both halves. The top row starts at 21, the bottom at 1. The small number labels the zone and the large number counts events. The two panels in each pair share a colour scale. Equal cell widths are schematic.
# %%
def maps(left,right,titles,stem):
    data = [zones(s).to_numpy().reshape(5,5)[::-1] for s in (left,right)]
    peak = max(1,np.max(data))
    cmap = LinearSegmentedColormap.from_list("field",["#f4f7f8","#a1d9d4","#268780","#093f50"])
    fig, axes = plt.subplots(1,2,figsize=(8,4.25))
    fig.subplots_adjust(left=.01,right=.99,bottom=.075,top=.87,wspace=.08)
    for ax,values,title,df in zip(axes,data,titles,(left,right)):
        assert values.sum()==len(df)
        ax.imshow(values,cmap=cmap,vmin=0,vmax=peak,aspect="auto")
        ax.set_title(f"{title}  (n = {len(df)})",fontsize=13,weight="bold",color="#17384b",pad=10)
        for y,x in np.ndindex(5,5):
            count = values[y,x]
            ink = "white" if count/peak>=.58 else "#133346"
            ax.text(x-.41,y-.19,str(21-5*y+x),ha="left",va="center",color=ink,fontsize=9)
            ax.text(x+.04,y+.092,str(count),ha="center",va="center",color=ink if count else "#83949e",
                    fontsize=16,fontweight="bold" if count else "normal")
        for j in np.arange(-.5,5,.999999):
            ax.axhline(j,c="white",lw=1.7)
            ax.axvline(j,c="white",lw=1.7)
        ax.axis("off")
    fig.text(.5,.019,"Bangladesh attacks ↑      •      Left and right follow Bangladesh",ha="center",fontsize=10,color="#17384b")
    file=figures/(stem+".png")
    fig.savefig(file,dpi=240,facecolor="white")
    plt.close(fig)
    display(Image(filename=str(file),width=770))
maps(bd,nep,["Bangladesh entries","Nepal entries"],"entries")
maps(against,won,["Bangladesh fouls conceded","Bangladesh fouls won"],"fouls")
maps(pick(C,"BD"),pick(C,"OPP"),["Bangladesh throws","Nepal throws"],"throws")
# %% md
## 5. Involvement per 90 minutes (Q5)
A and C include the person delivering and any identified target. B includes fouler and player fouled. A player counts at most once per task event. The two teams can use the same shirt number. Unresolved shirts get no credit. Zero means no identified involvement.

The [11v11 match sheet](https://www.11v11.com/matches/nepal-v-bangladesh-27-september-2022-376884/) supplies substitution minutes. A change at the interval gives both players 45 minutes. The rate is count × 90 / minutes. Compare short appearances with caution.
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
display(credit.groupby(by_player+["role"]).size().unstack(fill_value=0).join(roster.name))
display(pd.DataFrame({k:d.groupby("team").actor.apply(lambda x:f"{sum(x!='unknown')}/{len(x)}") for k,d in tasks.items()}).rename_axis("Identified actors"))
# %% md
## 6. Differences by half (Q6) and sensitivity
Counts include added time. The clock in the T Sports feed appears late after half-time. Early estimates can overlap with subsequent displayed times. Use the half and source video timestamp for ordering. The last table removes all events flagged for uncertain inclusion, leaving unresolved identities and outcomes separate.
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
[Assigned T Sports feed](https://www.youtube.com/watch?v=y6rqQDua9Oo) starts around match time 04:17. [Action Sports HD](https://www.youtube.com/watch?v=GT9g-MiCGfg) supplies the opening and starting line-ups. The clock freezes at 45:00 and the reappearing second-half graphic trails elapsed time by approximately 105 seconds. Video links start four seconds before the tag.

The [Dhaka Tribune](https://www.dhakatribune.com/sport/football/294861/booters-lose-3-1-to-nepal-in-fifa-friendly) describes the two headed goals. The [Kathmandu Post](https://kathmandupost.com/football/2022/09/27/bista-hat-trick-gives-nepal-3-1-win) credits Bishal Rai on the third. [The Himalayan Times](https://thehimalayantimes.com/sports/bista-nets-hat-trick-as-nepal-beat-bangladesh) credits Suman Aryal, but No. 8 stands by the ball while No. 6 is away from it at TS 33:04. Shirt numbers on screen take priority over the [secondary roster](https://terracewars.com/en/match/espn_654300--nepal-vs-bangladesh). The Ghosh booking is visible on TS at 19:51 despite its absence from 11v11. The Thakuri and Fahim cards are linked by match record and incident sequence, with uncertain timing. Roles use the nearest codebook category.

The assigned intervals are provisional. M1 covers kick-off to 23:30, M2 continues until half-time, M3 covers restart to 70:00 and M4 continues until full-time. Both reviewers should check any boundary row. Filter on **check** for possible inclusion errors. The full register provides a link for every row.
# %%
feeds = {"AS":"GT9g-MiCGfg","TS":"y6rqQDua9Oo"}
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
