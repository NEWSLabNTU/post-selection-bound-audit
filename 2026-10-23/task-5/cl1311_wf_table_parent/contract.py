"""Shared administrative checks. Trust originates in the PC operator's verified external inputs."""
import datetime as dt
import hashlib
import json
import os
import re
from pathlib import Path

RUN = 'WF-TABLE-CL1308-a01'
WF = 'WF-T-CL1307-a01'
OPERATOR = '01a27483-73bf-7a93-9cc9-e91ebdeb2a23'
ROOT = Path('/tmp3/thsxw_wf/womd_v1')
ENTRY = ROOT / 'wft_tables_cl1308_entry'
CONTROL = ROOT / 'wft_tables_cl1308_control_a01'
OUTPUT = ROOT / 'wft_tables_cl1308_a01'
RECORDS = ROOT / 'wft_cl1306_a01/RECORDS.npz'
PY = '/home/thsxw/cl464/venv310/bin/python'
EXE = '03bb5d246e83c44204ef38044b062fdc46c2835881874e763c44c48b4304c490'
MODULE = 'b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca'
ADDENDUM = '73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff'
REVIEW = '196c1202706d798a740864243a2065cd6a474d132b5cb97c8e555abd088be9d1'
REVIEW_RECEIPT = 'ef80b7e02faa00441211a29ea0ff456b1e0beb20d2bfbb89ff0d6c44ef11f3e2'
PACKAGE = 'd6cb8fde29e2955d939801e844f6c80c084c580181f7204f34be3701e340bfbc'
IDENTITY = 'adef77b6931a19193e2e260f8024d814d68a1f92c097a87680c2c988e427f6a9'
INTENT = '1a62529c97b8c84889ca9ae9d21c81bb82b2b9a3c6bafe7ea5aeada721b12547'
MIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
ADMIN = ('terminal.json','administrative.json','public.json')
OUTPUTS = {f'{kind}_{s}.{ext}' for s in (20261006,20261007,20261008)
           for kind,ext in (('C_TRAIN','npz'),('TRAIN_12B','json'))}
EXTERNAL = {'wft_acceptance','scientific_review','owner_freeze','timestamp','push',
            'parent_review','table_permission','runtime_receipt'}

def need(x):
    if not x:raise ValueError('HOLD')

def sha(b):return hashlib.sha256(b).hexdigest()
def wire(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def now():return dt.datetime.now(dt.timezone.utc).isoformat()

def stamp(s):
    t=dt.datetime.fromisoformat(s.replace('Z','+00:00'))
    need(t.utcoffset() is not None)
    return t

def valid(h):
    return isinstance(h,str) and re.fullmatch('[0-9a-f]{64}',h) is not None and len(set(h))>1

def once(path,raw):
    fd=os.open(path,os.O_CREAT|os.O_EXCL|os.O_WRONLY|getattr(os,'O_NOFOLLOW',0),0o600)
    with os.fdopen(fd,'wb') as f:
        need(f.write(raw)==len(raw))
        f.flush()
        os.fsync(fd)
    if os.name=='posix':
        d=os.open(path.parent,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
        try:os.fsync(d)
        finally:os.close(d)

def closure(raw):
    need(set(raw)==set(ADMIN))
    t,a,p=[json.loads(raw[k]) for k in ADMIN]
    need(t['administrative']==sha(raw[ADMIN[1]]) and t['public']==sha(raw[ADMIN[2]]))
    need(t['exit'].split()[:2]==['RAW_EXIT','0'] and len(t['exit'].split())==3)
    need(t['end'].split()[0]=='OUTER_END' and len(t['end'].split())==2)
    intent={k:a[k] for k in ('run','manifest','owner_record','started','host','pid','exe','python','interpreter_sha')}
    need(sha(wire(intent))==INTENT and a['exe']==PY and a['interpreter_sha']==EXE)
    need(a['run']==WF and a['host']=='arm-a100' and a['pid']==989278 and a['readback'] is False)
    need(a['visible']==MIG and 'A100' in a['device'])
    need(set(p)=={'counts','v0','sha256'} and p['sha256']==a['artifact_sha256'])
    need(set(a['identities'])=={'20261006','20261007','20261008'})
    need(stamp(a['started'])<=stamp(a['finished'])<=stamp(t['exit'].split()[2])<=stamp(t['end'].split()[1]))
    return stamp(t['end'].split()[1])

def validate(record,raw,mh):
    ended=closure(raw)
    need(set(record)=={'run','operator','manifest','scope','attempts','source','prior','proof','times',
                       'runtime','state','authority_sha256','ssh_meta','ssh_stdout','pc_sha256','contract_sha256'})
    need(record['run']==RUN and record['operator']==OPERATOR and record['manifest']==mh and valid(mh))
    need(record['scope']==[RECORDS.as_posix(),OUTPUT.as_posix()] and type(record['attempts']) is int and record['attempts']==1)
    need(record['source']=={k:sha(b) for k,b in raw.items()})
    need(record['prior']==dict(module=MODULE,addendum=ADDENDUM,review=REVIEW,receipt=REVIEW_RECEIPT,package=PACKAGE))
    proof=record['proof']
    need(set(proof)==EXTERNAL and all(valid(x) for x in proof.values()))
    times={k:stamp(x) for k,x in record['times'].items()}
    need(set(times)==(EXTERNAL-{'runtime_receipt'})|{'effective'})
    need(ended<=times['wft_acceptance']<=times['owner_freeze']<=times['timestamp']<=times['push'])
    need(times['scientific_review']<=times['owner_freeze'])
    need(max(times['push'],times['table_permission'],times['parent_review'])<=times['effective']<=stamp(now()))
    runtime=record['runtime']
    need(set(runtime)=={'python_sha256','numpy_version','numpy_init_sha256','numpy_core_sha256'})
    need(runtime['python_sha256']==EXE and runtime['numpy_version'].strip())
    need(valid(runtime['numpy_init_sha256']) and valid(runtime['numpy_core_sha256']))
    need(record['state']=='AUTHORIZED_ONCE' and valid(record['authority_sha256']))
    need(valid(record['ssh_meta']) and valid(record['ssh_stdout']))
