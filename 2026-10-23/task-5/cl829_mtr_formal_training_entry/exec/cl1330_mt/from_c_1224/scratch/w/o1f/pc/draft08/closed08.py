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
HOME=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/o1f/h')
RUN='MT139-CL1311-08-a01'
NEXT=HOME/RUN
PRIOR=HOME/'MT139-CL1311-07-a01'
BASE=HOME/(PRIOR.name+'.CL1330_08')
ORIG={'07':('a7a53257855dbf96ac8878e8e170b64568df0bce2ead9fbe721386676c931000',)}
PACKAGE='63c7d69169bf400906deab7f6cfc0b5fdfbd43fea98581f9a931d4e50b26edb4'
START='45fe04d1217ce6259d0ed3892ad10d44ade6306a8a110b6131fc042802f63e47'
ISSUE='e16e5fc7b2b71b3e7f92a9556ad26f1e5830e020405f69888f3655f886b72c93'
REL='337668f2c1ee80a41a954384ce9944534aba8745bd9315ae02b37708db02857f'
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
    need(sha(enc(arms['formal']))=='1f0d3a5f697cfecf2f30dd816c7bb82b63ed5ebf4508bd910b1c0684aef2db50')


