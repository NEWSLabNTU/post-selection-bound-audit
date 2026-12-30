from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fixtures import make
from paired import *
import base,paired
for v in (base.common,paired.common,common):
    print(v,type(v),getattr(v,'__file__',None),getattr(v,'SEEDS',None))
for f in ['timing.py','paired.py','fixtures.py','base.py']:
    for n,l in enumerate((HERE/f).read_text('utf8').splitlines(),1):
        if 'common' in l:print(f,n,l)
for l in (REC/'timing.txt').read_text('utf8').splitlines()[-8:]:print(l)
