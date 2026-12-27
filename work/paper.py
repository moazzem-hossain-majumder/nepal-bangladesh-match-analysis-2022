from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor,white
from reportlab.lib.pagesizes import A4
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY,TA_CENTER,TA_LEFT
import json
root=Path('../outputs/Group8-01a2b79f')
data=json.loads(Path('snapshot.json').read_text())
W,H=A4
m=42;full=W-2*m;gap=19;cw=(full-gap)/2;x1=m;x2=m+cw+gap
for f,v in [('T',''),('TB','bd'),('TI','i'),('TBI','bi')]:
 fm.registerFont(TTFont(f,'C:/Windows/Fonts/times'+v+'.ttf'))
fm.registerFontFamily('T',normal='T',bold='TB',italic='TI',boldItalic='TBI')
ink='#152633';teal='#095B60';slate='#425563';rule='#90A9AE'
c=canvas.Canvas(str(root/'Group8_report.pdf'),pagesize=A4)
c.setTitle('Bangladesh at Nepal | Box entries, fouls and throw-ins')
c.setAuthor('Group 8')
def line(x,y,w,col=rule,width=.5):
 c.setLineWidth(width);c.setStrokeColor(HexColor(col));c.line(x,H-y,x+w,H-y)
def label(x,y,s,size=10,f='T',col=ink,align=0):
 c.setFillColor(HexColor(col));c.setFont(f,size)
 [c.drawString,c.drawCentredString,c.drawRightString][align](x,H-y,s)
def par(x,y,s,w=cw,size=10,ld=12.1,align=TA_JUSTIFY,colour=ink,space=6):
 p=Paragraph(s,ParagraphStyle('base',fontName='T',fontSize=size,leading=ld,textColor=HexColor(colour),alignment=align,splitLongWords=False))
 _,h=p.wrap(w,850)
 p.drawOn(c,x,H-y-h)
 return y+h+space
def section(x,y,title,w=cw):
 label(x+w/2,y+11,title,11,'TB',teal,1)
 return y+19
def sub(x,y,title):
 label(x,y+10.5,title,10.6,'TI',teal)
 return y+16
def page(n,title):
 c.bookmarkPage('p'+str(n));c.addOutlineEntry(title,'p'+str(n))
 label(m,28,'CSE490D     /     GROUP 8',8.5,'TB',teal)
 label(W-m,28,'NEPAL  3–1  BANGLADESH      /      27 SEPTEMBER 2022',8.5,'T',slate,2)
 line(m,34,full,teal,.8)
 line(m,H-35,full)
 label(m,H-22,'International friendly   •   Dasharath Stadium, Kathmandu',8.4,'TI',slate)
 label(W-m,H-22,f'{n}   /   4',8.5,'TB',teal,2)
def finish(*ys):
 print('Ends',*ys,'limit',H-39)
 c.showPage()
def fig(stem,y,cap,width=463):
 h=width*4.25/8
 c.drawImage(str(root/'figures'/(stem+'.png')),(W-width)/2,H-y-h,width,h)
 return par(m,y+h+3,cap,full,9,10.7,TA_CENTER,slate,11)
def table(x,y,title,rows,cols,ht=15,sz=9,strong=False):
 label(x+cw/2,y+9,title,9,'TB',teal,1)
 y+=15
 line(x,y,cw,teal,.75)
 cols=[i*cw/sum(cols) for i in cols]
 for n,row in enumerate(rows):
  last=n==len(rows)-1 and strong
  if n==0 or n%2==0 or last:
   c.setFillColor(HexColor('#E1EEED' if not n or last else '#F2F6F7'));c.rect(x,H-y-ht,cw,ht,fill=1,stroke=0)
  xx=x
  for j,(val,width) in enumerate(zip(row,cols)):
   f='TB' if n==0 or last else 'T'
   if fm.stringWidth(str(val),f,sz)>width-3:print('wide',val,width)
   label(xx+3 if not j else xx+width-3,y+ht*.5+sz*.34,str(val),sz,f,ink,0 if not j else 2)
   xx+=width
  y+=ht
  if n==0:line(x,y,cw,rule,.45)
 line(x,y,cw,teal,.65)
 return y+7
