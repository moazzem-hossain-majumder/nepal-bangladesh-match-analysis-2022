from pathlib import Path
import pymupdf as fitz
pdf=fitz.open(next(Path('../outputs').glob('*/*.pdf')))
print('PDF',len(pdf),'pages',sum(len(p.get_links()) for p in pdf),'links')
for i,p in enumerate(pdf):
 print(i+1,[(f.field_name,f.field_type_string) for f in p.widgets()])
 p.get_pixmap(matrix=fitz.Matrix(1.23,1.23)).save(f'page{i+1}.png')
