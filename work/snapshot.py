import nbformat,os,json
from pathlib import Path
out=Path.cwd()/'snapshot.json'
os.chdir('../outputs/Group8-01a2b79f')
doc=nbformat.read("Group8_analysis.ipynb",as_version=4)
for cell in doc.cells:
 if cell.cell_type=='code':
  if cell.source.startswith("def maps"):continue
  exec(cell.source)
assert len(review)==sum(map(len,tasks.values()))
assert half.entries.sum()==len(A) and half.throws.sum()==len(C)
assert paired.shape[0]==C.into_box.sum()
assert overlap.sum()==sum(1 for z in nep.zone if z in set(against.zone))
def counts(rows, field, positive):
 values=rows[field]
 return [len(rows),int(values.count()),int(values.eq(positive).sum())]

entries={kind:counts(group,'outcome','success') for kind,group in bd.groupby('pass_type')}
entries['all']=counts(bd,'outcome','success')
throws={}
for team, rows in C.groupby('team'):
 groups=rows.groupby(rows.length.fillna('unclear'))
 throws[team]={kind:counts(group,'retained_5s','yes') for kind,group in groups}
 throws[team]['overall']=counts(rows,'retained_5s','yes')
drawn=[]
for name,group in against.groupby(against.fouled_name.fillna('Unidentified')):
 drawn.append([name,group.fouled_position.fillna('—').iloc[0],len(group),
               ', '.join(map(str,sorted(group.zone)))])
drawn.sort(key=lambda row:(row[0]=='Unidentified',-row[2],row[0]))
out.write_text(json.dumps({
 'players':players.reset_index().to_dict('records'),
 'halves':half.reset_index().to_dict('records'),
 'successful':A[A.outcome.eq('success')].event_id.tolist(),
 'entries':entries,'throws':throws,'drawn':drawn,
 'shared':int(overlap.sum()),'clear_actors':[int(task.actor.ne('unknown').sum()) for task in (A,B,C)]
},indent=2)+'\n',encoding='utf8')
print(rates(C,["team","into_box","length"],"retained_5s","yes"))
print(rates(C,["thrower_name"],"retained_5s","yes"))
print(against[['match_time','fouled_name','fouler_name']])
