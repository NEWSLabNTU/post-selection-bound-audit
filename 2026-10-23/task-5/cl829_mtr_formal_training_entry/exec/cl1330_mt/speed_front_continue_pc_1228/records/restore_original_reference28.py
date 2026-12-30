from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='RESOURCE_RULE_PARALLEL_20261228'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
from datetime import datetime,timezone,timedelta
say('PC',datetime.now(timezone(timedelta(hours=8))).isoformat())
mt=home.parent
def bind(f,h,r,rh):
    ck(str(r),r.is_file(),True)
    b=r.read_bytes();ck('claims sha',sha(b),rh)
    v=b.decode('utf-8-sig').splitlines()
    ck('last',v[-1],'RESULT: PASS')
    ck('bound',[x.split()[-1] for x in v if x.lower().startswith('draft sha256 after fill:')],[h])
    ck(str(f),f.is_file(),True)
    a=f.read_bytes();ck('body sha',sha(a),h)
    return a.decode('utf-8-sig').splitlines()
def order(k,h,rh):return bind(tc/(k+'.md'),h,tc/('CLAIMS_'+k+'.txt'),rh)


o=["MT241_ISSUANCE_AND_CHECKPOINT_PC_20261228","029141929ed4619c60b17e59a42274c6a8c8a79ddd25872e3d2ec50a9c28ed7b","d7de77cfd9a31ef12b6f6c04e20b250982cb9887c81fe6648c4dcd9998230945"]
ds=order(*o)
tab={p[0]:(root/p[2][3:],p[3]) for p in (l.split(' | ') for l in ds) if len(p)==4 and p[1]=='sha' and p[2].startswith('T5'+chr(92))}
def known(k):
    f,h=tab[k]
    raw=f.read_bytes()
    ck(k+' '+f.name,sha(raw),h)
    return raw

from difflib import unified_diff
p=rec/'purpose_index28.py';q=rec/'index_dispatch_source28.py'
x=p.read_bytes()
ck('original helper',sha(x),'46082aec91a874f25c92d66a7f9815f0ec340ca317e5af45d233db8ea408ebd3')
ck('prior recorded reason',sha((rec/'purpose_reason28.txt').read_bytes()),'f0826ad5004962b2a8e600dfbb6439d40ff470df9eb92f49874208fec5bb2d33')
before=b'cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_continue_pc_1228/records/scope_front28.txt'; after=b'cl829_mtr_formal_training_entry/exec/cl1330_mt/speed_front_pc_1228/records/scope_front28.txt'
ck('selector at', [i for i,t in enumerate(x.splitlines(),1) if before in t],[52])
ck('single selector',x.count(before),1)
y=x.replace(before,after)
ck('unchanged if reversed',sha(y.replace(after,before)),sha(x))
ck('same original helper digest',y.count(b'866f417fbf46f7a04ed478e0709f5871d160fe5d3a195e6d107df4da1eebf57f'),1)
patch=''.join(unified_diff(x.decode().splitlines(True),y.decode().splitlines(True),p.name,q.name))
with q.open('xb') as f:f.write(y)
r=rec/'purpose_change28.diff'
with r.open('xb') as f:f.write(patch.encode())
ck('new helper',sha(q.read_bytes()),sha(y))
ck('difference',sha(r.read_bytes()),sha(patch.encode()))
ck('after',sha(src.read_bytes()),sys.argv[1])
