"""Check the *original wrapper's* separate return, status line and exact stdout bytes.
Pure function only. No CLI and no filesystem calls.
"""
import hashlib
import json
import re
from datetime import datetime

KEYS=['20261006','20261007','20261008']
GOOD='HISTORICAL_ACK_MATCH'

def need(condition):
    if not condition:
        raise ValueError('NO_ACCEPTANCE')

def pairs(p):
    need(len(p)==len(dict(p)))
    return dict(p)

def digest(x):
    return hashlib.sha256(x).hexdigest()

def status(b):
    need(type(b) is bytes and 0<len(b)<512)
    result=json.loads(b.decode('ascii'),object_pairs_hook=pairs)
    need(type(result) is dict and list(result)==KEYS)
    need(b==json.dumps(result,sort_keys=True).encode('ascii')+b'\n')
    stopped=False
    for value in result.values():
        if stopped:
            need(value=='NOT_CHECKED')
        elif value!=GOOD:
            need(value in ('NOT_VERIFIED','MISSING'))
            stopped=True
    return result,stopped

def receipt(local_rc,transcript,err,host,n,request_pin,meta,out,errors):
    need(type(local_rc) is int and local_rc==0 and not err and not errors)
    need(type(n) is int and n>0 and type(request_pin) is str and re.fullmatch('[a-f0-9]{64}',request_pin))
    need(0<len(meta)<=4096 and 0<len(transcript)<=2048)
    m=json.loads(meta.decode(),object_pairs_hook=pairs)
    need(type(m) is dict and set(m)=={'n','host','start','end','request_sha256','rc','stdout_sha256','stderr_sha256'})
    need(type(m['n']) is int and m['n']==n and m['host']==host)
    need(m['request_sha256']==request_pin and m['stdout_sha256']==digest(out) and m['stderr_sha256']==digest(errors))
    a,b=[datetime.fromisoformat(m[k]) for k in ('start','end')]
    need(a.tzinfo and b.tzinfo and b>=a)
    rc=m['rc']
    need(type(rc) is int and rc in (0,70))
    suffix=('\n[ssh_log] #%d host=%s rc=%d\n'%(n,host,rc)).encode('ascii')
    need(transcript.replace(b'\r\n',b'\n')==out+suffix)
    z,stopped=status(out)
    need(stopped==(rc!=0))
    return {'n':n,'local_rc':local_rc,'original_rc':rc,'seeds':z,'accepted':rc==0}
