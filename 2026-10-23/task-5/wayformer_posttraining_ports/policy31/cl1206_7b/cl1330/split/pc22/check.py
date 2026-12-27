"""Offline PC test, no production stage imports. Run after produce.py with a fresh destination."""
import io, sys, os, copy, json, re, time
from pathlib import Path
D=Path(__file__).resolve().parent
sys.path[:0]=[str(D),str(D.parent)]
import produce as p, receive as rx, return_bridge as bridge, split as s, synthetic101 as fixture
from receive import digest as H, ref, encode, require as ok, write_once
run=D/'run01'
src=run/'a'
peer=run/'b'
def load(x):
    return json.loads(x.read_bytes())
def out(name,**data):
    print(json.dumps(dict(event=name,**data),sort_keys=True),flush=True)
def reject(name,fn,expected='split identity mismatch'):
    try: fn()
    except ValueError as exc:
        ok(str(exc)==expected,name+' unexpected reason '+str(exc))
        rejected[name]=str(exc)
    else: raise AssertionError(name+' accepted')
def phases(prefix):
    return [(k,s.PHASE_HOST[k],inv,prefix[k]) for k in s.PHASES if k in prefix]
def altered(x):
    return ('1' if x[0]=='0' else '0')+x[1:]
def checks():
    import census
    left,right,ab=fixture.census_inputs(census)
    ok(s.compare241(census,left,right,ab)==proj['comparison'],'comparison')
    reject('duplicate',lambda:s.compare241(census,left,right+[right[0]],ab))
    reject('missing',lambda:s.compare241(census,left,right[1:],ab))
    right[0]['bits'][-1]=0
    reject('bit30',lambda:s.compare241(census,left,right,ab))
    right[0]['bits'][-1]=1
    reject('AutoBot',lambda:s.compare241(census,left,right,ab[1:]+['extra']))
    stamp='00000000-0000-0000-0000-000000000000'
    hw=dict(host='arm-a100',physical_index=0,parent_uuid='GPU-'+stamp,mig_uuid='MIG-'+stamp,
            profile='7g.40gb',driver='570.124.06',total_mib=100)
    obs=dict(hw,cuda_uuid=hw['mig_uuid'],cuda_index=0,visible_count=1,free_mib=50)
    def device(**change):
        return s.device142(hw,dict(obs,**change),hw['mig_uuid'],50)
    ok(device()==hw['mig_uuid'],'device')
    for k,v in [('parent_uuid','GPU-other'),('mig_uuid','MIG-other'),('cuda_uuid','MIG-other'),
                ('free_mib',49),('physical_index',1),('profile','other'),('visible_count',2)]:
        reject(k,lambda:device(**{k:v}))
    root='/isolated/synthetic'
    static=dict(batch_id='SYNTH',scenario_root=root,manifest_path_prefix=root+'/')
    actual,items,entries=[],{},[]
    for v in left:
        rid,us,_=json.loads(v['key'])
        name='sd_nuplan_v1.1_'+v['sid']+'.pkl'
        path=root+'/scenarios/'+name
        items[path]=H(name.encode())
        a=dict(recording_id=rid,actual_anchor_timestamp_us=us)
        actual.append(dict(a,start_token=v['sid']))
        entries.append(dict(a,scenario_id=v['sid'],export_name=name,path=path,sha256=items[path]))
    body=dict(batch_id='SYNTH',scenes=entries)
    m=dict(path='/isolated/manifest',sha256=H((json.dumps(body,sort_keys=True)+'\n').encode()))
    mapping=dict(path=root+'/dataset_mapping.pkl',sha256=H(b'SYNTH'))
    def conv(rows):
        return s.converted241(static,root,m,mapping,rows,items)
    ok(conv(actual)[1]==body,'mock scene manifest')
    reject('crossed_scene',lambda:conv(actual[::-1]))
    order=phases(prefix)
    s.stage_link('s20261006',142,inv,order,prefix)
    reject('prefix',lambda:s.stage_link('s20261006',142,inv,order[1:],prefix))
    reject('host',lambda:s.stage_link('s20261006',241,inv,order,prefix))

