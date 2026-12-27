"""PC metadata audit and in-memory negative tests only (research 11 successor of cl1330_ndp_t1_pc/check_delta.py).
Version r2 (ndp_t1/r2): runs against r2/bind_pc.py (compact reader identity bda06337...).
Adds: the projection from the real p01 content receipt (receipt_p01.project on the S5 code's own PC output, invented
data), and the owner's required negative: the old package's identity (a01-r3) must be refused, as a whole and field by
field.  Writes reader_link.json beside this file once (refuses to change an existing one)."""
from copy import deepcopy
import json,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import bind_pc as m
sys.path[:0]=[str(m.PORT/'l241'),str(m.CODE)]
import receipt_p01 as R
from site_custody import parse,pack,sha

OLD=dict(attempt='E9-S5-125705-a01-r3',
         context='090e56670d486a7bf8d98038b8dd1d7edae2d1006c3bb623c5b55dd113d186a0',
         package='b6dfe63e19d39df5188bdaae8eda574161beca047d452a36bcf27663c323e604')

def receipt_projection():
    """The p01 content receipt on the S5 code's PC output (invented data; window counts set to the registered ones)."""
    q=parse((m.PORT/'runs/f4/L3/restricted/E9.json').read_bytes())
    q.update(context=R.GRANT,attempt=R.ATTEMPT,package=R.PACKAGE)
    for key,row in q['rows']['@pairs']:
        for a,c in row['retained']['@pairs']:c.update(n=5858,n_eligible=3247)
    blob=pack(q)+b'\n'
    lane=lambda n:dict(rc=0,groups=n,first_group_s=1,estimate_s=2,elapsed_s=3,cpu_s=4,peak_bytes=5,maxrss_kib=6)
    end=dict(attempt=R.ATTEMPT,lanes=dict(A=lane(36),B=lane(36),C=lane(35)),buckets=20,groups=107,
             e9_bytes=len(blob),e9_sha256=sha(blob))
    table=(m.CODE/'retained107/GROUPS_CL1318.tsv').read_bytes()
    return R.project(blob,end,closed_sha=sha(b'PC fixture collection stdout'),group_table=table)

def verify():
    link=m.index()
    expected,env=m.fields()
    real=receipt_projection()
    # Dummy pin-shaped literals only. No token, authority, T1 runtime or runnable config.
    review={k:m.digest(('fixture '+k).encode()) for k in m.EXTERNAL}
    review.update(closed=real['closed'],restricted=real['restricted'])
    cfg=dict(deepcopy(expected),review_only=True,training_status={s:'pending_absent' for s in m.SEEDS},
             **{k:review[k] for k in m.EXTERNAL})
    e=dict(environment=deepcopy(env),method='S5',k6_receipt=review['positive_control'],
           ledger_refs=expected['ledgers'],reader=expected['code'],fixed_output=m.FIXED,
           fixed_output_bytes=m.check(m.PC.parent/'records/fixed_output_scope.json',m.FIXED))
    p=dict(m.MATCH,closed=review['closed'],restricted=review['restricted'],release=False,certified=False,
           zero_proven=False,rows=[None]*107,events=[None]*24)
    m.compare(expected,env,cfg,e,p,review)
    m.compare(expected,env,cfg,e,real,review)
    accepted=['dummy-shaped projection','real receipt_p01 projection']
    cases=[('cfg','code',{}),('cfg','training_status',{s:'pending_control' for s in m.SEEDS}),
           ('cfg','numeric_inventory_sha256','0'*64),('cfg','ledgers',{}),
           ('e','k6_receipt','0'*64),('p','attempt','timing-a02'),('p','certified',True),
           ('p','closed','1'*64),('p','events',[]),('p','rows',[]),
           ('env','producer_record_verified',True),('env','paired_environment_resolved',True),
           ('env','precision','fp32'),('env','build','recovered'),('env','adapter_sha256',env[m.SEEDS[1]]['adapter_sha256'])]
    # Owner's required negative: the old package's identity, field by field and whole, on both projections.
    cases+=[('p',k,v) for k,v in OLD.items()]+[('real',k,v) for k,v in OLD.items()]+[('p',None,OLD),('real',None,OLD)]
    refused=[]
    for who,key,value in cases:
        args=deepcopy(dict(cfg=cfg,e=e,p=p,real=real))
        target=args['e']['environment'][m.SEEDS[0]] if who=='env' else args[who]
        if key is None:target.update(value)
        else:target[key]=value
        proj=args['real'] if who=='real' else args['p']
        try:m.compare(expected,env,args['cfg'],args['e'],proj,review)
        except ValueError:
            refused.append((who,key or 'old identity complete'))
            continue
        raise AssertionError((who,key))
    print('PC only, review only. 65 reader files (p01 package 4ec1182a, reader bda06337 compact) / 3 ledger references / support matched.')
    print('Delta against the first T1 tree: %d changed, %d added, %d identical.'%(len(link['changed']),len(link['added']),link['identical']))
    print('Only main.code and main.bind changed in main.py.')
    print('Accepted:',', '.join(accepted))
    print('Refused %d of %d mutations:'%(len(refused),len(cases)))
    for r in refused:print('  -',*r)
    return link

if __name__=='__main__':
    payload=(json.dumps(verify(),sort_keys=True,indent=2)+'\n').encode()
    dest=m.HERE/'reader_link.json'
    if dest.exists():m.need(dest.read_bytes()==payload,'existing link differs')
    else:
        with dest.open('xb') as f:f.write(payload)
    print('reader_link.json',m.digest(payload))
    print('RESULT: PASS')
