import hashlib,json
from pathlib import Path
from shared_actions import actions
w=Path(__file__).parent
stage={r['scenario_id']:r for r in map(json.loads,(w/'indexes/stage0/windows.jsonl').read_text().splitlines())}
retained=[json.loads(x) for x in (w/'indexes/cache/WINDOWS.jsonl').read_text().splitlines()]
count=0;outside=has=logical=0
for ref in retained:
    r=stage[ref['window_id']];ranked=[int(t['track_id']) for t in r['context']+r['outside']]
    row=dict(roster=[int(r['sdc_id'])]+ranked[:31],outside=ranked[31:]);n=len(row['roster'])-1;L=len(row['outside']);outside+=L;has+=bool(L);local=0
    for key,ids,outgoing,incoming in actions(row):
        assert ids[0]==int(r['sdc_id']) and len(set(ids))==len(ids)
        if key=='S0':expected=row['roster']
        else:
            parts=key.split(':');slot=int(parts[1]);surv=[x for i,x in enumerate(row['roster']) if i!=slot]
            expected=surv+([row['outside'][int(parts[2])]] if parts[0]=='R' else [row['roster'][slot]] if parts[0]=='O' else [])
        assert ids==expected
        local+=1;logical+=5760+48+len(json.dumps(ids).encode())+len(key)+len(ref['window_id'])+64+len('densetnt')+40
    assert local==1+2*n+n*L;count+=local
# Explicit single-field negative, plus last-slot identity order control and no-outside case.
r=dict(roster=[1,2,3],outside=[4]);a=list(actions(r));assert list(actions(dict(roster=[1],outside=[])))==[('S0',[1],None,None)]
assert a[-1][1]==r['roster']
try:
    assert [1,9,3]==a[0][1]
except AssertionError:negative=True
else:negative=False
assert negative
result=dict(windows=len(retained),actions=count,with_outside=has,without_outside=len(retained)-has,outside_ids=outside,logical_prediction_bytes=logical,conservative_allocation_bytes=count*12288,negative_single_id_rejected=negative,last_slot_identity=True,zero_neighbour_window=True,script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
(w/'records/action_checks.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))
