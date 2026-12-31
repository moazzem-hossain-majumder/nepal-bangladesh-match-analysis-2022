page(4,'Players, limitations and sources')
y=section(m,45,'V.  PLAYER INVOLVEMENT PER 90 MINUTES  (Q5)',full)
y=par(m,y+2,'Each cell gives the count followed by the rate per 90 minutes. A includes the passer and identified target, B the fouler and player fouled, and C the thrower and identified target. Each player counts once per event within a task. Zero means no identified involvement. Minutes follow the reported changes [3], with 45 minutes for each half-time replacement and no added time.',full,9.7,11.6,TA_JUSTIFY)
def playerTable(x,team,title):
 rows=[['Player','Min','A  /  90','B  /  90','C  /  90']]
 for r in data['players']:
  if r['team']!=team:continue
  def cell(k):return f"{r[k]} / {r[k+'/90']:.2f}" if r[k] else "0 / 0.00"
  rows.append([r['name'],r['minutes_played'],cell('A'),cell('B'),cell('C')])
 return table(x,y,title,rows,[91,22,44,44,44],14.8,8.85)
a=playerTable(x1,'BD','TABLE VII.  BANGLADESH')
b=playerTable(x2,'OPP','TABLE VIII.  NEPAL')
b=par(x2,b,'Rate = identified count × 90 ÷ minutes played. Each team totals 990 player-minutes across all participants.',size=9.1,ld=10.8,align=TA_LEFT,colour=slate)
a=sub(x1,a+3,'A. Who stood out?')
a=par(x1,a,'Rahmat Mia recorded 10.00 throw-ins per 90 against Dinesh Rajbanshi’s 7.00 and Rimon Hossain’s 6.00. Bangladesh kept five of Mia’s eight throws with known outcomes. Three of his five entries came from throws into the box.')
a=par(x1,a,'Rakib recorded 5.00 entry involvements per 90, including three Bangladesh successes. Bista had 4.00, including two goals. Magar drew 3.21 fouls per 90 against Bista’s 3.00. For Bangladesh, Badsha committed 3.00 per 90 compared with Ghosh’s 2.00. Fahim’s 10.00 comes from one foul in nine minutes.')
a=sub(x1,a,'B. How much can the tags establish?')
a=par(x1,a,'We identified 22 of 60 passers, 10 of 21 foulers and 28 of 42 throwers. This favours conspicuous restarts. Unidentified actions earn no individual credit. The existing roster supplies names, estimated roles and nominal minutes [3].')
a=par(x1,a,'Bangladesh succeeded on 4/25 known entries (16.0%) and Nepal on 6/29 (20.7%). Assigning every unknown to failure or success gives ranges of 13.8–27.6% and 19.4–25.8%. The ranges overlap.')
b=sub(x2,b+3,'C. Audit notes')
b=par(x2,b,'T Sports is the only video [1]. Play stops around 43:05, restarts at 58:57 and ends around 1:48:13 in the recording. The graphics show +2 and +4 minutes. The returning clock lags play by about 105 seconds. Full-match minutes can understate rates for starters because the first 4:17 is missing.')
b=par(x2,b,'A cut at 59:19 and signal losses around 1:15:39–1:16:08 and 1:19:11–1:19:23 obscure play. The clock resets after 89:59. Check C38 near elapsed minute 80 too.')
b=par(x2,b,'A4 may include an unseen intermediate touch. A28 and A40 have uncertain depth. A32 may be a deflection. A substitution hides C35. Removing these five leaves 56 entries, 21 fouls and 41 throws. The notebook links each row to footage.')
b=section(x2,b,'REFERENCES')
b=ref(x2,b,1,'T Sports, Nepal v Bangladesh, assigned match broadcast, 27 Sept. 2022.','https://www.youtube.com/watch?v=y6rqQDua9Oo')
b=par(x2,b,'[2] CSE490D, Mini Case Study Brief and tagging workbook, Group 8 match assignment.',cw,9,10.7,TA_LEFT,slate,4)
b=ref(x2,b,3,'11v11, Nepal v Bangladesh, 27 September 2022. Roster and minutes carried forward from the original workbook.','https://www.11v11.com/matches/nepal-v-bangladesh-27-september-2022-376884/')
finish(a,b)
c.save()
