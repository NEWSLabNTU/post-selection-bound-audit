"""PC synthetic protocol test. No arrival root or SSH access."""
from pathlib import Path
import json,sys
import numpy as np
import arrival_core as a

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[0]/'cl1084_g/candidate'))
import ledger
F=HERE.parent/'cl1152_pc/dense/records/synthetic01'
native=F/'windows.jsonl'
history=F/'k31_a.jsonl'
roster=ledger.roster(native,F/'cache.jsonl')
lines=(HERE.parent/'cl1084_g/records/BASIS_RAW.txt').read_text('utf-8-sig').splitlines()
claims=(HERE.parent/'cl1084_g/INPUTS_E7_DENSE_r3.md').read_text('utf-8-sig').split('claims\n')[-1].splitlines()
for ix,seed in enumerate(a.PINS):
    checkpoint=lines[8+3*ix].split()[2]
    r=next(l for l in claims if l.startswith(f'C{6+ix:02d} | sha |')).split()[-1]
    db=next(l for l in claims if l.startswith(f'C{16+ix:02d} | line |')).split('"')[-2]
    a.report(f'pinned PC binding {seed}',list(a.PINS[seed]),[r,db,checkpoint])
a.report('width',a.DT.itemsize,2933)
rows=a.menu_join(native,history,ledger.digest(native),ledger.digest(history),(4,64,93,64))
pins={}
for seed in a.PINS:
    receipt=F/(str(seed)+'.json')
    meta=json.loads(receipt.read_bytes())
    dbname=F/(str(seed)+'.sqlite')
    pins[seed]=(ledger.digest(receipt),ledger.digest(dbname),meta['checkpoint_sha256'])
    a.identity(seed,(meta['seed'],meta['prediction_sha256'],meta['checkpoint_sha256']),pins)
    db,info,n=ledger.open_db(dbname,receipt,pins[seed][0],native,'densetnt',seed,True)
    path=F/(str(seed)+'.bin')
    pair=(path.stat().st_size,ledger.digest(path))
    a.payload(*pair,pair,pair)
    a.layout(pair[0],225)
    pos=0
    with path.open('rb') as f:
        for row in rows:
            raw=f.read(row['actions']*a.WIDTH)
            x=a.decode(raw,row,pos)
            m=roster[row['window_id']]
            expected=[(pos+i,label,used,o,v) for i,(_,label,used,o,v) in enumerate(ledger.physical(m))]
            a.check(list(a.keys(x,row,pos))==expected,'independent physical reconstruction')
            base=list(ledger.window(db,info,m))
            a.check(len(x)==len(base),'comparison length')
            for i,(_,xy,s,top) in enumerate(base):
                a.check(x[i]['xy'].tobytes()==xy.tobytes() and x[i]['scores'].tobytes()==s.tobytes()
                       and x[i]['top']==top,'SQLite reference')
            if pos==0 and seed==20261007:
                a.negatives(raw,row,0,pair,(20261006,pins[20261006][1],pins[20261006][2]),pins,rows=225)
                a.negative('A4 nonfinite',lambda:a.decode(raw[:5]+np.float64(np.nan).tobytes()+raw[13:],row,0),'A4 finite')
                a.negative('A5 weight',lambda:a.identity(seed,(seed,pins[seed][1],pins[20261006][2]),pins),'A5 checkpoint')
                a.negative('A5 source',lambda:a.identity(seed,(seed,pins[20261006][1],pins[seed][2]),pins),'A5 source')
            pos+=len(x)
        a.check(not f.read(1),'trailing input')
    db.close()
    a.report(f'SQLite reference rows {seed}',pos,n)
a.negative('A2 physical truncation',lambda:a.layout((F/'short.bin').stat().st_size,225),'A2 size')
print('PASS PC SYNTHETIC. No arrival assertion.')
