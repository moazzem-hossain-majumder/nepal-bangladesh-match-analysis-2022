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
ink='#111111';teal=ink;slate='#222222';rule='#333333'
c=canvas.Canvas(str(root/'Group8_report.pdf'),pagesize=A4)
c.setTitle('Box entries and set pieces in Nepal’s 3–1 win over Bangladesh')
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
 label(x+w/2,y+11,title,10.5,'T',ink,1)
 return y+19
def sub(x,y,title):
 label(x,y+10.5,title,10.6,'TI',teal)
 return y+16
def page(n,title):
 c.bookmarkPage('p'+str(n));c.addOutlineEntry(title,'p'+str(n))
 label(W/2,H-23,str(n),9,'T',ink,1)





def finish(*ys):
 assert max(ys)<H-39,ys
 print('Ends',*ys,'limit',H-39)
 c.showPage()
def fig(stem,y,cap,width=463):
 h=width*4.25/8
 c.drawImage(str(root/'figures'/(stem+'.png')),(W-width)/2,H-y-h,width,h)
 return par(m,y+h+3,cap,full,9,10.7,TA_CENTER,slate,11)
def table(x,y,title,rows,cols,ht=15,sz=9,strong=False):
 num,caption=title.split('.  ',1)
 label(x+cw/2,y+9,num,9,'T',ink,1)
 label(x+cw/2,y+20,caption,8.7,'T',ink,1)
 y+=25
 line(x,y,cw,teal,.75)
 cols=[i*cw/sum(cols) for i in cols]
 for n,row in enumerate(rows):
  last=n==len(rows)-1 and strong


  xx=x
  for j,(val,width) in enumerate(zip(row,cols)):
   f='TB' if n==0 or last else 'T'
   if fm.stringWidth(str(val),f,sz)>width-3:print('wide',val,width)
   label(xx+3 if not j else xx+width-3,y+ht*.5+sz*.34,str(val),sz,f,ink,0 if not j else 2)
   xx+=width
  y+=ht
  if n==0:line(x,y,cw,rule,.45)
  if strong and n==len(rows)-2:line(x,y,cw,rule,.4)
 line(x,y,cw,teal,.65)
 return y+7
def ref(x,y,num,txt,url):
 return par(x,y,f'[{num}] <link href="{url}" color="{teal}">{txt}</link>',cw,9,10.7,TA_LEFT,slate,4)

def percent(positive,known):
 if not known:return '—'
 return f'{positive/known:.1%}'.replace('.0%','%')

def entry_rows():
 for kind in ('cross','throw-in','ground pass','through ball','lofted pass','free kick','all'):
  total,known,hit=data['entries'][kind]
  rate=f'{hit} / {known}   ({percent(hit,known)})' if known else '—'
  yield [kind.capitalize(),total,total-known,rate]

def throw_rows():
 for team,label_text in [('BD','BD'),('OPP','Nepal')]:
  for length in ('long','short','unclear','overall'):
   total,known,kept=data['throws'][team][length]
   yield [f'{label_text} {length}',total,f'{kept} / {known}' if known else '—',percent(kept,known)]

