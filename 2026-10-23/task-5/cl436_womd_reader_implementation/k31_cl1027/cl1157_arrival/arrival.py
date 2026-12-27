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
