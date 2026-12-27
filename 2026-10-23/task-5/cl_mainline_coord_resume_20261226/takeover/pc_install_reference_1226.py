"""Keep the exact reviewed PC helper bytes as a text attachment, never run it."""
from pathlib import Path
import hashlib
u=Path(__file__).resolve().parent
b=(u.parents[1]/r'cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\install_once.py').read_bytes()
def compare(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b: raise SystemExit(2)
def digest(x):return hashlib.sha256(x).hexdigest()
compare('source',digest(b),'a0f63bbadd2d96d5be86698f24249aa3c2e16640e082233ecdbe8fb82701dc51')
r=b[:1179]+b'\n'+b[1179:]
compare('reversed',r[:1179]+r[1180:]==b,True)
compare('candidate',digest(r),'9560dd73555a186935e6c5a1e8c55b098dc6cf7cc895229863a97bdd52ce522a')
p=u/'records'/'install_once_r2_source.txt'
with p.open('xb') as f: compare('length',f.write(r),3656)
compare('readback',p.read_bytes()==r,True)
