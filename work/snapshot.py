import nbformat,os,json
from pathlib import Path
out=Path.cwd()/'snapshot.json'
os.chdir('../outputs/Group8-01a2b79f')
doc=nbformat.read("Group8_analysis.ipynb",as_version=4)
for cell in doc.cells:
 if cell.cell_type=='code':
  if cell.source.startswith("def maps"):continue
  exec(cell.source)
assert len(review)==123 and review.check.sum()==3
assert tuple(half.entries)==(15,16,9,20)
assert paired.shape[0]==10
assert overlap.sum()==14
assert len(bd)==31 and len(nep)==29
assert (players.loc[('BD',2),['A','B','C']].tolist()==[4,1,9])
out.write_text(json.dumps({'players':players.reset_index().to_dict('records'),'halves':half.reset_index().to_dict('records'),'successful':A[A.outcome.eq('success')].event_id.tolist()}))
print(rates(C,["team","into_box","length"],"retained_5s","yes"))
print(rates(C,["thrower_name"],"retained_5s","yes"))
print(against[['match_time','fouled_name','fouler_name']])