page(1,'Bangladesh box entries and method')
label(W/2,49,'Box Entries and Set Pieces in Nepal’s',22,'T',ink,1)
label(W/2,75,'3–1 Win over Bangladesh',22,'T',ink,1)
label(W/2,98,'Group 8, CSE490D     |     International friendly, Kathmandu, 27 September 2022',10.5,'TI',ink,1)
c.acroForm.textfield(name='authors',tooltip='Section, member names and IDs in M1 to M5 order',x=m+3,y=H-119,width=full-6,height=16,fontName='Times-Roman',fontSize=9,borderWidth=0,fillColor=white,textColor=HexColor(ink),maxlen=150,annotationFlags='print')
a=par(x1,123,'<b><i>Abstract—</i>Bangladesh tried to play the ball into the box 28 times and Nepal 31. Only two of Bangladesh’s 16 crosses reached a teammate first. We counted seven Nepal free kicks aimed at the box, including one borderline call. Anjan Bista headed in two of them, one from each wing.</b>',size=9.5,ld=11)
b=par(x2,123,'The T Sports recording [1] starts at 04:17 on the match clock. All counts exclude the missing opening. We used the course grid [2] with Bangladesh attacking upwards in both halves. Nine throws also qualified as box entries, so the 122 rows describe 113 plays.',size=9.8,ld=11.4)
y=fig('entries',max(a,b)+1,'Fig. 1.   Where each team played the ball towards the penalty area. Small numbers identify zones and large numbers count attempts.',439)
a=section(x1,y,'I.  BANGLADESH’S BOX ENTRIES')
a=par(x1,a,'Both successful crosses came after half-time. At 65:36 Bangladesh worked a throw down the left and crossed from zone 21. A teammate headed wide. Just over three minutes later, Rakib Hossain crossed from zone 25 on the right and Sazzad Hossain stooped to head the ball (68:45).')
a=table(x1,a,'TABLE I.  BANGLADESH BOX ENTRIES',[
['Delivery','Total','Unclear','Success / known'],
*entry_rows()],[78,32,43,90],14,9,True)
a=par(x1,a,'Bangladesh made seven attempts from zone 20 and six from zone 21. Four of the six in zone 21 were throws. From zone 25 on the opposite wing, four of five were crosses. Nepal cut out both high crosses from the left at 56:30 and 56:53.')
b=section(x2,y,'II.  WHAT COUNTS AS AN ENTRY?')
b=par(x2,b,'At 25:33 a short square pass found Sazzad just inside the box. We counted it as a successful entry as soon as he touched the ball. The final pass for his goal at 54:30 started inside the box, so it does not appear in Table I.')
b=par(x2,b,'We counted passes from outside aimed into the area, including those cut out on the way. A teammate had to get the first touch inside. Shots were excluded. At 08:09 Ghosh threw towards players inside the area. The screen went black for 0.7 seconds during the challenge. We counted the throw as an entry and left the first touch blank.')
b=par(x2,b,'Bangladesh succeeded on 4 of 24 entries with a clear first touch (16.7%) and Nepal on 6 of 29 (20.7%). Four Bangladesh outcomes and two Nepal outcomes are missing. If two of those four Bangladesh deliveries reached a teammate and neither of Nepal’s did, the rates would be 6/28 and 6/31. The order would reverse. Leaving out the five provisional entries gives Nepal 6/24 (25%) and leaves Bangladesh on 4/24.')
b=par(x2,b,'Our provisional match-clock split was M1 04:17–20:00, M2 20:00–40:00, M3 40:00–60:00 including first-half stoppage time, M4 60:00–80:00 and M5 80:00–full time. AI review used one frame per second across the recording, closer checks and selected commentary. Group verification is pending.',size=9.5,ld=11.2)
finish(a,b)
page(2,'Fouls and Nepal attacks')
y=section(m,45,'III.  WHERE BANGLADESH GAVE AWAY FREE KICKS',full)
y=fig('fouls',y+3,'Fig. 2.   Fouls committed by Bangladesh (left) and Nepal (right). The right panel includes the advantage played at 41:57.',470)
a=sub(x1,y,'A. Fouls committed by Bangladesh')
a=par(x1,a,'Zone 20 had the most Bangladesh fouls, three out of 13. All three were well up the right wing. The two fouls that led to goals came much closer to Bangladesh’s own penalty area, one on each side.')
a=par(x1,a,'Five fouls came in zones 1–10, three around halfway in zones 11–15 and five further forward. Seven were trips (53.8%) and two were pushes (15.4%). We used “other” for the remaining four. At 49:30 the referee restarted with a dropped ball, so we left that collision out.')
a=table(x1,a,'TABLE II.  NEPAL PLAYERS FOULED BY BANGLADESH',[
['Nepal player','Role','Fouls','Zones'],*data['drawn']],[98,32,34,82],15,9)
a=par(x1,a,'Bimal Gharti Magar drew four fouls, more than anyone else. In zone 20, Rakib challenged Suman Aryal at 57:04 and Bishwanath Ghosh stopped Magar at 60:49. We could not identify the Nepal player in the third incident.')
a=sub(x1,a,'B. Where Bangladesh won fouls')
a=par(x1,a,'Bangladesh won eight fouls. Four were in zones 16–20, including the trip on Hemanta Biswas in zone 18 that gave Jamal Bhuyan his free kick against the bar. The other four came in zones 11, 13 and 15. Only one came after half-time, when Nepal stopped Mohammad Ibrahim near the touchline at 68:14.')
b=sub(x2,y,'C. Comparing the two maps')
b=par(x2,b,'Nepal made ten attempts from zone 1 and six from zone 5. Together they account for 16 of 31 attempts (51.6%), including all four corners. Bangladesh committed one foul in zone 1 and none in zone 5.')
b=par(x2,b,'Twenty-one of Nepal’s 31 attempts began in a zone where Bangladesh had fouled. That figure depends on the first goal. We placed the foul and free kick just on the goal side of the extended penalty-area line. Moving both to zone 6 would leave 13 of 31. We therefore checked which free kicks actually followed the fouls.')
b=table(x2,b,'TABLE III.  TWO FOULS FOLLOWED BY GOALS',[
['Foul time','Zone','Free kick','Delivery to Bista'],['17:01','1','17:42','Magar  (A9)'],['35:52','10','37:33','Rai  (A22)']],[54,37,62,91],16,9.2)
b=par(x2,b,'At 17:01 Hemanta Biswas fouled Bista on Bangladesh’s left. Bista got back into the box and headed in Magar’s free kick. At 35:52 Tutul Badsha fouled Magar on the other wing. After the stoppage Bishal Rai took the kick and Bista headed in again [1].')
b=par(x2,b,'Nepal tried seven free kicks into the box. These two produced the first and third goals. The second came from a rebound after the keeper saved the initial shot.')
b=sub(x2,b,'D. Defending the second free kick')
b=par(x2,b,'By the time Rai stood over the ball, Bista had already scored from a similar delivery. The first thing we would check with the defenders is who picked up Bista when he moved into the box. The camera angle does not tell us which defender had that assignment.')
finish(a,b)
page(3,'Throw-ins and changes by half')
y=section(m,45,'IV.  THROW-INS AND CHANGES AFTER HALF-TIME',full)
y=fig('throws',y+3,'Fig. 3.   Throw-in locations. Each team took 21 throws. The two sides of the grid follow Bangladesh’s left and right.',468)
a=sub(x1,y,'A. Where each side restarted play')
a=par(x1,a,'Bangladesh took four throws from zone 21, next to Nepal’s penalty area, and three from zone 16 further back on the same side. Nepal took four each from zones 10, 11 and 15. Those three zones account for 12 of their 21 throws.')
a=par(x1,a,'We counted a throw as long if it travelled about 15 m or more or went into the box. Bangladesh went long 17 times out of 20 (85%). Nepal split their throws evenly. We could not judge the length of one throw for each side.')
a=table(x1,a,'TABLE IV.  POSSESSION AFTER FIVE SECONDS',[
['Team and length','Throws','Kept / known','Rate'],*throw_rows()],[84,45,66,48],14.6,9.2)
a=par(x1,a,'Bangladesh kept 11 of 17 throws with a clear outcome and Nepal 12 of 18. Winning a foul or another restart counted as keeping the ball. Bangladesh kept all three short throws, too few to tell whether going short would usually work better.')
a=par(x1,a,'At 65:33 Bangladesh threw long down the left. Five seconds later the ball was in the air during a header. We counted the first touch on the cross but left possession unclear.')
b=sub(x2,y,'B. Two throws from the same zone')
b=par(x2,b,'At 30:15 Rahmat Mia threw into the box from zone 21. Nepal got the first touch and conceded a corner. At 48:57 Bishwanath Ghosh threw from the same zone. Rakib got his head to it and missed. Bangladesh kept possession on the first play. The second was the successful box entry.')
b=par(x2,b,'Bangladesh kept one of five throws into the box (20%) and six of eight other long throws (75%). One more box throw and three other long throws had unclear outcomes. At 80:16 Ghosh found Mia outside the box and Mia crossed four seconds later. We counted the cross as the entry.')
b=sub(x2,b,'C. First half and second half')
b=table(x2,b,'TABLE V.  TEAM TOTALS BY HALF',[
['Team','Half','A','Touch','B','C','Kept'],*[[('BD' if r['team']=='BD' else 'Nepal'),r['half'],r['entries'],f"{r['success']}/{r['known A']}",r['fouls committed'],r['throws'],f"{r['kept']}/{r['known C']}"] for r in data['halves']]],[50,30,24,42,23,23,43],15.4,9.2)
b=par(x2,b,'A counts entry attempts, B fouls committed and C throws. Touch and Kept give first touches and throws retained as fractions of known outcomes.',size=9,ld=10.6,align=TA_LEFT,colour=slate)
b=par(x2,b,'Bangladesh made 13 attempts before half-time and 15 after it. Three reached a teammate after the break, compared with one before it. Bangladesh also won seven fouls in the first half and only one in the second.')
b=par(x2,b,'Nepal went from 11 attempts to 20, yet their successful first touches fell from four to two. The missing opening and breaks in the second-half feed left unequal viewing time.')
finish(a,b)

exec(Path('last.py').read_text(encoding='utf8'))
