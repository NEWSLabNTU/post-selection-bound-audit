"""Exact-anchor CPU correction; old v1 artifacts are read-only and never overwritten."""
import importlib
import inspect
from pathlib import Path
import shutil
import sqlite3
from contextlib import closing
import numpy as np
from .core import *

PATCH_KIND='exact_anchor_ego_body_velocity_fix_v1_1'
EPS=1e-5

def old_contract(previous):
    module=importlib.import_module('skill_future_selector_v1.data')
    c=module.verified(Path(previous))
    require(c['protocol']['version']==1, 'Expected untouched original v1')
    old={k:v for k,v in c['protocol'].items() if k!='version'}
    new={k:v for k,v in PROTOCOL.items() if k not in ('version','implementation_revision')}
    require(old==new, 'Scientific settings changed beyond the coordinate fix')
    return c

def exact_anchor_row(database,timestamp):
    database=Path(database).resolve()
    require(database.is_file(), 'Raw DB is needed only on the export machine: '+str(database))
    uri=database.as_uri()+'?mode=ro&immutable=1'
    with closing(sqlite3.connect(uri,uri=True)) as connection:
        connection.row_factory=sqlite3.Row
        rows=connection.execute('''SELECT lp.token AS anchor_lidar_token,
            lp.timestamp AS lidar_timestamp, ep.timestamp AS ego_timestamp,
            ep.qw,ep.qx,ep.qy,ep.qz,ep.vx,ep.vy
            FROM lidar_pc AS lp JOIN ego_pose AS ep ON ep.token=lp.ego_pose_token
            WHERE lp.timestamp=?''',(int(timestamp),)).fetchall()
    require(len(rows)==1, 'Anchor must match one exact lidar row, without nearest-time fallback')
    return dict(rows[0])

def history_direction(inputs,current_velocity):
    ego=inputs['ego'];times=inputs['history_times']
    dt=float(times[-1]-times[-2])
    require(dt>0, 'Invalid past timestamps')
    velocity=(ego[-1,:2]-ego[-2,:2])/dt
    norms=(float(np.linalg.norm(velocity)),float(np.linalg.norm(current_velocity)))
    angle=None
    if min(norms)>=1.:
        angle=float(np.degrees(np.arccos(np.clip(np.dot(velocity,current_velocity)/(norms[0]*norms[1]),-1,1))))
    return dict(past_last_step_velocity_xy_mps=velocity.tolist(),
                current_vs_past_direction_deg=angle,
                interpretation='Past-only diagnostic; never filters scenes or chooses a transform')

