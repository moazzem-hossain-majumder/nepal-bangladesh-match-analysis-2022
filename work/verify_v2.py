from pathlib import Path
import nbformat, json, os
from zipfile import ZipFile
from xml.etree import ElementTree as ET
w=Path.cwd()
os.chdir('../outputs/Group8-01a2b79f')
doc=nbformat.read('Group8_analysis.ipynb',as_version=4)
nbformat.validate(doc)
assert all(c.execution_count and not any(out.output_type=='error' for out in c.outputs) for c in doc.cells if c.cell_type=='code')
assert sum('image/png' in o.get('data',{}) for c in doc.cells for o in c.get('outputs',[]))==3
exec(next(c.source for c in doc.cells if c.cell_type=='code'))
data=json.loads((w/'data.json').read_text())
for name,k in zip(['Players','A_BoxEntries','B_Fouls','C_ThrowIns'],['Players','A','B','C']):
 frame=tabs[name]
 assert len(frame)==len(data[k])
 for i,expected in enumerate(data[k]):
  for j,v in enumerate(expected):
   found=frame.iat[i,j]
   assert (pd.isna(found) if v==None else found==v),(k,i,j,v,found)
assert [(k,r[0]) for k in 'ABC' for r in data[k] if 'Check event.' in r[-1]]==[('A',4),('A',28),('A',32),('A',40),('C',35)]
assert not B.note.str.contains('TS 65:12').any()
assert len(A[A.outcome.isna()])==6
assert C.retained_5s.isna().sum()==6
assert C[C.boundary=='yes'].event_id.tolist()==[7]
assert not A.boundary.eq('yes').any() and not B.boundary.eq('yes').any()
assert (len(A),len(B),len(C),len(paired))==(60,21,42,9)
assert [d.groupby('team').size().tolist() for d in tasks.values()]==[[29,31],[13,8],[21,21]]
assert A.outcome.eq('success').groupby(A.team).sum().tolist()==[4,6]
assert C.retained_5s.eq('yes').groupby(C.team).sum().tolist()==[12,12]
assert C.length.eq('long').groupby(C.team).sum().tolist()==[16,10]
assert C.loc[C.event_id.eq(7),'length'].item()=='long'
assert len(A)+len(B)+len(C)-len(paired)==114
import csv
mapping=list(csv.DictReader((w.parent/'review/event-map.csv').open()))
current={k+str(r[0]):r[-1].split()[1] for k in 'ABC' for r in data[k]}
live=[r for r in mapping if r['current_id']!='removed']
assert len(live)==len(current)==123
assert {r['current_id'] for r in live}==set(current)
for r in live:
 assert current[r['current_id']]=='%02d:%02d'%divmod(int(r['current_video_seconds']),60)
with ZipFile(source) as z:
 assert z.testzip()==None
 for path in z.namelist():
  if path.startswith('xl/worksheets/sheet') and path.endswith('.xml'):
   root=ET.fromstring(z.read(path))
   assert not root.findall('.//{*}c[@t="e"]')
   print(path,'validations',len(root.findall('.//{*}dataValidation')))
with ZipFile('../Group8_files.zip') as z:
 assert z.testzip()==None
 files=[n for n in z.namelist() if not n.endswith('/')]
 assert len(files)==6
 for n in files:
  assert z.read(n)==Path(n).read_bytes()
 print('Exact archive verified',files)
