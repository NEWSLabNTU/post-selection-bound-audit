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
HOME=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c1/h')
RUN='MT139-CL1311-08-a01'
NEXT=HOME/RUN
PRIOR=HOME/'MT139-CL1311-07-a01'
BASE=HOME/(PRIOR.name+'.CL1330_08')
ORIG={'07':('083147e68d9d3888a673b0b8c1fd55d7489cdfba5731335084618a794d7038aa',)}
PACKAGE='346e6d46d680df209339d782554491db1d0f7d59b4fa93d14e44bb7b83dce94f'
START='975094084c0d513c6724ff3346ecbba0a88d08c89dab6ac9fc5aef47350fbaf5'
ISSUE='ff4e8ece7a245822cdf95e2cae5d1cc9292231ad1d5170938316df7f8ae1cb83'
REL='9bd1397ad71dc724d6b06681def95f1c928afda59463f978b378b764b3981769'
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
    need(sha(enc(arms['formal']))=='6906eb97568cf08df9d45b2297cf13e35cf5265cb37c9a9b2cb80c5e7cc6019a')