def export_patch(args):
    previous=Path(args.previous).resolve();destination=Path(args.patch).resolve()
    require(not destination.exists(), 'Patch exists; preserve it')
    c=old_contract(previous)
    from val_r2_three_seed_v1.workflow import verify
    _,panel,_=verify(c['reference'])
    require(c['entries']==panel['entries'], 'Original panel binding changed')
    from nuplan.database.nuplan_db import nuplan_scenario_queries as queries
    expected_sdk=Path(c['model']['project_root']).parents[1]/'nuplan-devkit/nuplan/database/nuplan_db/nuplan_scenario_queries.py'
    require(Path(queries.__file__).resolve()==expected_sdk.resolve(), 'Wrong frozen SDK imported')
    sdk_file=Path(queries.__file__).resolve()
    records=[];db_hashes={}
    for index,e in enumerate(c['entries'],1):
        database=Path(e['database']).resolve()
        require(Path(c['data_root']).resolve() in database.parents, 'DB outside original data root')
        if str(database) not in db_hashes:
            fingerprint=sha(database)
            require(fingerprint==panel['selected_database_sha256'][str(database)], 'Original DB changed')
            db_hashes[str(database)]=fingerprint
        raw=exact_anchor_row(database,e['timestamp_us'])
        token=bytes(raw['anchor_lidar_token']).hex()
        state=queries.get_ego_state_for_lidarpc_token_from_db(str(database),token)
        require(state is not None and int(state.time_point.time_us) in
                (int(raw['lidar_timestamp']),int(raw['ego_timestamp'])),
                'SDK time does not belong to the exact linked lidar/ego record')
        ev=state.dynamic_car_state.rear_axle_velocity_2d
        body=np.asarray([ev.x,ev.y],dtype=np.float64)
        require(np.allclose(body,[raw['vx'],raw['vy']],rtol=0,atol=1e-9),
                'SDK velocity is not the raw ego_pose body velocity; review semantics')
        inp=load_npz(previous/'prepared'/e['scene_id']/'inputs.npz')
        reproduced=rotate(body,np.pi/2-state.rear_axle.heading)
        require(np.max(np.abs(reproduced-inp['ego_present'][3:5]))<=EPS,
                'Cannot reproduce original velocity bug at exact anchor: '+e['scene_id'])
        corrected=ego_body_velocity_to_forward_y(body)
        via_global=rotate(rotate(body,state.rear_axle.heading),np.pi/2-state.rear_axle.heading)
        require(np.allclose(corrected,via_global,rtol=0,atol=EPS), 'Body/world/forward-y consistency failed')
        records.append(dict(scene_id=e['scene_id'],group=e['group'],timestamp_us=e['timestamp_us'],
            database=str(database),database_sha256=db_hashes[str(database)],
            anchor_lidar_token=token,ego_timestamp_us=int(raw['ego_timestamp']),
            sdk_state_timestamp_us=int(state.time_point.time_us),
            ego_quaternion_wxyz=[float(raw[k]) for k in ('qw','qx','qy','qz')],
            ego_global_heading=float(state.rear_axle.heading),body_velocity_xy_mps=body.tolist(),
            original_ego_velocity_xy_mps=inp['ego_present'][3:5].tolist(),
            corrected_ego_velocity_xy_mps=corrected.tolist(),
            original_input_sha256=sha(previous/'prepared'/e['scene_id']/'inputs.npz'),
            history_direction=history_direction(inp,corrected)))
        if index==1 or index%10==0:print('Exact-anchor ego correction %d/100'%index,flush=True)
    patch=dict(kind=PATCH_KIND,source_protocol_signature=c['signature'],
        source_protocol_sha256=sha(previous/'protocol.json'),source_prepared_sha256=sha(previous/'prepared.json'),
        source_entries=c['entries'],sdk_file=str(sdk_file),sdk_file_sha256=sha(sdk_file),
        sdk_query_source_sha256=digest(inspect.getsource(queries.get_ego_state_for_lidarpc_token_from_db)),
        correction_code_sha256=code_hashes(),conversion='ego body [vx,vy] -> experimental [-vy,vx]; no global yaw applied',
        source_used='Current exact-anchor ego_pose plus historical arrays only; no future or gain consulted',records=records)
    patch['signature']=digest(patch)
    write(destination,patch)
    print('CPU correction export complete; 100 exact anchors; no new model inference.',flush=True)
    print('Patch:',destination,flush=True);print('SHA256:',sha(destination),flush=True)

def corrected_arrays(inputs,record):
    require(inputs['ego_present'].shape==(5,), 'Unexpected ego current state')
    require(np.array_equal(inputs['ego_present'][3:5],np.asarray(record['original_ego_velocity_xy_mps'],dtype=inputs['ego_present'].dtype)),
            'Patch does not belong to saved input')
    velocity=ego_body_velocity_to_forward_y(record['body_velocity_xy_mps'])
    require(np.array_equal(velocity,np.asarray(record['corrected_ego_velocity_xy_mps'],dtype=velocity.dtype)),
            'Patch conversion is not the fixed body-to-forward-y mapping')
    output={k:v.copy() for k,v in inputs.items()}
    output['ego_present'][3:5]=velocity
    for key in inputs:
        a,b=inputs[key],output[key]
        require(a.dtype==b.dtype and a.shape==b.shape,'Array type/shape changed')
        if key!='ego_present':require(a.tobytes()==b.tobytes(),'Unexpected array changed: '+key)
    require(inputs['ego_present'][:3].tobytes()==output['ego_present'][:3].tobytes(), 'Ego pose changed')
    return output

