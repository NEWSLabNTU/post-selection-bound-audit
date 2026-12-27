"""Scratch only: the same trial with the two suggested changes applied to the scratch copy of the intake."""
from pathlib import Path
S=Path(__file__).resolve().parent
p=S/'task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/tail08/intake/receive_tail.py'
orig=p.read_bytes();t=orig.decode()
def sub(a,b):
    global t
    assert t.count(a)==1,a;t=t.replace(a,b)
sub("need(w.listing()==listing,'package')","need(sha(w.listing())==listing,'package')")
sub("need(kind in ('START','CLOSED','LIB_STOP') and kind not in seen)","need(kind in ('START','CLOSED','LIB_STOP')+(('NSS',) if seed=='07' else ()) and kind not in seen)")
sub("seen[kind]=(h,text) if kind=='LIB_STOP' else","seen[kind]=(h,text) if kind in ('LIB_STOP','NSS') else")
p.write_bytes(t.encode())
try:exec(compile((S/'try_intake.py').read_bytes(),str(S/'try_intake.py'),'exec'))
finally:p.write_bytes(orig)
