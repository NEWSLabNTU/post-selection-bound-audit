"""241 candidate hooks, no launcher or unsigned fallback. Private phase only.
Caller performs original access, immutable root and inventory checks before any call.
Only use with the reviewed build and phase deltas. Never install from this module.
"""
from collections import Counter
from pathlib import Path
from types import SimpleNamespace
import json, os
import census
import split as s
import receive as rx
from return_bridge import seed_in
from reference241 import CL999C,GRID,H,reference,finish,need

T=Path('/home/thsxw/cl999_heldout_build')
S=T/'scenes'
PATHS={'receipt':'receipt/build_receipt_cl999b.json','manifest':'inputs/plan/manifest.json',
       'safe':'safe/safe_keys.json','coverage':'from243/coverage.out','identity':'from243/identity_sha256.txt',
       'rows':'from243/rows.cbound.json','sums':'from243/scene_sums.txt'}
def sources(ctx):
    from anchor_keys_v1 import key
    cfg=ctx.config
    need(ctx.permit['phase'] in ('build','compare') and ctx.permit['truth_join'] is False
         and cfg['origin']==str(T) and cfg['writer_static']['scenario_root']==str(S)
         and cfg['selected_csv']['sha256']==CL999C[2] and cfg['converted_sdc_identity']=='ego'
         and cfg['anchor_grid']['sha256']==GRID,'scope')
    # Only the four ordered identity fields are used from Task D.
    files={'grid':ctx.file(cfg['anchor_grid']).read_bytes()}
    for k,name in PATHS.items():
        p=T/name
        need(p.resolve(strict=True)==p and p.is_file(),'noncanonical component')
        files[k]=p.read_bytes()
        if k=='receipt':
            need(H(files[k])==CL999C[0] and json.loads(files[k])['build_root']==str(T),'origin receipt')
    ref=reference(census,key,files)
    return ref,{k:H(raw) for k,raw in files.items()}

def population(ctx,rows):
    # Grouping is supplied independently, in the signed inventory. No derived vehicle/date.
    cfg=ctx.config
    group=ctx.read(cfg['roster'])
    need(group['list_sha256']==CL999C[2] and group['verified_mapping_sha256']==s.sha(cfg['grouping_sha256']),
         'group proof')
    records=group['recordings']
    selected=Counter(x['recording_id'] for x in rows)
    need(len(records)==len(selected)==len(set(x['vehicle_day'] for x in records))==243
         and set(selected)=={x['recording_id'] for x in records}
         and all(type(x[k]) is str and x[k].strip() for x in records
                 for k in ('recording_id','vehicle_day','city','date','vehicle'))
         and all(1<=v<=20 for v in selected.values()),'grouping')
    return records,selected

def prepare(ctx):
    need(ctx.permit['phase']=='build' and ctx.config['accepted_storage_contract']=='owner-approved-s05-accounting',
         'storage')
    (want,rows,sums,_),pins=sources(ctx)
    records,count=population(ctx,rows)
    measured={}
    for name,d in sums.items():
        path=S/name
        need(ctx.file(dict(path=str(path),sha256=d))==path,'scene source')
        if name.startswith('scenarios/'):
            measured[str(path)]=d
    static=ctx.config['writer_static']
    # Never consume the legacy absolute prefix. Serialize a new WF manifest.
    entries=[]
    for row in rows:
        sid=row['start_token']
        name='sd_nuplan_v1.1_'+sid+'.pkl'
        path=str(S/'scenarios'/name)
        entries.append(dict(recording_id=row['recording_id'],actual_anchor_timestamp_us=row['actual_anchor_timestamp_us'],
                            scenario_id=sid,export_name=name,path=path,sha256=measured[path]))
    folder=ctx.root/'converted'
    folder.mkdir(mode=0o700)
    def emit(name,body):
        p=folder/(name+'.json')
        raw=(json.dumps(body,sort_keys=True,allow_nan=False)+'\n').encode()
        rx.write_once(p,raw)
        pin=ctx.bound(p)
        need(pin['sha256']==H(raw),'plan write')
        return pin
    manifest=emit('manifest',dict(batch_id=static['batch_id'],scenes=entries))
    mapping=dict(path=str(S/'dataset_mapping.pkl'),sha256=sums['dataset_mapping.pkl'])
    plan,_,actual=s.converted241(static,str(S),manifest,mapping,rows,measured)
    return emit('receipt',dict(status='PASS',origin=pins,roster_sha256=ctx.config['roster']['sha256'],
               grid_sha256=ctx.config['grid']['sha256'],windows=len(want),plan=emit('s14',plan),
               actual_scenes=emit('actual_scenes',actual),selected_counts=emit('selected',dict(count))))

