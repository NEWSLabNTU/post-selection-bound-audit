"""PC only. Predict the sole allowed byte delta. Do not import or run the operator helper."""
from pathlib import Path
import hashlib
def sha(b):
    return hashlib.sha256(b).hexdigest()
p=Path(__file__).resolve().parents[2]/r'cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc'
def need(x):
    if not x: raise SystemExit('inconsistent')
b=(p/'install_once.py').read_bytes()
need(sha(b)=='a0f63bbadd2d96d5be86698f24249aa3c2e16640e082233ecdbe8fb82701dc51')
need(sha((p/'deploy.sh').read_bytes())=='c91e1263c337818036b0e5b2528964294fe937d683507433e250763d8087381e')
t=b")import subprocess"
need(b.count(t)==1)
i=b.index(t)+1
need(len(b[:i].splitlines())==27)
changed=b[:i]+b'\n'+b[i:]
need(changed[:i]+changed[i+1:]==b)
compile(changed,'install_once_r2.py','exec')
for name in ('records/install_once.txt','install_once_r2.py','records/install_once_r2.txt'):
    need(not (p/name).exists())
    print('PC absent',name)
print('literal LF after byte',i,'original',sha(b))
print('compile only',len(changed),sha(changed))
print('deploy pin matches',sha((p/'deploy.sh').read_bytes()))
