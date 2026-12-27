"""Delta only: metadata replay of PC synthetic ACKs into local application references."""
import copy, sys, json
from pathlib import Path
from types import SimpleNamespace
P=Path(__file__).resolve().parent
S=P.parent
R=S/'run01'
root=S/'check01/home'
sys.path[:0]=list(map(str,[P,S,S.parent,R/'modules']))
import receive as rx, split as s
ok=rx.require
ok(rx.ref(R/'modules/census.py')['sha256']=='234fa360f038d179edc3db52f9e777ad5d40bfa3bb1b17ebd4fcbd508ed58635','code')
import port241

def test():
    meta=rx.checked(R/'project.json','85e10768a780ff7894901816683f2ec0977f73b16d7db828208dd3c831c254f3')
    status=rx.checked(S/'check01/summary.json','b002838be257fac53da0da35197e896892ab0a6cb9960b29e3c3296ea03ec521')
    p=meta['a']
    for key in ('common','preflight','comparison'):
        original=p[key]
        p[key]=rx.ref(root/Path(original['path']).name)
        ok(p[key]['sha256']==original['sha256'],'project')
    index=rx.checked(root/'cache/INDEX.json',p['cache_sha256'])
    prior=dict(project=p)
    acks={a['stage']:a for a in status['receipts']}
    pins=meta['prefix'].copy()
    tags=s.PHASES[3:6]
    for tag,h in zip(tags,[
        '78b887ddac0e9f7a5b0370ff46b0366af05535e183cd04ab6d018d24145409ca',
        '84b170a5670dc74ad61aa457fe652ec0adbc825815f25aedfa7374cf9254ee25',
        '2b209832e968423e8777ddf8a24b3dbd16777a537b0b49acfa84053352f75a4e']):
        src=rx.checked(R/(tag+'.json'),h)
        prior[tag]=src['remote']
        pins[tag]=src['done']
    permit=dict(phase='apply',truth_join=False,prior=pins,item13_sha256=meta['tag'],
        inventory_sha256=meta['inventory'],transfer_links=dict(project=status['project']['link'],
        **{k:v['link'] for k,v in acks.items()}),transfer_acks=acks,transfer_limit_bytes={k:v['bytes'] for k,v in acks.items()})
    original=copy.deepcopy(prior)
    ctx=SimpleNamespace(root=root,read=lambda obj:obj,config=dict(peer=dict(mig_uuid='SYNTH_CPU_ONLY')),permit=permit)
    local=port241.localize(ctx,prior,index)
    ok(prior==original and len(index['windows'])==101,'source mutation')
    for tag in tags:
        refs=rx.seed_refs(root,int(tag[1:]))
        for k,ref in refs.items():
            ok(local[tag][k]['path']==ref['path']!=prior[tag][k]['path']
               and ref['sha256']==local[tag][k]['sha256']==prior[tag][k]['sha256'],'rebinding')
        ok(local[tag]['controls']['input_preflight']==p['preflight'] and local[tag]['common']==p['common'],'group')
    rejected=[]
    for name in ('swapped_links','wrong_parent','underbudget','wrong_device','foreign_item','unapproved_phase','wrong_ack'):
        c=copy.deepcopy(ctx)
        a=c.permit
        if name=='swapped_links':a['transfer_links'][tags[1]]=a['transfer_links'][tags[2]]
        if name=='wrong_parent':a['prior']['project']='0'*64
        if name=='underbudget':a['transfer_limit_bytes'][tags[0]]-=1
        if name=='wrong_device':c.config['peer']['mig_uuid']='wrong'
        if name=='foreign_item':a['item13_sha256']='0'*64
        if name=='unapproved_phase':a['phase']='compare'
        if name=='wrong_ack':a['transfer_acks'][tags[2]]['files']-=1
        try:port241.localize(c,prior,index)
        except ValueError:rejected.append(name)
        else:raise RuntimeError(name)
    report=dict(scope='PC synthetic metadata, no real grant, transport, prediction read or apply',
                local_refs=12,seeds=3,immutable=True,rejected=rejected,passed=True)
    rx.write_once(P/'join01.json',rx.encode(report))
    print(json.dumps(report))
if __name__=='__main__':test()
