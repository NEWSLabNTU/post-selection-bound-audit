"""Proposed protected implementation. All outputs private. No operator or public truth interface."""
import json,os,sys,subprocess
from pathlib import Path as P
from census import key,require,enumerate_db,compare,coverage

def build(ctx):
    # A reviewed independent conversion entry must supply actual anchors and its own complete receipt.
    # No handoff of the independent census to this producer.
    p=ctx.root
    inputs=ctx.config
    convert=ctx.file(inputs['converter'])
    conversion=ctx.file(inputs['conversion_config'])
    env=dict(os.environ,CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
    subprocess.run([sys.executable,'-IB',str(convert),str(conversion),str(p/'converted')],
                   check=True,env=env,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    receipt=ctx.output(p/'converted'/'receipt.json')
    require(receipt['status']=='PASS' and receipt['roster_sha256']==inputs['roster']['sha256']
            and receipt['grid_sha256']==inputs['grid']['sha256'] and receipt['whole_scene'] is True
            and receipt['sdc_only_exemption'] is True and receipt['non_ego_exclusion']=='<2m')
    # The generated writer plan has approved static identities plus newly bound scene and target hashes.
    plan_file=ctx.file(receipt['plan'])
    plan=json.loads(plan_file.read_bytes())['writer']
    static=inputs['writer_static']
    dynamic={'scene_manifest','dataset_mapping','a_targets','conversion_binding','expected_scene_count'}
    require(set(plan)-dynamic==set(static) and all(plan[k]==v for k,v in static.items()))
    require(not plan.get('gate_sample') and plan['expected_scene_count']==receipt['windows']>0)
    for k in ('scene_manifest','dataset_mapping','a_targets'):
        ctx.file(plan[k])
    out=p/'native'
    work=P(inputs['scratch'])
    require(work.parent==P('/tmp') and work.name=='wf1206_work' and plan['output_root']==str(out))
    require(plan['scenario_root']==str(p/'converted'/'scenes') and plan['python']==sys.executable)
    require(ctx.digest(ctx.file(plan['wf_native']))=='cb660212e6e3434d929a10f609ed4fc4ccce131204fee399ff953c14e40211db')
    require(ctx.digest(ctx.file(inputs['writer']))=='10f28c9462d3c48c784a3b3fe90f5b3ee6174cad63f928b9b5ffaed56c9022a0')
    work.mkdir(mode=0o700)
    out.mkdir(mode=0o700)
    env.update(CL61_WORK=str(work),CL61_PLAN_SHA256=receipt['plan']['sha256'],TMPDIR=str(work),HOME=str(work))
    subprocess.run([sys.executable,'-B',str(ctx.file(inputs['writer'])),str(plan_file)],env=env,
                   stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True)
    gate=ctx.output(out/'gate_report.json')
    require(gate['status']=='PASS' and gate['exit_code']==0 and gate['checker_returncode']==0
            and gate['plan_sha256']==receipt['plan']['sha256'] and gate['scene_reads_verified']==receipt['windows']
            and gate['provenance']['status']=='PASS')
    require(ctx.file(gate['h5'])==out/'0.h5')
    return dict(conversion=ctx.bound(p/'converted/receipt.json'),gate=ctx.bound(out/'gate_report.json'),
                h5=gate['h5'],provenance=ctx.bound(out/'provenance.jsonl'))

def value(x):
    return x.decode('utf8') if isinstance(x,bytes) else str(x)

def observed(ctx,conv,product):
    import h5py,numpy as np,pickle
    import eligibility_v1_0_1 as eligibility
    import registered_counts as counts
    center=ctx.config['converted_sdc_identity']
    require(type(center) is str and center)
    rows=ctx.read(conv['actual_scenes'])['rows']
    bysid={r['start_token']:r for r in rows}
    require(len(bysid)==len(rows)==conv['windows'])
    for sid,row in bysid.items():
        require(sid and all(c in '0123456789abcdef' for c in sid) and row['scenario_id']==sid)
    got=[]
    with h5py.File(ctx.file(product['h5']),'r') as f:
        for name in f:
            require(isinstance(f.get(name,getlink=True),h5py.HardLink))
            g=f[name]
            def node(k):
                require(isinstance(g.get(k,getlink=True),h5py.HardLink))
                x=g[k]
                require(isinstance(x,h5py.Dataset) and not x.is_virtual and not x.external)
                return x
            actual=value(node('center_objects_id')[()])
            if actual!=center:continue
            sid=value(node('scenario_id')[()])
            row=bysid[sid]
            path=ctx.file(row['scene'])
            require(path.parent==ctx.root/'converted/scenes/scenarios' and path.name=='sd_nuplan_v1.1_'+sid+'.pkl')
            with path.open('rb') as stream:scene=pickle.load(stream)
            m=scene['metadata']
            require(m['scenario_id']==sid and m['sdc_id']==actual)
            us=np.rint(np.asarray(m['ts'])*1e6)
            require(np.array_equal(us,np.arange(81)*100000))
            track=scene['tracks'][actual]
            valid=np.asarray(track['state']['valid'])
            require(valid.shape==(81,) and np.isin(valid,[0,1]).all())
            result=eligibility.ego_evaluation_eligibility({'metadata':{'sdc_id':actual},
                'tracks':{actual:{'type':track['type'],'state':{'valid':valid[:51]}}}},us[:51].astype(int).tolist())
            hv,_=counts.history_validity(scene,0)
            n=counts.window_counts(hv,actual)['N']
            ds=node('center_gt_trajs_mask')
            require(ds.ndim==1 and ds.shape[0]>=30)
            bits=ds[:30]
            require(np.isin(bits,[0,1]).all())
            got.append(dict(key=key(row['recording_id'],row['actual_anchor_timestamp_us'],actual),
                sid=sid,start=row['start_timestamp_us'],bits=bits.astype(int).tolist(),N=n,group=name,
                scene_bits=result['future_scoring_mask'],eligible=result['eligible']))
    return got

def audit(ctx,product):
    roster=ctx.read(ctx.config['roster'])['recordings']
    want=enumerate_db(roster,ctx.config['converted_sdc_identity'],ctx.file)
    left=ctx.save('expected',want)
    conv=ctx.read(product['conversion'])
    got=observed(ctx,conv,product)
    right=ctx.save('actual',got)
    checks=compare(want,got)
    checks['unmatched_scene_count']=len({r['start_token'] for r in ctx.read(conv['actual_scenes'])['rows']}
                                        ^ {x['sid'] for x in got})
    checks['scene_bit_differences']=sum(a!=b for r in got for a,b in zip(r['bits'],r['scene_bits']))
    checks['ineligible']=sum(not r['eligible'] for r in got)
    city=coverage(roster,ctx.read(conv['build_coverage'])['recordings'],got)
    checks['pass']=(checks['pass'] and not checks['unmatched_scene_count']
                    and not checks['scene_bit_differences'] and not checks['ineligible']
                    and not any(x['failed'] for x in city.values()))
    details=ctx.save('comparison',dict(checks=checks,cities=city,left=left,right=right))
    require(checks['pass'])
    return dict(comparison=details,coverage=city,windows=len(want),bits_checked=checks['bits_checked'])

def project(ctx,product,audit_record):
    # Separate private phase. Pass only the history tensors onward.
    import h5py
    from project_r2 import NativeProjector,read_group,h5_group,one_window,WHITELIST
    from wfledger.history import save_cache
    comp=ctx.read(audit_record['comparison'])
    require(comp['checks']['pass'] and comp['checks']['bits_checked']==30*audit_record['windows'])
    got=ctx.read(comp['right'])
    conv=ctx.read(product['conversion'])
    rows=ctx.read(conv['actual_scenes'])['rows']
    scenes={r['start_token']:r for r in rows}
    roster={r['recording_id']:r for r in ctx.read(ctx.config['roster'])['recordings']}
    prov={}
    with ctx.file(product['provenance']).open(encoding='utf8') as f:
        for line in f:
            r=json.loads(line)
            k=str(r['scenario_id']),str(r['center_objects_id'])
            require(k not in prov)
            prov[k]=r
    native=NativeProjector(ctx.config['projector'])
    keys=[]
    actions=0
    cache=ctx.root/'cache'
    for obs in sorted(got,key=lambda x:x['key'].encode()):
        rec,t,center=json.loads(obs['key'])
        keys.append(dict(recording_id=rec,anchor_us=t,center_id=center))
    require(len(keys)==audit_record['windows'])
    ids=ctx.save('common_windows',keys)
    proof=ctx.save('projection_inputs',dict(fields=WHITELIST,program=ctx.config['sources'],product=product,comparison=audit_record['comparison']))
    with h5py.File(ctx.file(product['h5']),'r') as f:
      def windows():
        nonlocal actions
        for obs in sorted(got,key=lambda x:x['key'].encode()):
            sid=obs['sid']
            rec,t,center=json.loads(obs['key'])
            s=scenes[sid]
            require(obs['eligible'] and all(obs['bits']) and type(s['exempted_in_wayformer']) is bool)
            row=dict(recording_id=rec,anchor_us=t,center_id=center,scenario_id=sid,vehicle_day=roster[rec]['vehicle_day'],
                     coverage='added' if s['exempted_in_wayformer'] else 'original')
            r=prov[sid,center]
            require(r['group_name']==obs['group'])
            raw=native.nr.load_scene_bytes(str(ctx.file(s['scene'])),s['scene']['sha256'])
            record,_=native.nr.unpickle_scene(raw)
            hist=native.nr.history_only(record,21)
            data=read_group(h5_group(f,r['group_name']))
            window=one_window(row,s,s,hist,r,data,native)
            require(len(window.candidate_ids)==max(0,obs['N']-31))
            actions+=len(window.actions)
            yield window
      sha=save_cache(cache,windows(),dict(h5_sha256=product['h5']['sha256'],window_manifest_sha256=ids['sha256'],
          projection_sha256=proof['sha256'],source_sha256=conv['actual_scenes']['sha256']))
    return dict(cache_sha256=sha,windows=len(keys),actions=actions,common=ids,
                comparison=audit_record['comparison'])
