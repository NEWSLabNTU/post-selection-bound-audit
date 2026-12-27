"""Hooks called after the 241 access record. No acquisition or bootstrap here."""
from pathlib import Path
from hashlib import sha256
from census import key,require
import split as s
import receive as rx

def build_roster(ctx):
    import roster22,synthetic_validation
    cfg=ctx.config
    require(ctx.permit['phase']=='build' and 'roster' not in cfg)
    pin=cfg['selected_csv']
    p=Path(pin['path'])
    require(p.is_absolute() and p.resolve(strict=True)==p and p.is_file()
            and any(Path(r) in p.parents for r in cfg['input_roots']) and pin['sha256']==roster22.SELECTED)
    proof=cfg['grouping_proof']
    require(proof['sha256']==cfg['grouping_sha256'])
    ctx.file(proof)
    helper=cfg['sources']['synthetic_validation.py']
    require(helper==roster22.HELPER and Path(synthetic_validation.__file__).resolve()==
            ctx.root/'code'/'synthetic_validation.py')
    raw=p.read_bytes()
    require(sha256(raw).hexdigest()==pin['sha256'])
    obj=roster22.project(raw,native=synthetic_validation.read_confirmation_structure,
                         verified_helper_sha=helper,approved_proof_sha256=proof['sha256'])
    return ctx.save('roster',obj)

def restore(ctx,prior):
    require(ctx.permit['phase'] in ('compare','project','apply') and 'roster' not in ctx.config)
    pin=prior['build']['roster']
    require(pin==ctx.bound(ctx.root/'roster.json'))
    ctx.config['roster']=pin

def batch(ctx,project,index):
    """Produce the r5 metadata binding without parsing recording IDs or supplying speeds."""
    require(ctx.permit['phase']=='project')
    cfg=ctx.config
    pin=cfg['roster']
    r=ctx.read(pin)
    require(r['list_sha256']==cfg['selected_csv']['sha256'] and
            r['verified_mapping_sha256']==cfg['grouping_sha256'])
    rows=r['recordings']
    byid={g['recording_id']:g for g in rows}
    require(len(rows)==len(byid)==cfg['recordings'])
    out=[]
    for w in index['windows']:
        k=w['key']
        rid=k['recording_id']
        g=byid[rid]
        require(k['center_id']=='ego' and g['vehicle_day']==w['vehicle_day'])
        out.append(dict(key=key(rid,k['anchor_us'],'ego'),recording=rid,day=w['vehicle_day'],
                        city=g['city'],vehicle=g['vehicle'],date=g['date'],excess=len(w['candidate_ids'])))
    require(len(out)==project['windows']==len(set(z['key'] for z in out)) and
            {z['recording'] for z in out}==set(byid))
    return ctx.save('batch',dict(schema='wf-apply-metadata-proposal-2',cache=project['cache_sha256'],
                     keys=project['common']['sha256'],roster=pin['sha256'],rows=out))

def history_offer(ctx,prior):
    """External one-use sender verifies the full chain before offering any frame."""
    from forward142 import recheck_projection
    from wfledger.history import load_cache_index
    project=recheck_projection(ctx,prior)
    a=ctx.permit
    require(a['phase']=='send_history' and a['truth_join'] is False and
            a['accepted_comparison']==project['comparison']['sha256'])
    ix=load_cache_index(ctx.root/'cache',project['cache_sha256'])
    pin=s.project_pin(project,ix)
    members=s.cache_members(ix,project['cache_sha256'])
    link=s.handoff_link(a['item13_sha256'],a['inventory_sha256'],'project',a['prior']['project'],pin,members,[])
    total=0
    for name,h in members.items():
        p=ctx.root/name
        require(p.resolve(strict=True)==p and p.is_file() and ctx.digest(p)==h)
        total+=p.stat().st_size
    require(0<total<=a['transfer_limit_bytes']['project'])
    return dict(pin=pin,manifest=members,manifest_sha256=s.canonical_hash(members),link=link,bytes=total)

def exchange(ctx,prior,channel,stage):
    """A single authenticated stream. Outer caller holds the lock, checks peer signature,
    resolves real done/access/permit bytes, enforces one use and persists STOP on exceptions.
    No dialing, generic command, scheduling or automatic retry.
    """
    from port241 import receive_seed
    a=ctx.permit
    require(stage in s.PHASES[2:6] and a['truth_join'] is False and a['attempt']==1
            and a['accepted_comparison']==prior['compare']['comparison']['sha256'])
    prefix=s.PHASES[:s.PHASES.index(stage)+1]
    require(set(prior)==set(a['prior'])==set(prefix))
    if stage=='project':
        offer=history_offer(ctx,prior)
        with channel.send(offer) as stream:
            rx.frame(ctx.root,stream,stage,offer['manifest'])
        ack=channel.checked_ack()
        require(ack==dict(stage=stage,link=offer['link'],manifest=offer['manifest_sha256'],
                          files=len(offer['manifest']),bytes=offer['bytes']))
        return ack
    require(a['phase']=='receive_'+stage)
    links=[a['transfer_links'][k] for k in prefix[2:-1]]
    for k,v in zip(prefix[2:-1],links):
        ack=ctx.read(a['transfer_acks'][k])
        require(ack['stage']==k and ack['link']==v)
        if k!='project':
            rx.accepted(ctx.root,k,ack)
    env=channel.checked_offer()
    with channel.receive() as stream:
        _,ack=receive_seed(ctx,prior,stream,int(stage[1:]),envelope=env,
                        authenticated_rows=channel.checked_prefix(),prior_links=links)
    channel.send_ack(ack)
    return ack
