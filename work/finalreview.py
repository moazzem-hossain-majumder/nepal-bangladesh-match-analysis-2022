from pathlib import Path
def change(path,replacements):
 p=Path(path)
 s=p.read_text(encoding='utf-8-sig')
 for before,after in replacements:
  assert before in s,before
  s=s.replace(before,after)
 p.write_text(s,encoding='utf8')
change('revise.py',[("1189 NA 8 - - f ? Time estimated. Both feeds replay fouls over restart. Delivery versus shot and result unclear.","1192 NA 8 - - f ? Release time estimated. After replay, ball drops into box and is cleared. First contact unclear."),('"\'1189\',\'2267\',\'5128\',\'4693\'"','"\'2267\',\'5128\',\'4693\'"')])
change('build.mjs',[('A12, A23, A41 and C37','A23, A41 and C37')])
change('snapshot.py',[('review.check.sum()==4','review.check.sum()==3')])
change('updatepaper.py',[("('to Nepal’s 28'", "('Both goals came from the six Nepal free-kick deliveries with readable outcomes. One further possible free kick is obscured.', 'Two of Nepal’s seven free-kick deliveries produced goals. The ball at 24:09 drops into the box as the replay ends, but the first touch is unclear.'),\n('to Nepal’s 28'"),('Replays or cuts hide two restarts (A12, C37). A23 may be a shot and A41 may target a player outside the box. Excluding these four leaves 59 entries','The camera cuts away for a likely Nepal throw (C37). A23 may be a shot and A41 may target a player outside the box. Excluding these three leaves 60 entries')])
for f in ['analysis.py','reviewlog.md']:
 change(f,[('excludes those four rows','excludes those three rows'),('~24:06 | **Open.** A wall forms. Both [T Sports](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=1183s) and [Action Sports](https://www.youtube.com/watch?v=GT9g-MiCGfg&t=1907s) replay earlier tackles during the restart. The precise time, pass versus shot and outcome are unclear.', '~24:09 | **Retained.** [T Sports](https://www.youtube.com/watch?v=y6rqQDua9Oo&t=1183s) and [Action Sports](https://www.youtube.com/watch?v=GT9g-MiCGfg&t=1907s) show the wall, then replay earlier contact. At TS 19:52 the camera picks up the ball in flight. It drops among the waiting players inside the area and comes back out. This supports a delivery. Release time is estimated and first contact unclear.')])

