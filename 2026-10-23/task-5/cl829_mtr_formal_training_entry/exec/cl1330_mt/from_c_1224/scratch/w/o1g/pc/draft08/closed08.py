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
HOME=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/o1g/h')
RUN='MT139-CL1311-08-a01'
NEXT=HOME/RUN
PRIOR=HOME/'MT139-CL1311-07-a01'
BASE=HOME/(PRIOR.name+'.CL1330_08')
ORIG={'07':('c9818deb642e83a7d48eaec0aa8bd894ee7ad1ca530d22a4ac562391cd6a8560',)}
PACKAGE='cff7e1298654982862ba6c56b01d195fd0b9837976d990688d902120bf090cc0'
START='b79641b0f171eab8443f315e75bf85c0aea05f03b9b1de7dd039ef960f4c27f2'
ISSUE='1ea1c6e9bee2b8f638fe2cf18f17aba515e1203058f3fbdb84f86099bd4f2376'
REL='148e2aa2631f285e805992365d9342268d41a0f006572ad8b07fd059a3ed1f42'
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
    need(sha(enc(arms['formal']))=='0c030789eef5d620a9a2a533f97876e547811e246c2bedc18dd35a83de5581d2')


