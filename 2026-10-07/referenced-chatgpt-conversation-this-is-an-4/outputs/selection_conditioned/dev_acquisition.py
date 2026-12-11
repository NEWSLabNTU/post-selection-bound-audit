"""Separate outcome-blind new-recording development inventory and native extraction."""
from pathlib import Path
import json,hashlib,sqlite3,sys,math,zipfile,argparse,os
import numpy as np
ROOT=Path(__file__).absolute().parent;DATA=ROOT/'development';REMOTE=Path('/root/autodl-tmp')
def read(p):return json.loads(Path(p).read_text())
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(2**20),b''):h.update(b)
    return h.hexdigest()
def write(p,v):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);q=p.with_suffix(p.suffix+'.partial');q.write_text(json.dumps(v,indent=2),encoding='utf-8');q.replace(p)
def save(p,**a):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);q=p.with_suffix('.partial')
    with q.open('wb') as f:np.savez_compressed(f,**a)
    q.replace(p)
def load(p):
    with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
def key(v):return hashlib.sha256(('selection-dev-v1:'+v).encode()).hexdigest()
def plan():
    if (DATA/'plan.json').exists():return read(DATA/'plan.json')
    dbs=sorted((REMOTE/'nuplan_confirmation_v1_1/databases').glob('**/*.db'));parents={p.stem.rsplit('_',2)[0] for p in dbs}
    old=read(REMOTE/'cross_backbone_selector_workspace_v2/panel.json');previous=read(REMOTE/'new_log_seed_workspace_v1/panel/panel.json');mini=read(REMOTE/'mini_training_samples_v1/samples.json')
    oldparents={e['group'] for e in old['entries']};priorparents={e['group'] for e in previous['entries']};trainparents={e['parent'] for e in mini['samples']};fresh=sorted(parents-oldparents-priorparents-trainparents,key=key)
    reserved=fresh[:int(math.ceil(.2*len(fresh)))];dev=fresh[len(reserved):];assert not set(dev)&set(reserved) and len(set(dev))==len(dev)
    groups=[]
    for group in dev:
        candidates=[]
        for p in dbs:
            if p.stem.rsplit('_',2)[0]!=group:continue
            con=sqlite3.connect('file:'+str(p)+'?mode=ro',uri=True)
            try:
                logfile,location=con.execute('SELECT logfile,location FROM log').fetchone();lo,hi=con.execute('SELECT min(timestamp),max(timestamp) FROM lidar_pc').fetchone()
                rows=con.execute('SELECT lower(hex(lp.token)),min(st.type),lp.timestamp FROM scenario_tag st JOIN lidar_pc lp ON lp.token=st.lidar_pc_token GROUP BY lp.token ORDER BY lp.timestamp').fetchall()
                for token,stype,t in rows:
                    if not lo+8_000_000<=t<=hi-5_000_000:continue
                    candidates.append(dict(scene_id=token+'__0',scenario_token=token,scenario_type=stype,seed_timestamp_us=t,database=str(p),database_bytes=p.stat().st_size,database_mtime_ns=p.stat().st_mtime_ns,database_timestamp_range_us=[lo,hi],logfile=logfile,location=location,group=group))
            finally:con.close()
        candidates=sorted(candidates,key=lambda x:key(x['scene_id']))[:10];groups.append(dict(group=group,candidates=candidates))
    c=read(REMOTE/'cross_backbone_validation_v2/config.server.json')
    out=dict(version=1,old_panel_sha256=sha(REMOTE/'cross_backbone_selector_workspace_v2/panel.json'),source_script_sha256=sha(__file__),available_parent_groups=len(parents),old100_parent_groups=len(oldparents),previous_confirmation_parent_groups=len(priorparents),backbone_training_parent_groups=len(trainparents),fresh_parent_groups=len(fresh),reserved_confirmation_groups=reserved,development_groups=dev,groups=groups,old_scene_ids=[e['scene_id'] for e in old['entries']],excluded_previous_confirmation_ids=[e['scene_id'] for e in previous['entries']],data_root=c['data_root'],map_root=c['map_root'],map_version=c['map_version'],models=c['models'],screening_limit=min(300,len(dev)),one_scene_per_independent_recording=True,outcome_blind=True,new_confirmation_labels_read=False,new_confirmation_model_inference=False,prelabel_policy='All15 frozen original B80 policies per backbone; five original80 motion donors paired to their original folds; no new-scene tuning or ensembles. Union nearTop10% plus executedTop1, exact ADE only on queried swaps.',target_dangerous_recordings=20,stop_rule='20 distinct dangerous development recordings or metadata inventory exhaustion; no substitutions based on gain labels')
    write(DATA/'plan.json',out);write(DATA/'confirmation_reservation.json',dict(groups=reserved,partition_unit='parent_recording',labels_read=False,model_inference=False,unused_for_development=True))
    print('DEV_INVENTORY',len(fresh),'DEV',len(dev),'RESERVED',len(reserved),flush=True);return out