def injection():
    # Small opaque frames exercise exclusive intake. No scientific artifact is fabricated here.
    tag='s20261006'
    base=dest/'faults'
    base.mkdir()
    wid=H(b'fixture')
    names=[tag+'.controls.json']+[tag+'/'+k for k in
           ('HEADER.json','INDEX.json','COMPLETE.json',wid+'.npz',wid+'.json')]
    body={n:n.encode() for n in names}
    members={n:H(data) for n,data in body.items()}
    pin=s.canonical_hash(members)
    wire=b''.join(len(body[n]).to_bytes(8,'big')+body[n] for n in sorted(body))
    link=H(b'MOCK')
    def take(folder,wire=wire,limit=1024,cut=None,manifest=members,expected=link,h=pin):
        return rx.accept(folder,io.BytesIO(wire),tag,manifest,h,limit,link,expected,lambda:members,cut)
    happy=base/'control'
    happy.mkdir()
    ack=take(happy)
    rx.accepted(happy,tag,ack)
    reject('replay',lambda:take(happy),'spent or partial')
    for n,args,reason in [
      ('extra',dict(manifest=dict(members,extra=H(b'x'))),'member set'),
      ('manifest',dict(h=altered(pin)),'manifest'),('previous',dict(expected=altered(link)),'wrong predecessor'),
      ('trailing',dict(wire=wire+b'x'),'trailing bytes'),('wire_short',dict(wire=wire[:-1]),'short frame'),
      ('wire_damage',dict(wire=wire[:-1]+b'!'),'wire digest'),('capacity',dict(limit=1),'byte budget')]:
        d=base/n
        d.mkdir()
        reject(n,lambda:take(d,**args),reason)
        ok(not (d/(tag+'.ack')).exists(),n)
    for point in ('before_intent','after_intent','complete_only','first_shard','before_ack'):
        d=base/point
        d.mkdir()
        def fail(at):
            if at==point: raise ValueError(at)
        reject(point,lambda:take(d,cut=fail),point)
        spent=point!='before_intent'
        ok((d/(tag+'.intent')).exists()==spent and (d/(tag+'.stop')).exists()==spent
           and not (d/(tag+'.ack')).exists(),'failure state')
        if spent: reject('reuse_'+point,lambda:take(d),'spent or partial')
    # A crash without STOP after intent must also stay spent.
    missing=base/'unknown'
    missing.mkdir()
    write_once(missing/(tag+'.intent'),encode(dict(stage=tag,link=link)))
    reject('no_terminal',lambda:take(missing),'spent or partial')
    write_once(happy/(tag+'.stop'),b'conflict')
    reject('ack_stop',lambda:rx.accepted(happy,tag,ack),'stopped')

def check_control(seed,files,remote):
    import control04
    tag='s'+str(seed)
    r=load(peer/(tag+'.controls.json'))
    idx=load(peer/tag/'INDEX.json')
    header=load(peer/tag/'HEADER.json')
    done=load(peer/tag/'COMPLETE.json')
    side={k:load(peer/tag/(k+'.json')) for k in files['sidecars']}
    def test():
        s.ledger_members(seed,cache,sha,header,idx,done,files,side)
    test()
    done['actions']-=1
    reject('stale_complete',test)
    done['actions']+=1
    side[next(iter(side))]['window_id']='wrong'
    reject('changed_sidecar',test)
    spec=remote['controls']
    sel=control04.control_windows(spec,cache['windows'])
    _,jobs=control04.bound_orders(spec['input_preflight'],sha,sel)
    def inspect():
        control04.check_evidence(r,sel,jobs,r['model']['checkpoint_sha256'])
    inspect()
    d=next(x for x in r['details'] if x['informative'])
    d['position_verified']=False
    reject('bad_witness',inspect,'B10 execution witness')
    d['position_verified']=True
    d['sync_m']=0.0011
    reject('sync_drift',inspect,'synchronised B10')

def replay_project():
    place=dest/'peer'
    place.mkdir()
    stream=io.BytesIO()
    manifest=s.cache_members(cache,sha)
    rx.frame(src,stream,'project',manifest)
    stream.seek(0)
    def rebuild(root,ix):
        r=p.lock(root,sha,ix)
        return r['common'],r['preflight']
    link=s.handoff_link(proj['tag'],inv,'project',prefix['project'],pp,manifest,[])
    local,ack=bridge.project_in(place,stream,pin=pp,cap=512<<20,
                 link=(link,proj['ack']['link']),manifest=manifest,manifest_pin=proj['ack']['manifest'],
                 history=hist,reconstruct=rebuild)
    ok(ack==proj['ack'] and local['common']['path']!=proj['a']['common']['path'],'cache reception')
    reject('bad_control_pin',lambda:s.projection142(cache,sha,dict(pp,preflight_sha256=H(b'wrong')),
                                                    local['common'],local['preflight']))
    stream.close()
    return ack

