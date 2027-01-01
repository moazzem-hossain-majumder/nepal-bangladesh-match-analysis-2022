page(4,'Players, limitations and sources')
y=section(m,45,'V.  PLAYER INVOLVEMENT PER 90 MINUTES',full)
y=par(m,y+2,'Each cell gives a player’s count followed by the rate per 90 minutes. We counted the passer and intended receiver for box entries (A), both players in a foul (B), and the thrower and intended receiver for throws (C). A player gets one count per event in each task. We used the roster minutes [3], excluding added time. A zero means we could not credit the player with an event in that task.',full,9.8,11.8,TA_JUSTIFY)
def playerTable(x,team,title):
 rows=[['Player','Min','A  /  90','B  /  90','C  /  90']]
 for r in data['players']:
  if r['team']!=team:continue
  def cell(k):return f"{r[k]} / {r[k+'/90']:.2f}" if r[k] else "0 / 0.00"
  rows.append([r['name'],r['minutes_played'],cell('A'),cell('B'),cell('C')])
 return table(x,y,title,rows,[91,22,44,44,44],14.8,8.85)
a=playerTable(x1,'BD','TABLE VI.  BANGLADESH')
b=playerTable(x2,'OPP','TABLE VII.  NEPAL')
b=par(x2,b,'Rate = identified count × 90 ÷ minutes played. Each team totals 990 player-minutes across all participants.',size=9.1,ld=10.8,align=TA_LEFT,colour=slate)
a=sub(x1,a+3,'A. How Mia and Rakib supplied the box')
a=par(x1,a,'Three of Rahmat Mia’s five entries were throws. Rakib Hossain had six involvements, five as the crosser and one as the receiver. He headed Ghosh’s throw wide at 48:57. At 68:45 he found Sazzad with a cross. Sazzad also received the square pass at 25:33.')
a=par(x1,a,'Mia took ten throws and received one from Ghosh. That gives him 11 involvements in column C. He took ten throws per 90, compared with seven for Dinesh Rajbanshi and six for Rimon Hossain. Bangladesh kept five of Mia’s eight throws with a clear outcome.')
a=sub(x1,a,'B. What nine minutes can do to a rate')
a=par(x1,a,'Foysal Fahim committed one foul in nine minutes. That works out to ten per 90, the highest figure in the Bangladesh table. Tutul Badsha committed two in 60 minutes (3.00 per 90). One more minute on the pitch would change Fahim’s rate from ten to nine without changing anything about the foul.')
a=par(x1,a,'Magar drew four fouls in 84 minutes (4.29 per 90). Bista and Tej Tamang each drew three in 90 minutes. Tej also committed one, so his total in column B is four.')
b=sub(x2,b+3,'C. What the recording leaves out')
b=par(x2,b,'The first 4 min 17 s are missing. A starter who played the full match still has 90 minutes in the denominator. We could identify 29 of 59 passers, 13 of 21 players who committed fouls and 29 of 42 throwers. We used the commentary where a shirt was hard to read. A quick restart could fall between sampled frames.')
b=par(x2,b,'The first half ends around 43:05 in the video and the second starts at 58:57. There is a cut at 59:19. The picture freezes around 1:15:39–1:16:08 and 1:19:11–1:19:23. The second-half clock runs about 105 seconds behind elapsed play and resets after 89:59. The last play ends near 1:48:13. The broadcast showed two and four minutes of added time.')
b=par(x2,b,'A27, A38 and A49 fell short of the box. The target is unclear. Bista may have shot at 69:54 (A45). At 90+0:37 a tackle may have sent the ball forward (A57). A substitution hides C35. Leaving these six out gives 54 entries, 21 fouls and 41 throws. Chaudhary and Dangi would each lose their only entry credit.')
b=section(x2,b,'REFERENCES')
b=ref(x2,b,1,'T Sports, Nepal v Bangladesh, assigned match broadcast, 27 Sept. 2022.','https://www.youtube.com/watch?v=y6rqQDua9Oo')
b=par(x2,b,'[2] CSE490D, Mini Case Study Brief, pp. 1–2, and tagging workbook, Codebook and Zones sheets.',cw,9,10.7,TA_LEFT,slate,4)
b=par(x2,b,'[3] Group 8, Group8.xlsx, Players sheet, Nepal v Bangladesh, 27 Sept. 2022. Nominal minutes and shirt numbers.',cw,9,10.7,TA_LEFT,slate,4)
finish(a,b)
c.save()
