import hashlib,json,pathlib,pickle,time
from paths_cl208 import P,SHARD,CACHE,PILOT,ALLOWED
import cl133_guard
GUARD=cl133_guard.install(ALLOWED,True)
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(8388608),b''):h.update(b)
    return h.hexdigest()
def main():
    assert SHARD=='00008'
    t=time.monotonic()
    reference=PILOT/'cache/womd/training-00008'
    expected={'0.h5':'8d0274e975997978e69eafd0c172cfa41763b85601eafd9ad5e9f9e5ed8774a0','file_list.pkl':'2291954e13f95ffbdf69abe867b5a6f3d4498b3dc38fa3c7c997188ad20b1d15'}
    result=dict(shard=SHARD,required_gate='both complete file SHA256 exactly equal CL206',files={},diagnostic_only={})
    for name,h in expected.items():
        original=sha(reference/name)
        assert original==h,'CL206 reference binding changed: '+name
        actual=sha(CACHE/name)
        result['files'][name]=dict(expected_sha256=h,pilot_actual_sha256=original,actual_sha256=actual,match=actual==h,pilot_bytes=(reference/name).stat().st_size,actual_bytes=(CACHE/name).stat().st_size)
    matches=all(x['match'] for x in result['files'].values())
    if not matches:
        # Read-only diagnosis. These checks never replace the mandatory SHA gate.
        import numpy as np
        a=pickle.loads((reference/'file_list.pkl').read_bytes());b=pickle.loads((CACHE/'file_list.pkl').read_bytes())
        same_keys=list(a)==list(b)
        diff_count=0; path_count=0; fields=[]
        if same_keys:
            for key in a:
                if set(a[key])!=set(b[key]): diff_count+=1;continue
                for field in a[key]:
                    x,y=a[key][field],b[key][field]
                    if field=='h5_path':
                        path_count+=int(x!=y);continue
                    equal=(x.dtype==y.dtype and x.shape==y.shape and x.tobytes()==y.tobytes()) if isinstance(x,np.ndarray) and isinstance(y,np.ndarray) else x==y
                    if not equal:diff_count+=1;fields.append(field)
        result['diagnostic_only']['file_list']=dict(entries=len(b),same_record_order=same_keys,h5_path_changes=path_count,non_path_field_mismatches=diff_count,mismatched_field_names=sorted(set(fields)),pilot_h5_paths=sorted(set(v['h5_path'] for v in a.values())),new_h5_paths=sorted(set(v['h5_path'] for v in b.values())))
        if not result['files']['0.h5']['match']:
            import h5py
            mismatches=0;datasets=0
            with h5py.File(reference/'0.h5','r') as x,h5py.File(CACHE/'0.h5','r') as y:
                groups_match=set(x)==set(y)
                if groups_match:
                    for key in x:
                        if set(x[key])!=set(y[key]):mismatches+=1;continue
                        for field in x[key]:
                            dx,dy=x[key][field],y[key][field];datasets+=1
                            if dx.dtype!=dy.dtype or dx.shape!=dy.shape: mismatches+=1;continue
                            vx,vy=np.asarray(dx[()]),np.asarray(dy[()])
                            if vx.tobytes()!=vy.tobytes():mismatches+=1
            result['diagnostic_only']['h5']=dict(record_keys_match=groups_match,datasets_compared=datasets,dataset_value_or_layout_mismatches=mismatches,scope='dataset names, dtypes, shapes and value bytes; not all HDF5 file metadata')
    result.update(status='PASS' if matches else 'STOP_DETERMINISM',elapsed_seconds=time.monotonic()-t,guard_events=GUARD)
    with (P/'determinism_00008.json').open('x') as f:json.dump(result,f,indent=2)
    if matches:
        stats=json.loads((P/'pilot_result.json').read_text())
        done={k:stats[k] for k in ['scenarios','preprocess_skipped','samples','h5_sha256','file_list_sha256']}
        done.update(shard=SHARD,determinism='PASS')
        with (CACHE/'DONE.json').open('x') as f:json.dump(done,f,indent=2)
    print('DETERMINISM_RESULT',json.dumps(result),flush=True)
    return 0 if matches else 23
if __name__=='__main__':raise SystemExit(main())
