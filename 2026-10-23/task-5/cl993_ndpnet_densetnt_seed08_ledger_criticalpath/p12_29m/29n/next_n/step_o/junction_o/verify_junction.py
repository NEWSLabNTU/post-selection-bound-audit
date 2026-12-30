"""Only the specific additional edge cases under PRIMARY_LANDING_PORT_29O."""
import sys
from pathlib import Path
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
import fit_junction as k
def eq(name,a,b):
    print(name,'observed',a,'expected',b,flush=True)
    if a!=b or type(a)!=type(b):raise ValueError(name)

B,M=4096,1048576
cap=64*M
def case(name,n=10498048,count=13,ctrl=B,extra=0,inodes=0,quota=None,
         ledger=9441280,slots=10):
    r={'scratch':ledger,'inodes':slots,'quota':ledger if quota is None else quota,
       'free_bytes':n,'free_inodes':count}
    v=k.compare(frsize=B,extra_bytes=extra,extra_nodes=inodes,ceiling_bytes=cap,
        ceiling_nodes=64,resources=r,control_bytes=ctrl)
    print(name,'effective inputs',r,'control',ctrl,'other',(extra,inodes))
    return v
def margins(v):
    p=v['margins']
    return p['quota_margin'],p['before_control'],p['worker_lower_margin'],v['fit']

eq('old numbers stay negative',margins(case('old-negative',10493952)),
   (0,(1048576,2),(-4096,0),False))
exact=case('equal')
eq('exact two checks',margins(exact),(0,(1052672,2),(0,0),True))
eq('single debit',(exact['cost'],exact['reserved'],exact['covered']),
   ((9441280,10),(9441280,10),(0,0)))
eq('one less byte',margins(case('minus-byte',10498047)),(0,(1052671,2),(-1,0),False))
eq('one less inode',margins(case('minus-node',count=12)),(0,(1052672,1),(0,-1),False))
eq('next control block',margins(case('next-block',ctrl=4097)),(0,(1048576,2),(-4096,0),False))
eq('quota short',margins(case('minus-quota',quota=9441279)),(-1,(1052672,2),(0,0),False))
eq('full control old room',margins(case('full-unfunded',ctrl=M)),
   (0,(8192,2),(-1044480,0),False))
eq('full control enough',margins(case('full',n=11542528,ctrl=M)),
   (0,(1052672,2),(0,0),True))

v=case('same-volume',n=10498048+16384,count=17,extra=8192,inodes=2,ledger=9441280+8192,slots=12)
eq('same-volume two checks',margins(v),(0,(1060864,4),(0,0),True))
eq('book other once',v['cost'],(9449472,12))
z=case('extra-unreserved',n=10498048+16384,count=17,extra=8192,inodes=2)
eq('spare not a commitment',(z['covered'],z['fit']),((-8192,-2),False))

# 64 MiB and 64 nodes are accounting limits, not the quota or an observed supply.
v=case('ceiling-and-both',n=cap+M+8192,count=67,ledger=cap,slots=64)
eq('full reserved allowance',(v['remaining'],margins(v)),((0,0),(0,(1052672,2),(0,0),True)))
v=case('ceiling-not-gross',n=cap,count=64,ledger=cap,slots=64)
eq('ceiling alone',(v['remaining'],v['fit']),((0,0),False))
v=case('byte-overrun',n=cap*2,count=128,ledger=cap+1)
eq('retain overrun byte',(v['remaining'],v['fit']),((-1,54),False))
v=case('inode-overrun',n=cap*2,count=128,slots=65)
eq('retain overrun inode',(v['remaining'],v['fit']),((cap-9441280,-1),False))
print('INDEPENDENT BOUNDARY PASS. No login, issuance, old verification invocation or storage sampling.')
