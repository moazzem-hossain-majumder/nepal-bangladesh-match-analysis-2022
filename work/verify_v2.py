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
assert [(k,r[0]) for k in 'ABC' for r in data[k] if 'Check event.' in r[-1]]==[('A',21),('A',39),('C',34)]
assert not B.note.str.contains('TS 65:12').any()
assert len(A[A.outcome.isna()])==15
assert C.retained_5s.isna().sum()==3
assert C[C.boundary=='yes'].event_id.tolist()==[7]
assert not A.boundary.eq('yes').any() and not B.boundary.eq('yes').any()
assert (len(A),len(B),len(C),len(paired))==(60,23,40,10)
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
