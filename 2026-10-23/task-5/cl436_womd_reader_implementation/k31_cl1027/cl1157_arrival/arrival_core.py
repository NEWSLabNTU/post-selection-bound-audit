"""CL1157. File-format independent checks for DenseTNT derived arrivals.
Read only predictions and the historical roster. Never compute an outcome.
"""
import json
from hashlib import sha256
import numpy as np

NROWS, WIDTH = 3299254, 2933
COUNTS = (5858,148468,2996460,148468)
DT = np.dtype([('ordinal','<u4'), ('top','u1'), ('xy','<f8',(6,30,2)), ('scores','<f8',6)],align=False)
HISTORY_SHA = '74e266244df5e42b5fa10d1b4eca13f2cda39b37f23d7682f9bb2ae2a9609855'
NATIVE_SHA = '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
# CL1084 INPUTS_E7_DENSE_r3 C06-08, C16-18 and BASIS_RAW lines 9/12/15.
# SHA-256 of receipt, source SQLite, checkpoint.
PINS = {
20261006:('431aca2358d1e7c40bbf2a75e09708495854b0070109ce17b72d9c2bd76ac516',
          'c28be9c0ce3b030803e20df78c6ee60798a295bfacbd474d8e2e9a3db423365c',
          '3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce'),
20261007:('a3034e32c9c2bc92cbe66dff6c60f97870933d4d62dff0228de23d1907ce8aa5',
          'a11df3c004a45436ba30865ada35413cbe11c6093ec79682e50a6827457c7ade',
          '9835d5fcee321f277b0b3d1989c724b3bb51f1bb28b5fc961be7edc52178a156'),
20261008:('7184f55a888f519130af615fc88fd8de041e31533948fe82ab560eb29c40a1dd',
          'bc85b9a331288bc4614478c926fbe01c136061689629c15e15624147cc28f82b',
          '205d819a7d18e8fcd91ff32821af4c37b4dac5b77dd66573f994086072293d0d')
}

class Reject(ValueError): pass

def check(ok, code):
    if not ok:
        raise Reject(code)

def sha(b):
    return sha256(b).hexdigest()

def report(code, observed, expected):
    print(json.dumps(dict(test=code,observed=observed,expected=expected),sort_keys=True),flush=True)
    check(observed==expected,code)

def negative(case,fn,reason):
    try:
        fn()
    except Reject as e:
        got=str(e)
    else:
        got='accepted'
    report('negative '+case,got,reason)

def payload(written_bytes, digest, landed, manifest):
    check((written_bytes,digest)==landed,'A1 landed')
    check((written_bytes,digest)==manifest,'A1 manifest')

def layout(length, rows=NROWS):
    check(DT.itemsize==WIDTH and [DT.fields[k][1] for k in DT.names]==[0,4,5,2885],'A2 layout')
    check(length==rows*WIDTH,'A2 size')

def identity(seed, fields, pins=PINS):
    actual,source,weight=fields
    check(seed in pins and seed==actual,'A5 seed')
    check(source==pins[seed][1],'A5 source')
    check(weight==pins[seed][2],'A5 checkpoint')

def menu_join(native,history,npin=NATIVE_SHA,hpin=HISTORY_SHA,counts=COUNTS):
    records={}
    raw=native.read_bytes()
    report('A3 native sha',sha(raw),npin)
    total=[0,0,0,0]
    for line in raw.splitlines():
        row=json.loads(line)
        sid=row['window_id']
        r,c=row['roster'],row['outside']
        n,l=len(r)-1,len(c)
        check(sid==row['scenario_id'] and sid not in records,'A3 duplicate window')
        check(row['anchor']==20 and 0<=n<=31 and (not l or n==31) and
              r[0]==row['sdc_id'] and len(set(r+c))==n+l+1 and
              row['actions']==1+2*n+n*l,'A3 roster')
        records[sid]=row
        total=[u+v for u,v in zip(total,(1,n,n*l,n))]
    report('A3 menu S0 D R O',total,list(counts))
    h=sha256()
    seen=set()
    with history.open('rb') as f:
        for line in f:
            h.update(line)
            x=json.loads(line)
            sid=x['id']
            check(sid not in seen and sid in records,'A3 history extra or duplicate')
            seen.add(sid)
            row=records[sid]
            r,c=row['roster'],row['outside']
            check((x['history']['slot_ids'],x['history']['cand_ids'])==(r,c),'A3 historical order')
            check((x['N'],x['L'],x['eligible_context'])==(len(r)-1+len(c),len(c),bool(c)),'A3 historical counts')
    check(seen==set(records),'A3 missing history')
    report('A3 history sha',h.hexdigest(),hpin)
    report('A3 joined',len(seen),counts[0])
    return list(records.values())

def action(row,j):
    """Invert the local ordinal. O includes the last occupied slot."""
    r,c=row['roster'],row['outside']
    n,l=len(r)-1,len(c)
    if j==0:
        return 'S0',r,None,None
    j-=1
    if j<n:
        i=j+1
        return f'D:{i}',r[:i]+r[i+1:],r[i],None
    j-=n
    if j<n*l:
        q,k=divmod(j,l)
        i=q+1
        return f'R:{i}:{k}',r[:i]+r[i+1:]+[c[k]],r[i],c[k]
    i=j-n*l+1
    check(1<=i<=n,'A3 ordinal range')
    return f'O:{i}',r[:i]+r[i+1:]+[r[i]],r[i],r[i]

def decode(raw,row,first):
    count=row['actions']
    layout(len(raw),count)
    x=np.frombuffer(raw,DT)
    check(np.array_equal(x['ordinal'],np.arange(first,first+count,dtype='<u4')),'A3 ordinal')
    check(np.isfinite(x['xy']).all() and np.isfinite(x['scores']).all(),'A4 finite')
    # Native scores are full-grid log scores selected by NMS. No sum constraint.
    check(np.array_equal(np.argmax(x['scores'],axis=1),x['top']),'A4 first maximum')
    return x

def keys(x,row,first):
    labels=set()
    for ordinal in x['ordinal'].tolist():
        label,used,old,new=action(row,ordinal-first)
        check(label not in labels,'A3 duplicate action')
        labels.add(label)
        yield ordinal,label,used,old,new
    check(len(labels)==row['actions'],'A3 coverage')

def negatives(first_block,row,first,manifest_pair,other_fields,pins=PINS,seed=20261007,rows=NROWS):
    length,pin=manifest_pair
    bad=('1' if pin[0]=='0' else '0')+pin[1:]
    negative('A1 change manifest nibble',lambda:payload(length,pin,manifest_pair,(length,bad)),'A1 manifest')
    negative('A2 remove final row',lambda:layout(length-WIDTH,rows),'A2 size')
    check(row['actions']>=2,'fixture needs two rows')
    b=first_block
    swapped=b[WIDTH:WIDTH*2]+b[:WIDTH]+b[WIDTH*2:]
    negative('A3 exchange first pair',lambda:decode(swapped,row,first),'A3 ordinal')
    wrong=b[:4]+bytes([(b[4]+1)%6])+b[5:]
    negative('A4 change winner',lambda:decode(wrong,row,first),'A4 first maximum')
    negative('A5 wrong seed sidecar',lambda:identity(seed,other_fields,pins),'A5 seed')
