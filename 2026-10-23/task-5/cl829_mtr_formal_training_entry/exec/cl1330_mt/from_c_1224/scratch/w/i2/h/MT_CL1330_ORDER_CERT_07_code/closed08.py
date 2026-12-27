"""Terminal-only 139 administrative projection. No launcher, window, private table or original recheck."""
import os,sys,stat,socket
from pathlib import Path
import hashlib,json,math,re
from collections import Counter

KEYS=('winner','ordered','all64')
N=584
W=32
def need(ok):
    if not ok:raise ValueError('preserve evidence for review')
def sha(raw):return hashlib.sha256(raw).hexdigest()
def digest(h):return isinstance(h,str) and re.fullmatch('[0-9a-f]{64}',h) is not None
def canonical(obj):
    return (json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def finite(x):return type(x) in (int,float) and math.isfinite(x) and x>=0

enc=canonical
HOME=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/i2/h')
RUN='MT139-CL1311-08-a01'
NEXT=HOME/RUN
PRIOR=HOME/'MT139-CL1311-07-a01'
BASE=HOME/(PRIOR.name+'.CL1330_08')
ORIG={'07':('40cd19be04512c8997818f428f2dc31800861955fdc8a1d812e635fb06dac14e',)}
PACKAGE='d3ba35ef7912161430f572eda98a8e765cc0141b12c53f910b5b8c1fd1ad3ce0'
START='9e4bd72184515d5e5f41b43f8a279337e50cdd45466f0eacfc9caaac4308a3dc'
ISSUE='5ce7c9f404f8190d57dc438688a186844dacfbeae2ec62852dc0c8be87d21620'
REL='21d9421f27b93f91490c44e5c97b43494e18cc04e74000336e368fdceb659c27'
def validate_close(z):
    need(z['start']==START and z['status']=='ADMIN_CLOSED' and z['scientific_release'] is False)
    x=z['exception']
    need(x['production_only'] is True and x['science07']=='NOT_ACCEPTED' and x['common']=='UNRESOLVED')
    need(x['closed']==ORIG['07'][-1] and x['C_exit']==1 and x['C_end']=='UNKNOWN')
    arms=z['arms']
    need(set(arms)=={'formal','certificate'})
    for role,a in arms.items():
        need(a['counts']==[32,584] and digest(a['runtime_end']))
        need(set(a['pins'])=={'RUN_IDENTITY.json','HEADER.json','LEDGER.jsonl','READBACK.json'})
        need(all(digest(h) for h in a['pins'].values()))
        p,q=a['stages']
        need(p['pid']!=q['pid'] and q['pins']==a['pins'] and p['pins']=={k:h for k,h in a['pins'].items() if k!='READBACK.json'})
        for e,phase in [(p,'produce'),(q,'original_readback')]:
            need(e['stage']==role+'_'+phase and type(e['rc']) is int and e['rc']==0 and e['runtime_end']==a['runtime_end'])
    need(arms['formal']['runtime_end']==arms['certificate']['runtime_end'])
    need(sha(enc(arms['formal']))=='53e242dca09fe23657699842b9a25ad8348cbde0046a1d91a7269b5eb0d25e35')


