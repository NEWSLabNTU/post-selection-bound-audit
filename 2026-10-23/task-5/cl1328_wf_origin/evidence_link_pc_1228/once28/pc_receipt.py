"""After separate authorization, verify *one fresh* original-wrapper receipt in original custody.
No network, signing, attempt allocation, path discovery or logging; callers supply authenticated
request bytes, the separately issued slot and pin, trusted validator, and in-memory receipt.
Never display the private wire. Shell-wrapper exit alone is insufficient.
"""
from datetime import datetime
from hashlib import sha256
import json,re

def want(x):
    if not x:raise ValueError('retain')
def uniq(seq):
    ret={}
    for k,v in seq:
        want(k not in ret)
        ret[k]=v
    return ret
def bad(_):raise ValueError('retain')
def digest(b):return sha256(b).hexdigest()

def inspect_once(issued_number,issued_sha,wrapper_exit,mode,request,meta_bytes,out,err,validate):
    """Input ownership, historical sufficiency and one-use consumption remain with the original issuer."""
    try:
        want(type(issued_number) is int and issued_number>0)
        want(type(issued_sha) is str and re.fullmatch('[0-9a-f]{64}',issued_sha))
        want(type(wrapper_exit) is int and wrapper_exit==0)
        want(mode in ('SUMMARY','IDENTITY'))
        want(all(type(b) is bytes for b in (request,meta_bytes,out,err)))
        want(0<len(meta_bytes)<=8192 and len(out)<=262144 and not err)
        m=json.loads(meta_bytes.decode('utf8'),object_pairs_hook=uniq,parse_constant=bad)
        want(type(m) is dict and set(m)==set('host n start end rc stdout_sha256 stderr_sha256 request_sha256'.split()))
        want(type(m['n']) is int and m['n']==issued_number and m['host']=='10.4.42.241')
        want(m['request_sha256']==issued_sha==digest(request))
        want(m['stdout_sha256']==digest(out) and m['stderr_sha256']==digest(err))
        want(type(m['rc']) is int and m['rc']==0)
        start,end=(datetime.fromisoformat(m[k]) for k in ('start','end'))
        want(start.tzinfo and end.tzinfo and start<=end)
        ob=json.loads(out.decode('ascii'),object_pairs_hook=uniq,parse_constant=bad)
        want(type(ob) is dict and set(ob)=={'mode','rows','downstream_release'})
        want(ob['mode']==mode and ob['downstream_release'] is False)
        want(out==(json.dumps(ob,sort_keys=True,allow_nan=False,separators=(',',':'))+'\n').encode())
        want(validate(ob['rows']) is True)
        # Output stays in the original restricted wrapper receipt. No follow-on grant.
        return 'IDENTITY_STATUS_ONLY' if mode=='IDENTITY' else 'RESTRICTED_WIRE_ONLY'
    except Exception:
        return 'HOLD'