def present(scenario,a,tokens):
    origin=scenario.initial_ego_state.rear_axle;rot=np.pi/2-origin.heading;matrix=np.array([[np.cos(rot),-np.sin(rot)],[np.sin(rot),np.cos(rot)]])
    anchor=int(scenario.get_time_point(0).time_us);times=np.array([(x.time_us-anchor)/1e6 for x in scenario.get_past_timestamps(iteration=0,time_horizon=2.,num_samples=20)],np.float32)
    objects={str(x.track_token):x for x in scenario.get_tracked_objects_at_iteration(0).tracked_objects};rows=[]
    for token,hist in zip(tokens,a['pool']):
        typ=hist[:,5:8];valid=np.all((typ==0)|(typ==1),axis=1)&(typ.sum(1)==1);h=hist[valid];t=times[valid];assert len(h)>=2;vehicle=bool(h[-1,6]==1);obj=objects.get(token)
        if obj is None:
            vel=(h[-1,:2]-h[-2,:2])/(t[-1]-t[-2]);pos=h[-1,:2]-t[-1]*vel;rows.append([*pos,h[-1,2],*vel,0.,float(vehicle)])
        else:
            assert (obj.tracked_object_type.name=='VEHICLE')==vehicle;pos=matrix@np.array([obj.center.x-origin.x,obj.center.y-origin.y]);vel=matrix@np.array([obj.velocity.x,obj.velocity.y]);rows.append([*pos,obj.center.heading+rot,*vel,1.,float(vehicle)])
    pp=np.asarray(rows,np.float32);v=scenario.initial_ego_state.dynamic_car_state.rear_axle_velocity_2d;ego=np.array([0.,0.,np.pi/2,-v.y,v.x],np.float32)
    return dict(pool=a['pool'],ego=a['ego'],matrix=a['matrix'],labels=a['labels'],present=pp,history_times=times,ego_present=ego,skill_eligible=(pp[:,5]==1)&(pp[:,6]==1),baseline_agents=a['baseline_agents'])
def extract_sf():
    p=plan();project=p['models']['SF']['project_root'];sys.path.insert(0,str(REMOTE/'confirmation_experiment_v1'));sys.path.insert(0,project)
    from confirmation_experiment_v1.extract import native_runtime,native_scenario
    from types import SimpleNamespace
    runtime=native_runtime(project);audit=[];entries=[]
    for item in p['groups']:
        group=item['group'];done=DATA/'SF'/group/'complete.json'
        if done.exists():
            r=read(done)
            for n,h in r['files'].items():assert sha(DATA/n)==h
            entries.append(r['entry']);audit.extend(r['attempts']);continue
        attempts=[]
        for candidate in item['candidates']:
            sid=candidate['scene_id'];folder=DATA/'SF'/group/sid;row=dict(scene_id=sid,group=group)
            try:
                db=Path(candidate['database']);assert (db.stat().st_size,db.stat().st_mtime_ns)==(candidate['database_bytes'],candidate['database_mtime_ns'])
                scenario=native_scenario(candidate,p,SimpleNamespace(map_root=p['map_root'],map_version=p['map_version']),runtime)
                if scenario is None:row['status']='builder_not_returned';attempts.append(row);continue
                pool=folder/'pools'/(sid+'.npz')
                if not pool.exists():runtime['extract_scenario'](scenario,folder/'pools',0)
                a=load(pool);meta=read(pool.with_suffix('.json'))
                if meta['N']<19:row.update(status='technical_N_below19',N=meta['N']);attempts.append(row);continue
                inputs=present(scenario,a,meta['agent_tokens']);q=folder/'inputs.npz';save(q,**inputs)
                entry=dict(**candidate,timestamp_us=int(scenario.get_time_point(0).time_us),N=meta['N'],K=18,database_sha256=sha(db),SF_folder=str(folder));assert entry['timestamp_us']==meta['timestamp_us']
                row.update(status='accepted',N=meta['N']);attempts.append(row);files={str(z.relative_to(DATA)):sha(z) for z in [pool,pool.with_suffix('.json'),q]};write(done,dict(entry=entry,attempts=attempts,files=files,past_current_only_features=True));entries.append(entry);break
            except Exception as exc:row.update(status='technical_error',error=type(exc).__name__+': '+str(exc));attempts.append(row)
        audit.extend(attempts);write(DATA/'SF_extraction.json',dict(entries=entries,attempts=audit,new_confirmation_labels_read=False));print('DEV_SF_GROUP',group,len(entries),flush=True)
    write(DATA/'SF_extraction.json',dict(entries=entries,attempts=audit,new_confirmation_labels_read=False,complete=True))
