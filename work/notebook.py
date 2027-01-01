import asyncio
import sys
import nbformat as nb
from nbclient import NotebookClient
from pathlib import Path
if sys.platform == 'win32':
 asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
folder=Path('../outputs/Group8-01a2b79f').resolve()
doc=nb.v4.new_notebook(metadata={'kernelspec':{'display_name':'Python 3','name':'python3','language':'python'}})
for x in Path('analysis.py').read_text(encoding='utf8').split('# %%')[1:]:
 doc.cells.append(nb.v4.new_markdown_cell(x[3:].strip()) if x.startswith(' md') else nb.v4.new_code_cell(x.strip()))
NotebookClient(doc,kernel_name='python3',timeout=150,resources={'metadata':{'path':str(folder)}}).execute()
nb.validate(doc)
nb.write(doc,folder/'Group8_analysis.ipynb')
for c in doc.cells:
 for o in c.get('outputs',[]):
  if o.output_type=='stream':print(o.text)
  if 'data' in o and 'text/html' in o.data:print(o.data['text/plain'])
