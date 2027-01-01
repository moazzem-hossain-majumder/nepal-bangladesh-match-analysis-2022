from pathlib import Path
import nbformat, json, os, base64, csv
import pymupdf
from PIL import Image as PILImage
from zipfile import ZipFile
from xml.etree import ElementTree as ET
w=Path.cwd()
os.chdir('../outputs/Group8-01a2b79f')
doc=nbformat.read('Group8_analysis.ipynb',as_version=4)
nbformat.validate(doc)
assert all(c.execution_count and not any(out.output_type=='error' for out in c.outputs) for c in doc.cells if c.cell_type=='code')
source_cells=(w/'analysis.py').read_text(encoding='utf8').split('# %%')[1:]
assert [c.source for c in doc.cells]==[s[3:].strip() if s.startswith(' md') else s.strip() for s in source_cells]
images=[base64.b64decode(o.data['image/png']) for c in doc.cells for o in c.get('outputs',[]) if 'image/png' in o.get('data',{})]
figs=[Path('figures')/(name+'.png') for name in ('entries','fouls','throws')]
assert images==[f.read_bytes() for f in figs]
exec(next(c.source for c in doc.cells if c.cell_type=='code'))
data=json.loads((w/'data.json').read_text())
for name,k in zip(['Players','A_BoxEntries','B_Fouls','C_ThrowIns'],['Players','A','B','C']):
 frame=tabs[name]
 assert len(frame)==len(data[k])
 for i,expected in enumerate(data[k]):
  for j,v in enumerate(expected):
   found=frame.iat[i,j]
   assert (pd.isna(found) if v==None else found==v),(k,i,j,v,found)
assert [(k,r[0]) for k in 'ABC' for r in data[k] if 'Check event.' in r[-1]]==[('A',27),('A',38),('A',45),('A',49),('A',57),('C',35)]
assert not B.note.str.contains('TS 65:12').any()
assert len(A[A.outcome.isna()])==6
assert C.retained_5s.isna().sum()==7
assert C[C.boundary=='yes'].event_id.tolist()==[7]
assert not A.boundary.eq('yes').any() and not B.boundary.eq('yes').any()
assert (len(A),len(B),len(C),len(paired))==(59,21,42,9)
assert [d.groupby('team').size().tolist() for d in tasks.values()]==[[28,31],[13,8],[21,21]]
assert A.outcome.eq('success').groupby(A.team).sum().tolist()==[4,6]
assert C.retained_5s.eq('yes').groupby(C.team).sum().tolist()==[11,12]
assert C.retained_5s.groupby(C.team).count().tolist()==[17,18]
assert C.length.eq('long').groupby(C.team).sum().tolist()==[17,10]
assert C.loc[C.event_id.eq(7),'length'].item()=='long'
assert len(A)+len(B)+len(C)-len(paired)==113
assert [int(df.actor.ne('unknown').sum()) for df in (A,B,C)]==[29,13,29]
assert [len(t[~t.check]) for t in (A,B,C)]==[54,21,41]
crosses=A[(A.team=='BD') & (A.pass_type=='cross')]
assert len(crosses)==16 and crosses.outcome.eq('success').sum()==2
assert A[A.team=='OPP'].zone.isin(B[B.team=='BD'].zone).sum()==21
assert B.set_index('event_id').loc[[5,16,17,18],'fouled_no'].tolist()==[10,13,6,10]
assert B.set_index('event_id').loc[[16,17,18],'fouler_no'].tolist()==[11,11,12]
assert B.loc[B.event_id.eq(19),'match_time'].item()=='68:14'
assert A.loc[A.event_id.eq(49),'match_time'].item()=='76:08'
assert C.loc[C.event_id.eq(33),'match_time'].item()=='65:33'
assert C.loc[C.event_id.eq(33),'retained_5s'].isna().all()
assert C.set_index('event_id').loc[[37,41],'thrower_no'].tolist()==[6,14]
assert C.loc[C.event_id.eq(39),'receiver_no'].item()==2
for frame,col in [(A,'outcome'),(B,'fouled_position'),(B,'card'),(C,'length'),(C,'retained_5s')]:
 assert frame.loc[frame[col].isna(),'note'].str.contains('unclear',case=False).all()

# Recheck the old flags, cross-references and decisions at the original video times.
for k,df in tasks.items():
 assert df.event_id.tolist()==list(range(1,len(df)+1))
 times=[60*int(m)+int(s) for m,s in df.note.str.extract(r'^TS (\d+):(\d{2})').values]
 assert times==sorted(set(times))
entries=A.set_index('event_id')
throws=C.set_index('event_id')
assert not entries.at[4,'check'] and pd.isna(entries.at[4,'outcome'])
assert throws.at[1,'retained_5s']=='no' and pd.isna(throws.at[35,'length']) and pd.isna(throws.at[35,'retained_5s'])
assert A.loc[A.outcome.isna(),'event_id'].tolist()==[4,7,12,24,30,37]
assert entries.loc[[14,44,57],'receiver_no'].tolist()==[15,15,21]
assert entries.loc[[19,23,45,47,49,57,58],'passer_no'].tolist()==[6,11,14,11,13,11,17]
assert entries.loc[[30,45,57],'match_time'].tolist()==['50:48','69:54','90+0:37']
assert entries.loc[[27,38,45,49,57],'outcome'].eq('fail').all()
assert A[~A.check].groupby('team').outcome.count().tolist()==[24,24]
assert A[~A.check].groupby('team').size().tolist()==[28,26]
for c,a in [(1,4),(27,29),(33,40),(39,52),(40,53)]:
 assert f'A{a}' in throws.at[c,'note']
