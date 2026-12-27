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
HOME=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c7/h')
RUN='MT139-CL1311-08-a01'
NEXT=HOME/RUN
PRIOR=HOME/'MT139-CL1311-07-a01'
BASE=HOME/(PRIOR.name+'.CL1330_08')
ORIG={'07':('ae50f3be2d2859b95ccb1fb5e911810c4a6c6252d9672ae4e2af0da35a29d871',)}
PACKAGE='006b46f543d1688c095ebf06f08e08f25ff3cd9ca6ebcbfb8186dbb34a0a128b'
START='91c82ebd027a2b5fc3f3cf7ecd5898677e5d91f147fd778a2d7f87b409cebc53'
ISSUE='03c2b9b497125a1d35199634e02611c4b4e2b28fc57c1d19bfcbae33a6ae0cdd'
REL='ca7737fb743f2313757d424f984877afba55d478c5d7bf4a69d6f1d028a71636'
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
    need(sha(enc(arms['formal']))=='1fd57e482f8dfe93f0a6e056aa65a44b3b1e03f033831f5e20beeb6a0567fa0d')