def repair(args):
    previous=Path(args.previous).resolve();root=Path(args.output).resolve();patch_path=Path(args.patch).resolve()
    require(root!=previous and root not in previous.parents and previous not in root.parents, 'New workspace overlaps v1')
    c=old_contract(previous);patch=read(patch_path)
    require(patch['kind']==PATCH_KIND and patch['signature']==digest({k:v for k,v in patch.items() if k!='signature'}), 'Invalid correction patch')
    require(patch['source_protocol_signature']==c['signature']
        and patch['source_protocol_sha256']==sha(previous/'protocol.json')
        and patch['source_prepared_sha256']==sha(previous/'prepared.json'), 'Patch/v1 source binding differs')
    require(patch['source_entries']==c['entries'] and patch['correction_code_sha256']==code_hashes(), 'Patch panel/correction implementation differs')
    require(sha(patch['sdk_file'])==patch['sdk_file_sha256'], 'Frozen SDK source differs between servers')
    records={r['scene_id']:r for r in patch['records']}
    require(len(records)==len(patch['records'])==100 and set(records)=={e['scene_id'] for e in c['entries']}, 'Correction coverage differs')
    source=read(previous/'prepared.json')
    config={k:v for k,v in c.items() if k not in ('signature','code_sha256','protocol')}
    config.update(protocol=PROTOCOL,code_sha256=code_hashes(),correction_source=dict(
        previous=str(previous),previous_protocol_signature=c['signature'],
        previous_protocol_sha256=sha(previous/'protocol.json'),previous_prepared_sha256=sha(previous/'prepared.json'),
        patch_sha256=sha(patch_path),patch_signature=patch['signature'],
        sdk_sha256=patch['sdk_file_sha256'],allowed_change='ego_present[3:5] only'))
    config['signature']=digest(config)
    if root.exists() and (root/'prepared.json').exists():
        from .data import verified
        require(verified(root)==config,'Existing v1_1 differs; preserve it')
        print('Verified fixed prepared inputs already exist; no old fitted models reused.',flush=True);return
    require(not root.exists() or set(p.name for p in root.iterdir()).issubset(
        {'logs','protocol.json','ego_velocity_patch.json','prepared','repair_audit.json'}),
        'Unexpected existing artifacts; never copy v1 GPU caches')
    if (root/'protocol.json').exists():
        require(read(root/'protocol.json')==config,'Partial repair protocol differs; preserve it')
    if (root/'ego_velocity_patch.json').exists():
        require(sha(root/'ego_velocity_patch.json')==sha(patch_path),'Partial repair patch differs')
    # Verify all original record bindings before publishing any new input.
    for item in source['scenes']:
        rec=records[item['scene_id']]
        entry=next(e for e in c['entries'] if e['scene_id']==item['scene_id'])
        require(rec['group']==entry['group'] and rec['timestamp_us']==entry['timestamp_us']
                and rec['database']==entry['database'], 'Correction parent/anchor/database differs')
        require(rec['original_input_sha256']==item['files']['inputs.npz'],'Correction source input hash differs')
        corrected_arrays(load_npz(previous/'prepared'/item['scene_id']/'inputs.npz'),rec)
    root.mkdir(parents=True,exist_ok=True);shutil.copyfile(patch_path,root/'ego_velocity_patch.json');write(root/'protocol.json',config)
    audits=[];source_files={}
    for index,item in enumerate(source['scenes'],1):
        sid=item['scene_id'];oldfolder=previous/'prepared'/sid;folder=root/'prepared'/sid
        inp=load_npz(oldfolder/'inputs.npz');fixed=corrected_arrays(inp,records[sid])
        save_npz(folder/'inputs.npz',**fixed)
        for name in ('targets.npz','gains.npz'):
            shutil.copyfile(oldfolder/name,folder/name)
            require(sha(folder/name)==item['files'][name], 'Unchanged target/gain copy differs')
        persisted=load_npz(folder/'inputs.npz')
        for key in fixed:require(persisted[key].tobytes()==fixed[key].tobytes(),'Saved corrected array differs')
        audit=dict(item['audit'],ego_velocity_correction=records[sid],
            unchanged_input_keys=[k for k in inp if k!='ego_present'],ego_pose_unchanged=True,
            original_prepared_files=item['files'])
        row=dict(signature=config['signature'],scene_id=sid,audit=audit,
            files={n:sha(folder/n) for n in ('inputs.npz','targets.npz','gains.npz')})
        write(folder/'complete.json',row);audits.append(row);source_files[sid]=item['files']
        if index==1 or index%10==0:print('Repaired inputs %d/100; only ego velocity changes'%index,flush=True)
    write(root/'repair_audit.json',dict(signature=config['signature'],scenes=100,source_files=source_files,
        original_runtime=read(previous/'fit_complete.json')['runtime'],
        scientific_settings_unchanged=True,fold_assignment_unchanged=config['folds']==c['folds'],
        old_gpu_artifacts_copied=False,raw_db_required_on_gpu_server=False))
    write(root/'prepared.json',dict(signature=config['signature'],scenes=audits,complete=True))
    from .data import verified
    verified(root)
    print('Coordinate repair complete; v1 preserved; full 25 motion + 15 selector models will retrain.',flush=True)

