from pathlib import Path
import ast,json,csv,shutil,numpy as np
r=Path(__file__).absolute().parent;RES=r/'results';SC=r.parent/'selection_conditioned'
ARMS=['R0','R-sham','R1']
def write(p,x):Path(p).write_text(json.dumps(x,indent=2),encoding='utf-8')
def csvout(name,rows):
 with (RES/(name+'.csv')).open('w',newline='',encoding='utf-8-sig') as h:
  w=csv.DictWriter(h,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
node=next(n for n in ast.parse((r/'audit.py').read_text()).body if isinstance(n,ast.FunctionDef) and n.name=='E')
exec(compile(ast.Module(body=[node],type_ignores=[]),'registered_E','exec'),globals());E()
for part in ['A','B']:shutil.copyfile(r/(part+'_preview.json'),RES/(part+'.json'))
print('FROZEN_METRICS_LOCAL_REPLAYED')
