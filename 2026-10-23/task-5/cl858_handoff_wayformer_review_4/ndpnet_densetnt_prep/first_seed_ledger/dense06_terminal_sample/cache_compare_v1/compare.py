"""Closed-ledger readback for the user-authorized four-action comparison."""
from pathlib import Path
import hashlib,json,sqlite3,struct

ROOT=Path(__file__).parent
W=ROOT.parent.parent
KEYS=['S0','D:1','R:1:0','O:1']
CHECKPOINT='3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce'

def read(directory):
    path=directory/'predictions.sqlite'
    db=sqlite3.connect(path.as_uri()+'?mode=ro',uri=True)
    try:
        rows=db.execute('SELECT action,model,seed,checkpoint_sha256,window_id,sdc_id,anchor,consumed_ids,outgoing,incoming,top_index,xy60,scores FROM predictions').fetchall()
        metadata={k:json.loads(v) for k,v in db.execute('SELECT key,value FROM metadata')}
    finally:db.close()
    assert len(rows)==4 and set(x[0] for x in rows)==set(KEYS)
    bykey={x[0]:x for x in rows}
    for x in rows:
        assert x[1:7]==('densetnt',20261006,CHECKPOINT,'637f20cafde22ff8',2406,20)
        assert len(x[11])==6*60*2*8 and len(x[12])==6*8
        scores=struct.unpack('<6d',x[12]);assert x[10]==max(range(6),key=lambda i:scores[i])
    assert metadata['checkpoint_sha256']==CHECKPOINT
    return bykey,metadata

old,oldmeta=read(ROOT/'old_output')
cached,cachemeta=read(ROOT/'cached_output')
accepted,_=read(W/'sample_densetnt_20261006_terminal_r2')
ot=json.loads((ROOT/'old_output/input_trace.json').read_text())
ct=json.loads((ROOT/'cached_output/input_trace.json').read_text())
assert ot==ct and [x['action'] for x in ot]==KEYS
index=next(json.loads(x) for x in (W/'native_v1/windows.jsonl').read_text().splitlines() if json.loads(x)['window_id']=='637f20cafde22ff8')
base=index['roster']; outside=index['outside']
physical={'S0':(base,None,None),'D:1':(base[:1]+base[2:],base[1],None),
          'R:1:0':(base[:1]+base[2:]+[outside[0]],base[1],outside[0]),
          'O:1':(base[:1]+base[2:]+[base[1]],base[1],base[1])}
result=[]
for key in KEYS:
    a,b=old[key],cached[key]
    assert a==b and a==accepted[key]
    ids,outgoing,incoming=physical[key]
    assert json.loads(a[7])==ids and a[8:10]==(outgoing,incoming)
    assert next(x for x in ct if x['action']==key)['consumed']==ids
    result.append(dict(action=key,consumed_ids=ids,outgoing=outgoing,incoming=incoming,top_index=a[10],scores=struct.unpack('<6d',a[12]),xy_sha256=hashlib.sha256(a[11]).hexdigest(),scores_sha256=hashlib.sha256(a[12]).hexdigest(),all_row_fields_equal=True,accepted_r2_equal=True))
report=dict(result='PASS',window_id=index['window_id'],sdc_id=2406,checkpoint_sha256=CHECKPOINT,rows=result,all_input_traces_equal=True,
            old_timing=json.loads((ROOT/'old_output/timing.json').read_text()),cached_timing=json.loads((ROOT/'cached_output/timing.json').read_text()),
            run=json.loads((ROOT/'run_receipt.json').read_text()),files={})
for label in ['old_output','cached_output']:
    p=ROOT/label/'predictions.sqlite';report['files'][label]=dict(path=str(p),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
(ROOT/'comparison.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report))
