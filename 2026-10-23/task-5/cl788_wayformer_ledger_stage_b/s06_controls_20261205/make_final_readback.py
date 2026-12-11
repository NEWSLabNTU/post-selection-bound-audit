"""Prepare an exact, fresh download of this run's receipts and small raw controls."""
from pathlib import Path
import json,re
D=Path(__file__).parent;root='/tmp3/thsxw_wf/cl788/controls_s06_20261205_01/'
rows=json.loads((D/'records/READ_02_INDEX.json').read_text());dest=D/'records/final_01';dest.mkdir()
commands=[]
for row in rows:
    remote=row['path']
    if not remote.startswith(root) or not re.fullmatch(r'[A-Za-z0-9_./-]+',remote) or '..' in remote.split('/'):raise ValueError(remote)
    rel=remote[len(root):]
    keep=not remote.endswith('.npz') or rel=='t3/POSITIVE_OUTPUTS.npz' or rel.startswith('batch/')
    if not keep:continue
    target=(dest/rel);target.parent.mkdir(parents=True,exist_ok=True)
    commands.append('get '+remote+' '+str(target.resolve()).replace('\\','/'))
with (D/'records/read_final_01.sftp').open('x',encoding='utf-8',newline='\n') as f:f.write('\n'.join(commands)+'\n')
print('CONTROL_METADATA_AND_SMALL_OUTPUT_FILES',len(commands))
