from pathlib import Path
def update(name,replacements):
 s=Path('v1',name).read_text(encoding='utf8')
 for a,b in replacements:
  assert a in s,a
  s=s.replace(a,b)
 Path(name).write_text(s,encoding='utf8')
update('paper.py',[
('Both goals came from the six Nepal free-kick deliveries with readable outcomes. One further possible free kick is obscured.', 'Two of Nepal’s seven free-kick deliveries produced goals. The ball at 24:09 drops into the box as the replay ends, but the first touch is unclear.'),
('to Nepal’s 28','to Nepal’s 29'),
('one of eight throws','one of nine throws'),('18 first touches','17 first touches'),
('124 rows. Eleven','128 rows. Twelve'),('113 distinct','116 distinct'),
('Zone 20 supplied four further crosses and a free kick.','Zone 20 supplied three crosses, a throw and a free kick.'),
("16,5,'1 / 11   (9.1%)'","16,3,'1 / 13   (7.7%)'"),("8,6,'0 / 2","9,7,'0 / 2"),
("pass',2,0,'0 / 2","pass',1,0,'0 / 1"),("33,12,'2 / 21   (9.5%)'","33,11,'2 / 22   (9.1%)'"),
('(A13)','(A14)'),('(A47)','(A48)'),('of A48','of A49'),
('The review used frames sampled about every 2–2.5 seconds and closer inspection of selected plays. Fast exchanges and camera cuts can hide events. The notebook links every row to video. The tags are provisional AI annotations awaiting group review.', 'A second pass sampled frames every 1.5 seconds, with closer checks of disputed plays. Rapid exchanges and camera cuts can hide events. The notebook links each row to video and records revisions. These AI annotations await group review.'),
('10,7,11','11,9,12'),('15,5,14','15,6,14'),('23,6,11','23,5,11'),
('The maps include one uncertain stoppage in zone 13.','The counts include the advantage at 41:57.'),
('four around halfway (11–15) and five in the attacking half beyond the central band (16–25). No single zone accounted for more than two.', 'three around halfway (11–15) and six beyond that band (16–25). Zone 20, high on Bangladesh’s right, had the most with three (21.4%).'),
('One delayed stoppage at 49:30 may have been for treatment alone. Removing it leaves 13 fouls.', 'At 49:30, the referee stopped play for treatment after a collision. A dropped ball followed, so the log excludes that stoppage.'),
('12, 13, 20 (2), 24','12, 20 (3), 24'),
('Bangladesh won seven, one each in zones 4, 11, 13, 15, 17, 18 and 20. Three came in the advanced band (3/7, 42.9%). The zone 18 trip led to Bhuyan’s shot off the bar. Biplu Ahmed drew a shirt pull in zone 15. Mohammad Ibrahim drew the foul in zone 11.', 'Bangladesh won nine, two each in zones 15 and 18 and one each in 4, 11, 13, 17 and 20. Four came in zones 16–20 (44.4%). In zone 18, a trip led to Bhuyan’s shot off the bar. Later, the referee played advantage when Sesehang Angdembe held a runner and Biplu Ahmed broke forward.'),
('5 (six attempts) and 1 (five). Together they supplied 39.3% of its 28 attempts','1 and 5, with six attempts each. Together they supplied 41.4% of its 29 attempts'),
('Exactly 14 of Nepal’s 28 attempts','In all, 14 of Nepal’s 29 attempts (48.3%)'),
('Magar  (A9)','Magar  (A10)'),('Rai  (A21)','Rai  (A22)'),
('40.0% of 25','41.7% of 24'),
('Nepal’s leading zone was 15 (4/17, 23.5%), followed by zone 10 (3/17, 17.6%).','Nepal took four throws each from zones 10 and 15 (8/19 combined, 42.1%). All four in zone 15 were short.'),
('17 of 23 classified throws (73.9%) and short on six (26.1%). Nepal went long on seven of 16 (43.8%) and short on nine (56.3%). Three releases had no reliable length.', '18 of 23 classified throws (78.3%) and short on five (21.7%). Nepal split its 18 classified throws evenly, nine long and nine short. One throw per team had no reliable length.'),
("17,'8 / 17','47.1%'","18,'8 / 18','44.4%'"),("short',6,","short',5,"),("BD unclear',2","BD unclear',1"),
("25,'14 / 23','60.9%'","24,'14 / 24','58.3%'"),("7,'5 / 6','83.3%'","9,'6 / 8','75.0%'"),("17,'11 / 14','78.6%'","19,'12 / 16','75.0%'"),
('Five outcomes were unclear. Even if both missing Bangladesh outcomes were positive and all three missing Nepal outcomes negative, retention would be 16/25 (64.0%) and 11/17 (64.7%), respectively. The size of the difference is uncertain.', 'Three Nepal outcomes were unclear. Treating all three as losses gives 12/19 (63.2%). Treating them as retentions gives 15/19 (78.9%). Both exceed Bangladesh’s 58.3%, though the gap could be as small as 4.9 percentage points.'),
('one of eight</b> throws into the area (12.5%)','one of nine</b> throws into the area (11.1%)'),('(C15)','(C16)'),('(A16)','(A17)'),
('It committed seven fouls in each half and won fewer in the second (five to two). Throw retention was similar at 8/13 (61.5%)','Fouls committed fell from eight to six and fouls won from seven to two. Throw retention was similar at 8/14 (57.1%)'),
('from eight to 20','from nine to 20'),('first eight outcomes','first nine outcomes')
])
update('last.py',[
('19 of 61 passers, 10 of 21 foulers and 28 of 42','21 of 62 passers, 11 of 23 foulers and 28 of 43'),
('2/21 and Nepal’s 2/22 observed success rates are 9.5% and 9.1%','2/22 and Nepal’s 2/23 observed success rates are 9.1% and 8.7%'),
('6.1–42.4% and 7.1–28.6%','6.1–39.4% and 6.9–27.6%'),
('Removing eight uncertain events leaves 56 entries, 20 fouls and 40 throws. The two headed goals and all eight Bangladesh box throws remain. Ghosh’s booking appears on screen at 24:08 despite its omission from [3]. The timing of the Thakuri and Fahim cards relies on the match record and is approximate.', 'The camera cuts away for a likely Nepal throw (C37). A23 may be a shot and A41 may target a player outside the box. Excluding these three leaves 60 entries, 23 fouls and 42 throws. Both headed goals and all nine Bangladesh box throws remain. The notebook documents the eight original flags, five additions and card evidence.')
])