def audit(ctx,product,observed):
    need(ctx.permit['phase']=='compare','scope')
    ref,pins=sources(ctx)
    want,rows,sums,_=ref
    conv=ctx.read(product['conversion'])
    roster,count=population(ctx,rows)
    need(pins==conv['origin'] and conv['roster_sha256']==ctx.config['roster']['sha256']
         and conv['grid_sha256']==ctx.config['grid']['sha256']
         and conv['windows']==len(want) and ctx.read(conv['selected_counts'])==dict(count),'changed batch')
    actual=ctx.read(conv['actual_scenes'])['rows']
    need(len(rows)==len(actual),'scene count')
    for a,r in zip(actual,rows):
        sid=r['start_token']
        name='scenarios/sd_nuplan_v1.1_'+sid+'.pkl'
        need(a==dict(r,scenario_id=sid,scene=dict(path=str(S/name),sha256=sums[name])),'scene binding')
    gate=ctx.read(product['gate'])
    need(gate['status']=='BUILT' and gate['entry_sha256']==ctx.config['writer']['sha256']
         and gate['plan_sha256']==conv['plan']['sha256'] and gate['h5']==product['h5']
         and gate['provenance_jsonl']==product['provenance'] and gate['provenance']['status']=='PASS'
         and gate['scenes']==gate['scene_reads_verified']==len(want),'writer')
    left=ctx.save('expected',want)
    got=observed(ctx,conv,product)
    right=ctx.save('actual',got)
    # Derive completion from the new verified writer and actual per-recording counts.
    counts=Counter(json.loads(v['key'])[0] for v in got)
    build=[dict(recording_id=k,status='PASS' if counts[k]==v else 'FAIL',
                reason=None if counts[k]==v else 'window mismatch',selected=v) for k,v in count.items()]
    try:
        checks,city=finish(census,ref,got,roster,build)
    except Exception:
        # Both sides complete in memory. Keep the original failure and never form a reduced pass.
        ctx.save('compare.rejected',rejected(census,want,got,roster,left,right))
        raise
    details=ctx.save('comparison',dict(checks=checks,cities=city,left=left,right=right,origin=pins))
    return dict(comparison=details,coverage=city,windows=len(want),bits_checked=checks['bits_checked'])

def send_history(ctx,prior,stream):
    """Called after authenticated project commit. Transport authenticates and bounds the channel."""
    from forward142 import recheck_projection
    from wfledger.history import load_cache_index
    p=recheck_projection(ctx,prior)
    index=load_cache_index(ctx.root/'cache',p['cache_sha256'])
    members=s.cache_members(index,p['cache_sha256'])
    pin=s.project_pin(p,index)
    rx.frame(ctx.root,stream,'project',members)
    return pin,members

def seed_check(ctx,seed,p,result):
    from forward142 import recheck_seed
    other=ctx.config['peer']
    need(result['gpu']==other['mig_uuid'] and other['host']=='arm-a100'
         and other['sources']['forward142.py']==ctx.config['sources']['forward142.py'],'peer')
    # Verify the full original 142 tool hash, while resolving only 241-local references.
    proxy=SimpleNamespace(root=ctx.root,read=ctx.read,bound=ctx.bound,file=ctx.file,
                          config=dict(ctx.config,sources=other['sources']),permit=ctx.permit)
    return recheck_seed(proxy,seed,p,result)