def unaffected_reproduction_audit(root,c):
    root=Path(root);previous=Path(c['correction_source']['previous'])
    original_runtime=read(previous/'fit_complete.json')['runtime'];runtime=read(root/'fit_complete.json')['runtime']
    require(runtime==original_runtime,'Runtime differs from v1; cannot attribute all changes to coordinate correction')
    new_actions={a['scene_id']:a for a in read(root/'selected_actions.json')}
    old_actions={a['scene_id']:a for a in read(previous/'selected_actions.json')}
    require(len(new_actions)==len(old_actions)==100 and set(new_actions)==set(old_actions),
            'Unchanged-control scene coverage differs')
    motion_error=0.;history_error=0.;different_actions=0
    for sid,a in new_actions.items():
        require(a['fold']==old_actions[sid]['fold'] and a['group']==old_actions[sid]['group'],
                'Unchanged-control fold/parent differs')
        fold=str(a['fold']);folder=root/'folds'/fold;oldfolder=previous/'folds'/fold
        pred=load_npz(folder/'heldout_motion'/(sid+'.npz'))['predicted']
        old=load_npz(oldfolder/'heldout_motion'/(sid+'.npz'))['predicted']
        motion_error=max(motion_error,float(np.max(np.abs(pred-old))))
        scores=load_npz(folder/'heldout_scores/history'/(sid+'.npz'))['predicted_gain']
        olds=load_npz(oldfolder/'heldout_scores/history'/(sid+'.npz'))['predicted_gain']
        history_error=max(history_error,float(np.max(np.abs(scores-olds))))
        different_actions+=int(a['arms']['history']['action_index']!=old_actions[sid]['arms']['history']['action_index'])
    record=dict(signature=c['signature'],runtime_equal=True,motion_prediction_max_error_m=motion_error,
        history_score_max_error_m=history_error,history_action_differences=different_actions,
        passed=bool(motion_error<=EPS and history_error<=1e-6 and different_actions==0),
        scopes='Unchanged candidate motion and history scores; not expected to change from ego future-reference fix')
    write(root/'tables/unaffected_reproduction.json',record)
    require(record['passed'],
            'Unexpected change in unaffected motion/history controls; inspect recorded audit before interpretation')
    print('Unaffected controls reproduced: motion and history; history actions identical across100.',flush=True)
