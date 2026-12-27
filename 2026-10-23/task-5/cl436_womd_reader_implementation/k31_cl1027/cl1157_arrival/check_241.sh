nvidia-smi --query-gpu=index --format=csv,noheader
set -euo pipefail
umask 077
export CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
date -Is
root=/home/thsxw/womd_recv_v1
f=$root/densetnt/LANDED_CL1156.json
test -f "$f" && test "$(realpath -e "$f")" = "$f" || exit 2
nice -n 19 sha256sum -c <<< "10abe84c8837c1d7c967e6b63e3839b195174c85f1b4372cd567b8af2ea38006  $f"
test "$(realpath -m "$root/reader_check")" = "$root/reader_check"
df -B1 "$root"
mkdir -p "$root/reader_check"
cd "$root/reader_check"
mkdir cl1157_run01
cd cl1157_run01
export TMPDIR="$PWD"
mkdir records
set -C
cat >arrival_core.py <<'CORE'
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
CORE
cat >arrival.py <<'RECEIVER'
"""CL1157 receiver, one CPU process per seed, no model, provider or targets."""
from time import perf_counter
START=perf_counter()
import os,sys,resource,json
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import arrival_core as a
from arrival_core import check,report
ROOT=Path('/home/thsxw/womd_recv_v1/densetnt')
H=Path('/mnt/evo/thsxw/cl1137_reader_real_inputs')
PIN='10abe84c8837c1d7c967e6b63e3839b195174c85f1b4372cd567b8af2ea38006'

def at(p):
    check(p.resolve(strict=True)==p and p.is_file(),'unexpected input path')
    return p

def side(marker,seed,suffix):
    name=f'densetnt_{seed}_{suffix}'
    b=at(ROOT/name).read_bytes()
    report('A1 '+name,dict(bytes=len(b),sha256=a.sha(b)),marker['lists'][str(seed)][name])
    return b

def fields(m):
    return m['seed'],m['source']['sha256'],m['source']['checkpoint_sha256']

