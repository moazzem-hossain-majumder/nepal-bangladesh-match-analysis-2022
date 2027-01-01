from pathlib import Path
import json
R="""BD 1 GK 90 Anisur Rahman
BD 2 FB 90 Rahmat Mia
BD 5 CB 60 Tutul Badsha
BD 6 DM 90 Jamal Bhuyan
BD 8 CM 72 Biplu Ahmed
BD 9 W 60 Matin Miah
BD 10 AM 81 Hemanta Biswas
BD 11 W 90 Rakib Hossain
BD 12 FB 90 Bishwanath Ghosh
BD 15 ST 81 Sazzad Hossain
BD 18 FB 45 Rimon Hossain
BD 3 FB 45 Yeasin Arafat
BD 14 CB 30 Tariq Kazi
BD 19 W 30 Mohammad Ibrahim
BD 20 ST 18 Sumon Reza
BD 13 CM 9 Atiqur Rahman Fahad
BD 17 W 9 Foysal Fahim
OPP 16 GK 90 Kiran Chemjong
OPP 2 FB 90 Dinesh Rajbanshi
OPP 4 CB 90 Ananta Tamang
OPP 6 FB 90 Suman Aryal
OPP 8 AM 64 Bishal Rai
OPP 10 ST 84 Bimal Gharti Magar
OPP 12 CM 84 Sesehang Angdembe
OPP 13 CM 90 Tej Tamang
OPP 14 ST 90 Anjan Bista
OPP 15 W 64 Sujal Shrestha
OPP 32 CB 90 Rohit Chand
OPP 21 W 26 Manish Dangi
OPP 24 CM 26 Suraj Jeu Thakuri
OPP 11 ST 6 Aashish Chaudhary
OPP 17 W 6 Ritik Khadka"""
P=[]; lookup={}
for i,line in enumerate(R.splitlines()):
 t,no,pos,m,name=line.split(' ',4)
 m=int(m)
 bench=11<=i<17 or i>=28
 note=('On at half-time' if bench and m==45 else f'On at {90-m} min' if bench else 'Full match' if m==90 else 'Off at half-time' if m==45 else f'Started, off at {m} min')
 P.append([t,int(no),name,pos,m,note])
 lookup[t,no]=[int(no),name,pos]
D={k:[] for k in 'ABC'}
def clock(t):return '%02d:%02d'%divmod(t,60)
# A whole-second video marker can fall on the other side of a clock tick.
# Prefer the broadcast reading at release in those cases.
displayed = {944:1202, 1652:1909, 3989:3048, 5509:4568}
for line in Path('coded.txt').read_text(encoding='utf8').strip().splitlines():
 src,code,z,a,r,k,o,desc=line.split(' ',7)
 v=int(src)
 assert 0<=v<=2585 or 3537<=v<=6493
 h=1 if v<3000 else 2
 tau=v+257 if h==1 else v-837 if v<3665 else v-942 if v<6342 else v-944
 tau=displayed.get(v,tau)
 est= (h==2 and (v<3665 or v>=6342)) or (h==1 and tau>=2700)
 tm=clock(tau) if tau<h*2700 else str(h*45)+'+'+clock(tau-h*2700).lstrip('0').rjust(4,'0')
 seg=1+sum(tau>=b for b in [1200,2400,3600,4800])
 boundary='yes' if any(abs(tau-b)<=10 for b in [1200,2400,3600,4800]) else 'no'
 team='BD' if code[0]=='D' else 'OPP'
 task=code[1]
 who=lambda t,n:lookup[t,n] if n!='-' else ['unknown',None,None]
 an=who(team,a)[:2]
 rn=who(('BD' if team=='OPP' else 'OPP') if task=='B' else team,r)
 if task!='B' and r=='-':rn=[None]*3
 row=[len(D[task])+1,'AI-G8-M'+str(seg),h,tm,boundary,team,int(z)]
 if task=='A': row+=[dict(c='cross',b='through ball',l='lofted pass',k='corner',f='free kick',g='ground pass',t='throw-in')[k]]+an+rn[:2]+[dict(y='success',n='fail').get(o),None]
 if task=='B': row+=an+rn+[dict(t='trip',p='push',o='other',h='holding / shirt pull')[k],dict(n='none',y='yellow').get(o)]
 if task=='C': row+=an+rn[:2]+[dict(s='short',l='long').get(k),dict(y='yes',n='no').get(o),None]
 if (a=='-' or (task=='B' and r=='-')) and 'Fouler unclear' not in desc:desc+=' ID unclear.'
 if (k=='?' or o=='?') and 'unclear' not in desc.lower():desc+=' Result unclear.'
 row.append('TS '+clock(v)+' | '+('Clock est. ' if est else '')+desc)
 assert len(row)==15
 D[task].append(row)
for t,rows in D.items():
 for team in ['BD','OPP']:
  print(t,team,len([r for r in rows if r[5]==team]))
 for r in rows:
  if r[4]=='yes':print('boundary',r)
json.dump({'Players':P,**D},open('data.json','w'))
