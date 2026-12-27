import re,ast,sys
from pathlib import Path
S=Path(__file__).resolve().parent
for n in ('b08','cert08','cert07'):
    t=(S/(n+'.sh')).read_text(encoding='ascii')
    line=[l for l in t.split('\n') if l.startswith('for n,b in {')][0]
    files=ast.literal_eval(line[len('for n,b in '):-len('.items():')])
    (S/(n+'_job.sh')).write_bytes(files['job.sh']);print('==',n,sorted(files));print(files['job.sh'].decode())