def verify(seed):
    report('nice',os.nice(0),19)
    marker_raw=at(ROOT/'LANDED_CL1156.json').read_bytes()
    report('A1 marker sha',a.sha(marker_raw),PIN)
    g=json.loads(marker_raw)
    mb=side(g,seed,'manifest.json')
    m=json.loads(mb)
    s=m['source']
    r=side(g,seed,'source_receipt.json')
    rec=json.loads(r)
    v=json.loads(side(g,seed,'verify.json'))
    wb=side(g,seed,'windows.jsonl')
    index=[json.loads(line) for line in wb.splitlines()]
    name=f'densetnt_{seed}_first30.bin'
    report('A5 seed, receipt, source, checkpoint',[m['seed'],a.sha(r),*fields(m)[1:]],[seed,*a.PINS[seed]])
    a.identity(seed,fields(m))
    a.identity(seed,(rec['seed'],rec['prediction_sha256'],rec['checkpoint_sha256']))
    a.identity(seed,(s['metadata']['seed'],v['source_sha256_after'],s['metadata']['checkpoint_sha256']))
    report('A5 model, seed, source binding',
           [m['model'],rec['model'],s['metadata']['model'],v['seed'],s['receipt_sha256'],rec['sqlite_bytes'],v['differences']],
           ['densetnt']*3+[seed,a.PINS[seed][0],s['bytes'],0])
    report('A3 window provenance',[m['window_table_sha256'],rec['action_table_sha256'],s['metadata']['action_table_sha256']],
           [a.NATIVE_SHA]*3)
    report('A3 windows list',m['windows_index'],dict(file=f'densetnt_{seed}_windows.jsonl',sha256=a.sha(wb)))
    report('A2 layout',[g['rows_per_seed'],g['row_bytes'],m['rows'],m['row_bytes'],m['windows'],len(index),a.DT.itemsize],
           [a.NROWS,a.WIDTH,a.NROWS,a.WIDTH,a.COUNTS[0],a.COUNTS[0],a.WIDTH])
    landing=g['data'][str(seed)][name]
    landed=(landing['bytes'],landing['sha256'])
    manifest=(m['bytes'],m['stream_sha256'])
    report('A1 name, sidecar stream pair',[m['file'],*manifest,v['file_bytes'],v['file_sha256']],[name,*landed,*landed])
    with at(ROOT/name).open('rb') as f:
        size=os.fstat(f.fileno()).st_size
        a.layout(size)
        h=sha256()
        start=perf_counter()
        for chunk in iter(lambda:f.read(4194304),b''):
            h.update(chunk)
        pair=(f.tell(),h.hexdigest())
        report('A1 measured size and SHA vs landed and manifest',pair,landed)
        a.payload(*pair,landed,manifest)
        print('A1 stream wall seconds',round(perf_counter()-start,4))
        f.seek(0)
        roster=a.menu_join(at(H/'inputs/windows.jsonl'),at(H/'k31_a.jsonl'))
        first=0
        sample=None
        for i,(row,w) in enumerate(zip(roster,index,strict=True)):
            n=row['actions']
            check((w['window_id'],w['start'],w['rows'])==(row['window_id'],first,n),f'A3 window span {i}')
            b=f.read(n*a.WIDTH)
            x=a.decode(b,row,first)
            keys=sha256()
            prefix=[row['window_id'],row['sdc_id'],row['anchor']]
            for _,label,used,old,new in a.keys(x,row,first):
                keys.update((json.dumps(prefix+[label,used,old,new],separators=(',',':'),ensure_ascii=False)+'\n').encode('utf8'))
            if w['key_sha256']!=keys.hexdigest():
                report(f'A3 key sha window {i}',keys.hexdigest(),w['key_sha256'])
            check(w['bytes_sha256']==a.sha(b),f'A3 payload slice {i}')
            if sample is None and seed==20261007 and n>=2:
                sample=b,row,first
            first+=len(x)
        report('A2 rows, bytes, EOF',[first,f.tell(),len(f.read(1))],[a.NROWS,a.NROWS*a.WIDTH,0])
        report('A3 spans, key hashes, byte slices, actions',[i+1,i+1,i+1,first],[a.COUNTS[0]]*3+[a.NROWS])
        report('A4 finite XY, finite native scores, first maxima',[first]*3,[a.NROWS]*3)
    if seed==20261007:
        other=json.loads(side(g,20261006,'manifest.json'))
        a.negatives(*sample,manifest,fields(other))
    print('PASS A-1 A-2 A-3 A-4 A-5',seed)

if __name__=='__main__':
    seed=int(sys.argv[1])
    check(seed in a.PINS,'seed argument')
    print('BEGIN',seed,datetime.now().astimezone().isoformat(),sys.version.split()[0],a.np.__version__)
    try:
        verify(seed)
    finally:
        print('TIMING',seed,'wall_s',round(perf_counter()-START,4),'peak_KiB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              'end',datetime.now().astimezone().isoformat())
RECEIVER
nice -n 19 sha256sum -c <<'PINS'
a61d930f9d0c9e8624a037a6211c03de446c53e147e7ee8232a5eaa2c132b80a  arrival_core.py
29fe66db0a89cf44a31d2bb3bb7087e0efab7409f0c65906c02d5550ba76d79c  arrival.py
PINS
for seed in 20261006 20261007 20261008; do
    nice -n 19 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -u arrival.py "$seed" 2>&1 | nice -n 19 tee "records/$seed.txt"
    echo "SEED_RC $seed 0"
done
nice -n 19 sha256sum -c <<'PINS'
a61d930f9d0c9e8624a037a6211c03de446c53e147e7ee8232a5eaa2c132b80a  arrival_core.py
29fe66db0a89cf44a31d2bb3bb7087e0efab7409f0c65906c02d5550ba76d79c  arrival.py
PINS
nice -n 19 sha256sum records/20261006.txt records/20261007.txt records/20261008.txt
date -Is