def ref(x,y,num,txt,url):
 return par(x,y,f'[{num}] <link href="{url}" color="{teal}">{txt}</link>',cw,9,10.7,TA_LEFT,slate,4)
page(1,'Bangladesh box entries and method')
label(W/2,65,'Bangladesh at Nepal',23,'T',ink,1)
label(W/2,89,'Box Entries, Fouls and Throw-Ins',18.5,'T',ink,1)
label(W/2,108,'Group 8   •   CSE490D Mini Case Study',11,'TI',teal,1)
c.acroForm.textfield(name='authors',tooltip='Section, member names and IDs in M1 to M4 order',x=m+3,y=H-129,width=full-6,height=16,fontName='Times-Roman',fontSize=9,borderWidth=0,fillColor=white,textColor=HexColor(ink),maxlen=115,annotationFlags='print')
a=par(x1,133,'<b><i>Abstract—</i>Bangladesh attempted 33 box entries to Nepal’s 29. Two free kicks from opposite flanks gave Anjan Bista headed goals. Bangladesh retained only one of nine throws into the box. These sequences merit review even though the footage leaves 17 first touches unresolved.</b>',size=9.6,ld=11.3)
b=par(x2,133,'<b>Scope.</b> The review covers kick-off through the final whistle [1], [2]. The three logs contain 128 rows. Twelve throws into the box feature in both A and C, leaving 116 distinct tagged plays. All locations use Bangladesh’s attacking direction, including Nepal’s events.',size=9.6,ld=11.3)
y=fig('entries',max(a,b)+1,'<b>Fig. 1.</b> Origins of intended box entries. Small numerals identify zones. Large numerals give counts. Each figure uses a shared scale across its two maps.',445)
a=section(x1,y,'I.  BANGLADESH IN ATTACK  (Q1)')
a=par(x1,a,'Bangladesh started 19 of 33 attempts (57.6%) in zones 21 and 25, beside Nepal’s box. Five of the ten from zone 21 were throws. Seven of the nine from zone 25 were crosses. Zone 20 supplied three crosses, a throw and a free kick.')
a=table(x1,a,'TABLE I.  BANGLADESH BOX ENTRIES',[
['Delivery','Total','Unclear','Success / known'],
['Cross',16,3,'1 / 13   (7.7%)'],['Throw-in',9,7,'0 / 2   (0%)'],['Ground pass',3,0,'1 / 3   (33.3%)'],['Through ball',3,0,'0 / 3   (0%)'],['Lofted pass',1,0,'0 / 1   (0%)'],['Free kick',1,1,'—'],['All',33,11,'2 / 22   (9.1%)']],[78,32,43,90],14,9,True)
a=par(x1,a,'Rakib Hossain featured in both observed successes. At 25:33 he received a square pass from zone 19 inside the area (A14). At 68:45 his zone 25 cross met a low header (A48). The slow replay shows the ball change direction. The receiver’s shirt remains unclear.')
b=section(x2,y,'II.  TAGGING AND COVERAGE')
b=par(x2,b,'Task A includes deliveries from outside the area intended to enter it. A teammate must touch the ball first inside. The last ball for Sazzad Hossain’s goal came from inside the area at 54:30. It falls outside Task A, as does Jamal Bhuyan’s direct shot against the bar [1], [4].')
b=par(x2,b,'A second pass sampled frames every 1.5 seconds, with closer checks of disputed plays. Rapid exchanges and camera cuts can hide events. The notebook links each row to video and records revisions. These AI annotations await group review.')
b=table(x2,b,'TABLE II.  PROVISIONAL REVIEW INTERVALS',[['Slot','Match interval','A','B','C'],['M1','00:00 to 23:30',11,9,12],['M2','23:30 to half-time',15,6,14],['M3','Restart to 70:00',23,5,11],['M4','70:00 to full-time',13,3,6]],[39,120,27,27,27],14,9)
b=par(x2,b,'The AI-G8 tags mark intervals only. The workbook keeps one copy of A49 at 69:53. Both M3 and M4 still need to check it under the ten-second boundary rule.',size=9.4,ld=11)
finish(a,b)
page(2,'Fouls and Nepal attacks')
y=section(m,45,'III.  FOULS AND THE ORIGINS OF NEPAL’S ATTACKS  (Q2–Q3)',full)
y=fig('fouls',y+3,'<b>Fig. 2.</b> Referee decisions by location. Bangladesh committed the fouls on the left. Nepal committed those on the right. The counts include the advantage at 41:57.',474)
a=sub(x1,y,'A. Where Bangladesh conceded fouls')
a=par(x1,a,'Bangladesh conceded 14 tagged fouls. Five came in its own deep band (zones 6–10), three around halfway (11–15) and six beyond that band (16–25). Zone 20, high on Bangladesh’s right, had the most with three (21.4%).')
a=par(x1,a,'Trips made up half the total (7/14). Two were pushes (14.3%). The other five (35.7%) include collisions where the footage does not distinguish the exact infringement. At 49:30, the referee stopped play for treatment after a collision. A dropped ball followed, so the log excludes that stoppage.')
a=table(x1,a,'TABLE III.  WHO DREW THE FOULS?',[
['Nepal player','Role','Fouls','Zones'],['Anjan Bista','ST',3,'6, 12, 16'],['Bimal Gharti Magar','ST',3,'10, 13, 19'],['Tej Tamang','CM',2,'8, 9'],['Sujal Shrestha','W',1,'8'],['Unidentified','—',5,'12, 20 (3), 24']],[98,32,34,82],15,9)
a=par(x1,a,'Bista and Magar drew six of the nine fouls with identified recipients. Each drew one of the two fouls that led to headed goals. Five missing identities limit any ranking of who drew the most contact.')
a=sub(x1,a,'B. Where Bangladesh won fouls')
a=par(x1,a,'Bangladesh won nine, two each in zones 15 and 18 and one each in 4, 11, 13, 17 and 20. Four came in zones 16–20 (44.4%). In zone 18, a trip led to Bhuyan’s shot off the bar. Later, the referee played advantage when Sesehang Angdembe held a runner and Biplu Ahmed broke forward.')
b=sub(x2,y,'C. How the two maps overlap')
b=par(x2,b,'Nepal’s busiest delivery zones were 1 and 5, with six attempts each. Together they supplied 41.4% of its 29 attempts, including all four corners. Bangladesh did not concede a tagged foul in either zone.')
b=par(x2,b,'The two distributions overlap in zones 6, 8, 10, 12, 13 and 16. In all, 14 of Nepal’s 29 attempts (48.3%) started in one of those six zones. Many deliveries and fouls can share a zone without being part of the same move.')
b=table(x2,b,'TABLE IV.  TWO FOULS FOLLOWED BY GOALS',[
['Foul time','Zone','Free kick','Delivery to Bista'],['17:01','6','17:42','Magar  (A10)'],['35:52','10','37:33','Rai  (A22)']],[54,37,62,91],16,9.2)
b=par(x2,b,'Hemanta Biswas challenged Bista on Bangladesh’s left. Magar delivered the resulting free kick. On the opposite side, Tutul Badsha fouled Magar. After treatment, Bishal Rai crossed for Bista’s third goal [1], [5]. The third-goal attribution follows the footage and [5]. No. 8 stands over the ball while No. 6 is away from it, despite a different attribution in [6].')
b=par(x2,b,'Two of Nepal’s seven free-kick deliveries produced goals. The ball at 24:09 drops into the box as the replay ends, but the first touch is unclear. Nepal’s middle goal followed a parried shot [4], so it supplies no additional successful pass in the log.')
b=sub(x2,b,'D. A specific defensive adjustment')
b=par(x2,b,'Review who tracks Bista as the kick is taken on each flank. Assign a marker to follow his first run and a second defender to protect the space in front of goal. Practise both sides. In this match the decisive deliveries came from opposite flanks.')
finish(a,b)
page(3,'Throw-ins and changes by half')
y=section(m,45,'IV.  THROW-INS AND SECOND-HALF CHANGES  (Q4, Q6)',full)
y=fig('throws',y+3,'<b>Fig. 3.</b> Throw-in origins. Only the two touchline columns can contain throws. The counts include releases for which the length or five-second outcome is unclear.',474)
a=sub(x1,y,'A. Where each side restarted play')
a=par(x1,a,'Bangladesh took ten throws from zones 16 and 21 combined (41.7% of 24). Retention differed sharply along that flank. Bangladesh kept four of five from zone 16 and one of five from zone 21. Nepal took four throws each from zones 10 and 15 (8/19 combined, 42.1%). All four in zone 15 were short.')
a=par(x1,a,'Long throws travelled roughly 15 m or more, or entered the box. Bangladesh went long on 18 of 23 classified throws (78.3%) and short on five (21.7%). Nepal split its 18 classified throws evenly, nine long and nine short. One throw per team had no reliable length.')
a=table(x1,a,'TABLE V.  POSSESSION AFTER FIVE SECONDS',[
['Team and length','Throws','Kept / known','Rate'],['BD long',18,'8 / 18','44.4%'],['BD short',5,'5 / 5','100%'],['BD unclear',1,'1 / 1','100%'],['BD overall',24,'14 / 24','58.3%'],['Nepal long',9,'6 / 8','75.0%'],['Nepal short',9,'6 / 8','75.0%'],['Nepal unclear',1,'0 / 0','—'],['Nepal overall',19,'12 / 16','75.0%']],[84,45,66,48],14.6,9.2)
a=par(x1,a,'Retention includes winning a foul or a restart off an opponent. Three Nepal outcomes were unclear. Treating all three as losses gives 12/19 (63.2%). Treating them as retentions gives 15/19 (78.9%). Both exceed Bangladesh’s 58.3%, though the gap could be as small as 4.9 percentage points.')
b=sub(x2,y,'B. What Bangladesh gained from going long')
b=par(x2,b,'Bangladesh kept possession after <b>one of nine</b> throws into the area (11.1%) and <b>seven of nine</b> other long throws (77.8%). Nepal kept two of its three box throws. A long throw to a crowded goalmouth and a long throw back to support serve different purposes.')
b=par(x2,b,'The exception for Bangladesh came at 30:15. Rahmat Mia’s throw won a corner (C16). That counts as retention even though the first touch was unclear (A17). When protecting possession, Bangladesh could give the thrower a short return option and position a player outside the box for clearances.')
b=sub(x2,b,'C. The change after half-time')
b=table(x2,b,'TABLE VI.  TEAM TOTALS BY HALF',[
['Team','Half','A','Touch','B','C','Kept'],*[[('BD' if r['team']=='BD' else 'Nepal'),r['half'],r['entries'],f"{r['success']}/{r['known A']}",r['fouls committed'],r['throws'],f"{r['kept']}/{r['known C']}"] for r in data['halves']]],[50,30,24,42,23,23,43],15.4,9.2)
b=par(x2,b,'A counts entry attempts, B fouls committed and C throws. Touch and Kept show successes over known outcomes.',size=9,ld=10.6,align=TA_LEFT,colour=slate)
b=par(x2,b,'Bangladesh’s attempts barely changed (17 to 16), but it tried three through balls after the break and none before. Fouls committed fell from eight to six and fouls won from seven to two. Throw retention was similar at 8/14 (57.1%) and 6/10 (60.0%).')
b=par(x2,b,'Nepal increased its attempts from nine to 20. Six crosses and four corners accounted for ten of its second-half attempts. Both confirmed successes came before half-time. Four of the first nine outcomes are unknown, so the apparent decline in success is hard to quantify.')
finish(a,b)