def return_seed(seed,links):
    import control04
    from wfledger.preflight import verify_cache_against_ledger
    stage='s'+str(seed)
    info=load(run/(stage+'.json'))
    files,remote=info['pins'],info['remote']
    ok(s.canonical_hash(remote)==info['done'],'sender result')
    ok(remote['model']['seed']==seed and remote['model']['model']=='PC_SYNTHETIC_PROBE','probe')
    if seed==s.SEEDS[0]: check_control(seed,files,remote)
    members=rx.ledger_map(peer,seed,cache,sha,files)
    stream=io.BytesIO()
    rx.frame(peer,stream,stage,members)
    stream.seek(0)
    link=s.handoff_link(proj['tag'],inv,stage,info['done'],pp,members,links)
    counts={}
    def check(result):
        spec=result['controls']
        ok(spec['input_preflight']==proj['a']['preflight'] and result['common']==proj['a']['common'],'local')
        ledger=control04.recheck04(home/stage,files['INDEX'],'formal',home/'cache',sha,spec,
                                    expected_model=remote['model'],tool=inv)
        actions=verify_cache_against_ledger(home/'cache',home/stage,files['INDEX'])
        n=0
        for row in ledger.windows:
            values=ledger.read_predictions(row)
            ok(len(values[0])==actions[row['window_id']],'prediction length')
            n+=len(values[0])
        ok(len(actions)==101 and n==10952,'total')
        counts.update(windows=len(actions),actions=n)
        return True
    local,ack=bridge.seed_in(home,stream,stage=stage,inventory=inv,authority_digest=proj['tag'],
                       done=info['done'],prior_links=links,done_prefix=prefix,phase_rows=phases(prefix),
                       cache=cache,project=proj['a'],project_pin=pp,pins=files,remote=remote,
                       manifest=members,manifest_pin=info['members'],expected_link=link,
                       cap=512<<20,device_id='SYNTH_CPU_ONLY',expected_model=remote['model'],recheck=check)
    stream.close()
    ok(ack['files']==206 and local['index']['path']!=remote['index']['path'],'receiver count')
    reject('wrong_seed_'+stage,lambda:s.local_seed(seed,proj['a'],files,dict(remote,seed=-1),
                            'SYNTH_CPU_ONLY',rx.seed_refs(home,seed)))
    prefix[stage]=info['done']
    links.append(ack['link'])
    out('received',index=files['INDEX'],ack=ack,**counts)
    return ack

if __name__=='__main__':
    ok(len(sys.argv)==2 and re.fullmatch('check[0-9]{2}',sys.argv[1]),'destination')
    dest=D/sys.argv[1]
    dest.mkdir()
    home=dest/'home'
    home.mkdir()
    proj=load(run/'project.json')
    pp=proj['project']
    inv=proj['inventory']
    prefix=proj['prefix']
    mods=load(run/'modules.json')
    ok(s.canonical_hash(mods)==inv=='243cad155ae13399b5f1db74424f7077066bcf4f8023fba45a1b850a88ba7cdb','code map')
    modules=run/'modules'
    for name,h in mods.items(): ok(ref(modules/name)['sha256']==h,'code file')
    sys.path.insert(0,str(modules))
    from wfledger import history as hist
    sha=pp['cache_sha256']
    cache=hist.load_cache_index(src/'cache',sha)
    rejected={}
    checks()
    injection()
    ack=replay_project()
    out('checked_headers',ack=ack,refused=rejected)
    # Original project and local cache kept together. Exclusive byte copies into a fresh receiver.
    for name,h in list(s.cache_members(cache,sha).items())+[(k,ref(src/k)['sha256']) for k in
               ('common_windows.json','inputs.json','SPEED_WINDOWS.json','B10_ORDERS.json','comparison.json')]:
        local=home/name
        local.parent.mkdir(exist_ok=True)
        write_once(local,(src/name).read_bytes())
        ok(ref(local)['sha256']==h,'receiver cache copy')
    for k in ('common','preflight','comparison'):
        r=proj['a'][k]
        proj['a'][k]=ref(home/Path(r['path']).name)
        ok(proj['a'][k]['sha256']==r['sha256'],'pin after relocate')
    links=[ack['link']]
    receipts=[]
    for seed in s.SEEDS:
        deadline=time.monotonic()+3600
        while not (run/('s%d.json'%seed)).is_file():
            ok(time.monotonic()<deadline,'no completed synthetic ledger')
            time.sleep(2)
        # Producer writes the envelope exclusively after closing every member.
        time.sleep(0.2)
        receipts.append(return_seed(seed,links))
    s.stage_link('apply',241,inv,phases(prefix),prefix)
    reject('missing08',lambda:s.stage_link('apply',241,inv,phases(prefix)[:-1],prefix))
    for r in receipts: rx.accepted(home,r['stage'],r)
    result=dict(scope='PC_SYNTH_ONLY',authority=False,device='cpu',project=ack,receipts=receipts,
                rejected=rejected,nrefused=len(rejected),last_boundary='prefix_only_no_apply')
    write_once(dest/'summary.json',encode(result))
    out('PASS',n=len(rejected),sha256=ref(dest/'summary.json')['sha256'])