def receive_seed(ctx,prior,stream,seed,*,envelope,authenticated_rows,prior_links):
    """Private intake after external signature, authority, space and prefix checks.
    envelope binds the original remote done digest and member pins via the trusted channel.
    """
    from forward142 import recheck_projection
    from wfledger.history import load_cache_index
    stage='s'+str(seed)
    p=recheck_projection(ctx,prior)
    cache=load_cache_index(ctx.root/'cache',p['cache_sha256'])
    def verify(result):
        seed_check(ctx,seed,p,result)
        return True
    need(envelope['done']==ctx.permit['prior'][stage] and envelope['remote']==prior[stage]
         and envelope['link']==ctx.permit['transfer_links'][stage]
         and prior_links==[ctx.permit['transfer_links'][k] for k in s.PHASES[2:s.PHASES.index(stage)]],
         'intake grant')
    return seed_in(ctx.root,stream,stage=stage,inventory=ctx.permit['inventory_sha256'],
        authority_digest=ctx.permit['item13_sha256'],done=envelope['done'],prior_links=prior_links,
        done_prefix={k:ctx.permit['prior'][k] for k in s.PHASES[:s.PHASES.index(stage)]},
        phase_rows=authenticated_rows,cache=cache,project=p,project_pin=s.project_pin(p,cache),
        pins=envelope['pins'],remote=envelope['remote'],manifest=envelope['manifest'],
        manifest_pin=envelope['manifest_sha256'],expected_link=envelope['link'],
        cap=ctx.permit['transfer_limit_bytes'][stage],device_id=ctx.config['peer']['mig_uuid'],
        expected_model=ctx.config['peer']['models'][str(seed)],recheck=verify)

def localize(ctx,prior,index):
    """Before application. Preserve signed remote done records and rederive all transfer links."""
    permit=ctx.permit
    p=prior['project']
    pp=s.project_pin(p,index)
    need(permit['phase']=='apply' and permit['truth_join'] is False
         and set(permit['transfer_links'])==set(s.PHASES[2:6]),'phase')
    local=dict(prior)
    links=[]
    for stage in s.PHASES[2:6]:
        if stage=='project':
            members=s.cache_members(index,p['cache_sha256'])
        else:
            seed=int(stage[1:])
            pins,members=rx.seed_evidence(ctx.root,seed,index,p['cache_sha256'])
            local[stage]=s.local_seed(seed,p,pins,prior[stage],ctx.config['peer']['mig_uuid'],
                                      rx.seed_refs(ctx.root,seed))
        link=s.handoff_link(permit['item13_sha256'],permit['inventory_sha256'],stage,
                            permit['prior'][stage],pp,members,links)
        need(link==permit['transfer_links'][stage],'transfer link')
        if stage!='project':
            ack=ctx.read(permit['transfer_acks'][stage])
            need(ack['link']==link and ack['manifest']==s.canonical_hash(members)
                 and ack['files']==len(members) and 0<ack['bytes']<=permit['transfer_limit_bytes'][stage],'ack')
            rx.accepted(ctx.root,stage,ack)
        links.append(link)
    return local


def rejected(census,want,got,roster,left,right):
    # Private diagnostics. A failed city never yields a scoring support.
    from collections import defaultdict
    def partition(values):
        d=defaultdict(list)
        for x in values:d[json.loads(x['key'])[0]].append(x)
        return d
    a,b=partition(want),partition(got)
    cities={}
    ids={r['recording_id'] for r in roster}
    for r in roster:
        name=r['recording_id']
        out=cities.setdefault(r['city'],dict(requested=0,built=0,failed=0,reasons={},
                  expected=0,candidate=0,partial=0,ineligible=0,scene_bit_differences=0,
                  qualified=None,replaceable=None,active_days=None,no_eval_days=None))
        x,y=a[name],b[name]
        v=census.compare(x,y)
        bad=[k for k in ('duplicate_expected','duplicate_built','expected_only','built_only',
                           'identity_mismatch','bit_differences') if v[k]]
        partial=sum(not all(t['bits']) for t in y)
        excluded=sum(t['eligible'] is not True for t in y)
        diff=sum(m!=n for t in y for m,n in zip(t['scene_bits'],t['bits']))
        if partial:bad.append('partial')
        if excluded:bad.append('ineligible')
        if diff:bad.append('scene_mask')
        if not x:bad.append('no_expected')
        out['requested']+=1
        out['expected']+=len(x)
        out['candidate']+=len(y)
        out['partial']+=partial
        out['ineligible']+=excluded
        out['scene_bit_differences']+=diff
        out['failed' if bad else 'built']+=1
        if bad:
            reason='+'.join(bad)
            out['reasons'][reason]=out['reasons'].get(reason,0)+1
    return dict(status='STOP',where='finish',checks=census.compare(want,got),cities=cities,
                foreign_rows=sum(len(v) for k,v in b.items() if k not in ids),left=left,right=right)
