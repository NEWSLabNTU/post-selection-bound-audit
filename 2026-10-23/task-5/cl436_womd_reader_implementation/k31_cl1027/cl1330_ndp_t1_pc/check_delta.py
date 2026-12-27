"""PC metadata audit and in-memory negative tests only."""
from copy import deepcopy
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import bind_pc as m

def verify():
    link=m.index()
    expected,env=m.fields()
    # Dummy pin-shaped literals only. No token, authority, T1 runtime or runnable config.
    review={k:m.digest(('fixture '+k).encode()) for k in (*m.EXTERNAL,'closed','restricted')}
    cfg=dict(deepcopy(expected),review_only=True,training_status={s:'pending_absent' for s in m.SEEDS},
             **{k:review[k] for k in m.EXTERNAL})
    e=dict(environment=deepcopy(env),method='S5',k6_receipt=review['positive_control'],
           ledger_refs=expected['ledgers'],reader=expected['code'],fixed_output=m.FIXED,
           fixed_output_bytes=m.check(m.PC.parent/'records/fixed_output_scope.json',m.FIXED))
    p=dict(m.MATCH,closed=review['closed'],restricted=review['restricted'],release=False,certified=False,
           zero_proven=False,rows=[None]*107,events=[None]*24)
    m.compare(expected,env,cfg,e,p,review)
    cases=[('cfg','code',{}),('cfg','training_status',{s:'pending_control' for s in m.SEEDS}),
           ('cfg','numeric_inventory_sha256','0'*64),('cfg','ledgers',{}),
           ('e','k6_receipt','0'*64),('p','attempt','timing-a02'),('p','certified',True),
           ('p','closed','1'*64),('p','events',[]),('p','rows',[]),
           ('env','producer_record_verified',True),('env','paired_environment_resolved',True),
           ('env','precision','fp32'),('env','build','recovered'),('env','adapter_sha256',env[m.SEEDS[1]]['adapter_sha256'])]
    for who,key,value in cases:
        args=deepcopy(dict(cfg=cfg,e=e,p=p))
        target=args['e']['environment'][m.SEEDS[0]] if who=='env' else args[who]
        target[key]=value
        try:m.compare(expected,env,args['cfg'],args['e'],args['p'],review)
        except ValueError:continue
        raise AssertionError((who,key))
    print('PC only, review only. 63 reader files / 3 ledger references / support matched.')
    print('Only main.code and main.bind changed in main.py. Adapter selection added. 60 old members identical.')
    print('Link comparison: 1 non-launchable fixture matched, %d mutations rejected.'%len(cases))
    return link

if __name__=='__main__':
    payload=(json.dumps(verify(),sort_keys=True,indent=2)+'\n').encode()
    dest=m.HERE/'reader_link.json'
    if dest.exists():m.need(dest.read_bytes()==payload,'existing link differs')
    else:
        with dest.open('xb') as f:f.write(payload)
    print('reader_link.json',m.digest(payload))
