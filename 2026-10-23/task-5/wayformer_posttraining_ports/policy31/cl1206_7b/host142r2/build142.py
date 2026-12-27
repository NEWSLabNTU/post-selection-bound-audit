"""Proposed protected implementation. All outputs private. No operator or public truth interface."""
import json,os,sys,subprocess
from pathlib import Path as P
from census import key,require,enumerate_db,compare,coverage

def build(ctx):
    p=ctx.root
    inputs=ctx.config
    convert=ctx.file(inputs['converter'])
    require(convert==p/'code/convert142.py')
    conversion=ctx.file(inputs['conversion_config'])
    env=dict(PATH='/usr/bin:/bin',LANG='C.UTF-8',CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',
             OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1',
             VECLIB_MAXIMUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1',PYTHONHASHSEED='0')
    subprocess.run([sys.executable,'-IB',str(convert),str(conversion),str(p/'inventory.json'),ctx.permit['inventory_sha256']],
                   check=True,env=env,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    receipt=ctx.output(p/'converted'/'receipt.json')
    require(receipt['status']=='PASS' and receipt['roster_sha256']==inputs['roster']['sha256']
            and receipt['grid_sha256']==inputs['grid']['sha256'])
    plan_file=ctx.file(receipt['plan'])
    plan=json.loads(plan_file.read_bytes())
    static=inputs['writer_static']
    dynamic={'scene_manifest','dataset_mapping','expected_scene_count'}
    require(set(plan)-dynamic==set(static) and all(plan[k]==v for k,v in static.items()))
    require(plan['expected_scene_count']==receipt['windows']>0)
    for k in ('scene_manifest','dataset_mapping','guard','read_config','wf_entry','wf_native','provenance_base_dataset'):
        ctx.file(plan[k])
    out=p/'native'
    work=P(inputs['scratch'])
    require(work==p/'s14work' and plan['work_dir']==str(work) and plan['output_root']==str(out))
    require(plan['scenario_root']==str(p/'converted'/'scenes') and plan['python']==sys.executable)
    require(plan['wf_native']['sha256']=='cb660212e6e3434d929a10f609ed4fc4ccce131204fee399ff953c14e40211db')
    require(plan['wf_entry']['sha256']=='10f28c9462d3c48c784a3b3fe90f5b3ee6174cad63f928b9b5ffaed56c9022a0')
    require(plan['guard']['sha256']=='4bf6687104d073b0db88e860990cc34ac23adda50635cbd634b8dd74ae364780')
    require(plan['read_config']['sha256']=='e53e3ffaaf333fa1507d08b1d7628de89673b3be49ebf56bfe5bf6f9ed3fc3fd')
    require(plan['provenance_base_dataset']['sha256']=='651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7')
    require(inputs['writer']['sha256']=='d0e939f6e861bd6b56644c97438ba8d309bd5a0e8bf17018fc31948f323a66b2')
    work.mkdir(mode=0o700)
    env.update(MPLCONFIGDIR=str(work/'mpl'),XDG_CACHE_HOME=str(work/'cache'),TMPDIR=str(work/'tmp'),
               NUMBA_CACHE_DIR=str(work/'numba'),HOME=str(work))
    subprocess.run([sys.executable,'-B',str(ctx.file(inputs['writer'])),str(plan_file),receipt['plan']['sha256']],env=env,
                   cwd=work,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True)
    gate=ctx.output(out/'build_receipt.json')
    require(gate['status']=='BUILT' and gate['entry_sha256']==inputs['writer']['sha256']
            and gate['plan_sha256']==receipt['plan']['sha256'] and gate['scene_reads_verified']==receipt['windows']
            and gate['provenance']['status']=='PASS' and gate['scenes']==receipt['windows'])
    require(ctx.file(gate['h5'])==out/'0.h5' and ctx.file(gate['provenance_jsonl'])==out/'provenance.jsonl')
    return dict(conversion=ctx.bound(p/'converted/receipt.json'),gate=ctx.bound(out/'build_receipt.json'),
                h5=gate['h5'],provenance=gate['provenance_jsonl'])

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
            summary=m['object_summary'][actual]
            require(summary['type']=='VEHICLE' and summary['valid_length']/summary['track_length']>=0.5 and valid[20])
            require(np.isfinite(summary['moving_distance']))
            got.append(dict(exempted_in_wayformer=bool(summary['moving_distance']<2.0),key=key(row['recording_id'],row['actual_anchor_timestamp_us'],actual),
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
            require(obs['eligible'] and all(obs['bits']) and type(obs['exempted_in_wayformer']) is bool)
            row=dict(recording_id=rec,anchor_us=t,center_id=center,scenario_id=sid,vehicle_day=roster[rec]['vehicle_day'],
                     coverage='added' if obs['exempted_in_wayformer'] else 'original')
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