def extract_wf():
    p=plan();sys.path.insert(0,str(REMOTE/'cross_backbone_validation_v2'));sys.path.insert(0,p['models']['WF']['project_root'])
    from cross_backbone.extract_wayformer import scenario_for,collect_with_tokens
    import Wayformer.wf_dataset as module
    import utils.common_utils as helper
    rows=[]
    for e in read(DATA/'SF_extraction.json')['entries']:
        sid=e['scene_id'];out=DATA/'WF'/(sid+'.npz');done=out.with_suffix('.json')
        if done.exists():r=read(done);assert sha(out)==r['sha256'];rows.append(r);continue
        try:
            s=scenario_for(e,p,helper);proc=module.data_processor(s);pool,tokens,dist,cap=collect_with_tokens(module,proc);baseline=proc.collect_agents()
            if len(pool)<19:rows.append(dict(scene_id=sid,status='technical_N_below19',N=len(pool)));continue
            assert np.array_equal(np.concatenate([baseline[0][None],pool[:19]]),baseline)
            a=dict(pool=pool,ego=baseline[0],matrix=proc.get_map_features(),labels=proc.collect_future(),baseline_agents=baseline);inp=present(s,a,tokens)
            sf=load(Path(e['SF_folder'])/'inputs.npz');meta=read(Path(e['SF_folder'])/'pools'/(sid+'.json'));st=meta['agent_tokens'];shared=set(st)&set(tokens)
            for token in shared:
                i=st.index(token);j=tokens.index(token);assert np.array_equal(sf['pool'][i][:,[0,1,2,3,5,6,7,8]],pool[j][:,[0,1,2,3,5,6,7,8]]);assert np.array_equal(sf['present'][i],inp['present'][j])
            assert np.allclose(sf['labels'],inp['labels'],atol=1e-4,rtol=0);save(out,**inp)
            r=dict(scene_id=sid,status='passed',native_tokens=tokens,SF_tokens=st,N=len(tokens),SF_N=len(st),membership_equal=set(st)==set(tokens),shared_tokens=len(shared),cap=cap,sha256=sha(out),timestamp_us=e['timestamp_us'],group=e['group'],past_current_only=True,future_GT_features=False);write(done,r);rows.append(r)
        except Exception as exc:rows.append(dict(scene_id=sid,status='technical_error',error=type(exc).__name__+': '+str(exc)))
        print('DEV_WF',sid,rows[-1]['status'],flush=True)
    write(DATA/'WF_extraction.json',dict(rows=rows,complete=True,confirmation_used=False))
def package():
    p=read(DATA/'plan.json');wf=read(DATA/'WF_extraction.json');assert wf['complete']
    out=ROOT/'development_inputs.zip';manifest={}
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,6) as z:
        for q in DATA.rglob('*'):
            if q.is_file():n=q.relative_to(ROOT).as_posix();z.write(q,n);manifest[n]=sha(q)
        project=Path(p['models']['WF']['project_root'])
        for q in project.rglob('*'):
            if q.is_file() and (q.suffix in ['.py','.json'] and 'output' not in q.parts or q==Path(p['models']['WF']['checkpoint'])):
                n='direct_wayformer/'+q.relative_to(project).as_posix();z.write(q,n);manifest[n]=sha(q)
        for f in range(3):
            for suffix in ['.pt','.json']:
                q=REMOTE/'skill_context_selector_workspace_v2/folds'/str(f)/('motion_final'+suffix);n='motion80/'+str(f)+suffix;z.write(q,n);manifest[n]=sha(q)
        z.writestr('DEVELOPMENT_INPUT_MANIFEST.json',json.dumps(manifest,indent=2))
    write(ROOT/'DEVELOPMENT_DELIVERY.json',dict(bytes=out.stat().st_size,sha256=sha(out),files=len(manifest),passed_WF=sum(r['status']=='passed' for r in wf['rows']),available_fresh_groups=p['fresh_parent_groups'],reserved_groups=len(p['reserved_confirmation_groups']),development_groups=len(p['development_groups']),new_confirmation_labels_read=False))
    print('DEV_PACKAGE',out.stat().st_size,flush=True)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('stage',choices=['plan','SF','WF','package']);v=a.parse_args();{'plan':plan,'SF':extract_sf,'WF':extract_wf,'package':package}[v.stage]()
