import sys,difflib,hashlib,importlib.util
from pathlib import Path
T=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
A=T/'order139s07';B=T/'tail08/ocert07_r3'
def names(d):return [l.split('  ')[1] for l in (d/'FILES').read_text(encoding='utf-8').splitlines()]
old={n:(A/n).read_bytes() for n in names(A)};new={n:(B/n).read_bytes() for n in names(B)}
diff=[]
for n in sorted(set(old)|set(new)):
    a,b=old.get(n,b'').decode('utf-8-sig').splitlines(True),new.get(n,b'').decode('utf-8-sig').splitlines(True)
    diff.extend(difflib.unified_diff(a,b,'before/'+n if n in old else '/dev/null','after/'+n if n in new else '/dev/null'))
print('diff file equals recomputed',''.join(diff).encode()==(B/'changes.diff').read_bytes())
print('old FILES',hashlib.sha256((A/'FILES').read_bytes()).hexdigest(),'new',hashlib.sha256((B/'FILES').read_bytes()).hexdigest())
print('folder extra',sorted(p.name for p in B.iterdir() if p.name not in new))
m=b'\ndef runtime(s,run,t,stage'
print('runtime tail equal',old['concurrent139.py'][old['concurrent139.py'].index(m):]==new['concurrent139.py'][new['concurrent139.py'].index(m):])
print('sender folder',B.parent/'link08prod',(B.parent/'link08prod').exists(),'original',(A.parent/'link08prod/contact08.py').exists())
p=Path(__file__).resolve().parent/'tail08/ocert07_r3/wire.py'
s=importlib.util.spec_from_file_location('wire',p);w=importlib.util.module_from_spec(s);s.loader.exec_module(w)
try:w.send('x',b'')
except Exception as e:print('send ->',type(e).__name__,e)