nepal=A[A.team=='OPP']
conceded=B[B.team=='BD']
assert nepal.zone.mask(nepal.event_id.eq(9),6).isin(conceded.zone.mask(conceded.event_id.eq(6),6)).sum()==13

# Independently compare each player's involvements to the printed row.
with pymupdf.open('Group8_report.pdf') as pdf:
 assert len(pdf)==4
 pages=[page.get_text() for page in pdf]
 words=[' '.join(p.split()) for p in pages]
 assert all(t in words[0] for t in ['122 rows describe 113 plays','4 of 24','6 of 29','2 / 16 (12.5%)'])
 assert 'Rai (A22)' in words[1] and '13 of 31' in words[1]
 assert '54 entries, 21 fouls and 41 throws' in words[3]
 assert all('M'+str(n) in pages[0] for n in range(1,6))
 for i,figfile in enumerate(figs):
  xref,=pdf[i].get_images()
  with PILImage.open(figfile) as png:
   assert pymupdf.Pixmap(pdf,xref[0]).samples==png.convert('RGB').tobytes()
 for team,shirt,name,_,minutes,_ in data['Players']:
  row=[name,str(minutes)]
  for task in 'ABC':
   first,second=(8,10) if task=='A' else (7,9)
   target_team={'BD':'OPP','OPP':'BD'}[team] if task=='B' else team
   n=sum((r[5]==team and r[first]==shirt) or (r[5]==target_team and r[second]==shirt) for r in data[task])
   row.append(f'{n} / {90*n/minutes:.2f}')
  assert '\n'.join(row) in pages[3],name
 for team in ('BD','OPP'):
  for half in (1,2):
   a,b,c=[[r for r in data[k] if r[5]==team and r[2]==half] for k in 'ABC']
   def frac(rows,success):
    return f'{sum(r[12]==success for r in rows)}/{sum(r[12]!=None for r in rows)}'
   row=['BD' if team=='BD' else 'Nepal',str(half),str(len(a)),frac(a,'success'),str(len(b)),str(len(c)),frac(c,'yes')]
   assert '\n'.join(row) in pages[2],row
 print('PDF matches all 32 player rows, four half summaries and three notebook graphics')
mapping=list(csv.DictReader((w.parent/'review/event-map.csv').open()))
current={k+str(r[0]):r[-1].split()[1] for k in 'ABC' for r in data[k]}
live=[r for r in mapping if r['current_id']!='removed']
assert len(live)==len(current)==122
assert {r['current_id'] for r in live}==set(current)
for r in live:
 assert current[r['current_id']]=='%02d:%02d'%divmod(int(r['current_video_seconds']),60)
old={r['id_6b3a3ac']:r['current_id'] for r in mapping if r['id_6b3a3ac'] not in ('','removed')}
assert len(old)==123 and {k for k,v in old.items() if v=='removed'}=={'A21','A32'}
assert [old[key] for key in ('A4','A28','A32','A40','A51','C35')]==['A4','A27','removed','A38','A49','C35']
assert set(current)-set(old.values())=={'A57'}
assert current['A57']=='106:21'
coverage=list(csv.DictReader((w.parent/'review/coverage.csv').open(encoding='utf8')))
elapsed=0
for part in coverage:
 def timestamp(s):
  h,m,sec=map(int,s.split(':'))
  return 3600*h+60*m+sec
 assert timestamp(part['video_start'])==elapsed
 elapsed+=int(part['samples'])
 assert timestamp(part['video_end_exclusive'])==elapsed
assert elapsed==6770
log=(w/'reviewlog.md').read_text(encoding='utf8')
assert log.count('&t=')==113
for key,ts in current.items():
 assert any(f'[{ts}]' in line and key in line.split('|')[3].strip().split(' + ') for line in log.splitlines())
print('Checked the old flags, all video markers, coverage intervals and 113 review links')
with ZipFile(source) as z:
 assert z.testzip()==None
 for path in z.namelist():
  if path.startswith('xl/worksheets/sheet') and path.endswith('.xml'):
   root=ET.fromstring(z.read(path))
   assert not root.findall('.//{*}c[@t="e"]')
   tags=[e.tag.split('}')[-1] for e in root]
   ordered=['hyperlinks','printOptions','pageMargins','pageSetup','drawing']
   assert [tag for tag in tags if tag in ordered]==[tag for tag in ordered if tag in tags]
   assert all(len(view.findall('{*}pane'))<=1 for view in root.findall('.//{*}sheetView'))
   if path in {f'xl/worksheets/sheet{i}.xml' for i in (6,7,8)}:
    assert len(root.findall('.//{*}dataValidation'))==7
   print(path,'validations',len(root.findall('.//{*}dataValidation')))
with ZipFile('../Group8_files.zip') as z:
 assert z.testzip()==None
 files=[n for n in z.namelist() if not n.endswith('/')]
 assert len(files)==6
 for n in files:
  assert z.read(n)==Path(n).read_bytes()
 print('Exact archive verified',files)
