"""Only fresh artificial inputs. No production files, paths, runs or model."""
import sys,json,sqlite3,copy,importlib.util
from pathlib import Path
P=Path(__file__).resolve().parent
S=P.parent
T=S.parents[5]
E=T/'cl965_heldout7b_apply_entry/exec2'
J=T/'cl999_heldout_protected_build_prep/exec_build'
sys.path[:0]=list(map(str,[P,S,S.parent]))
from reference241 import H,reference,finish,registered,need,GRID
from split import converted241
import numpy as np

def mod(name,path,pin):
    need(H(path.read_bytes())==pin,'pin '+name)
    spec=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(spec)
    sys.modules[name]=m
    spec.loader.exec_module(m)
    return m

def data(x):
    return json.dumps(x,sort_keys=True).encode()

def main():
    out=P/'proof01'
    out.mkdir()
    census=mod('census',S.parents[2]/'host142r2/census.py','234fa360f038d179edc3db52f9e777ad5d40bfa3bb1b17ebd4fcbd508ed58635')
    ab=mod('anchor_keys_v1',E/'anchor_keys_v1.py','4f8ba77c4cf30c066eadf61521e67a4c8163e0f5a51079e4363d0a6efac9b42e')
    db=mod('enum965',E/'enumerate_recordings_v1.py','35e213f754dc977eeac5f8536681b22de6b202104e276e996992f7b12fff462c')
    elig=mod('eligibility_v1_0_1',J/'registered/eligibility_v1_0_1.py','0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945')
    counts=mod('registered_counts',J/'registered/registered_counts.py','c5a099e586dbe35f20f7b4c1915459c36451b5991524f6dafdec3cd0ad1d23f9')
    g=(E/'anchor_grid_v1.json').read_bytes()
    need(H(g)==GRID,'grid')
    grid=json.loads(g)
    db.checked(J/'originals/task_B_config.json',grid['task_b_config_sha256'])
    producer=mod('producer',J/'originals/enumerate_dev_anchors.py',grid['task_b_source_sha256'])
    sources={}
    roster=[]
    build=[]
    for i in range(243):
        rec='mock_測試_%03d'%i
        names=['a%d.db'%i]+(['twin.db'] if not i else [])
        sources[rec]=names
        roster.append(dict(recording_id=rec,vehicle_day=str(i),city='C'+str(i%2)))
        build.append(dict(recording_id=rec,status='PASS'))
        for name in names:
            con=sqlite3.connect(str(out/name))
            try:
                con.executescript("""CREATE TABLE lidar(channel,token);
                INSERT INTO lidar VALUES('MergedPointCloud',1);
                CREATE TABLE lidar_pc(timestamp,token,scene_token,ego_pose_token,lidar_token);
                CREATE TABLE ego_pose(token,timestamp,x,y,z,qw,qx,qy,qz);""")
                # Exact tie. Select earlier time. Extra anchor at 30s has invalid frame +3s.
                con.executemany('INSERT INTO lidar_pc VALUES(?,?,?,?,1)',
                  [(12975000+j*50000,bytes([i])+j.to_bytes(3,'big'),b's',j) for j in range(461)])
                con.executemany('INSERT INTO ego_pose VALUES(?,?,1,0,0,?,0,0,0)',
                  [(j,j,int(j!=400)) for j in range(461)])
                con.commit()
            finally:
                con.close()
    independent=db.enumerate_batch(out,sources,grid,producer)
    witness=json.dumps([[a['key'],a['start_token'],a['start_timestamp_us']] for a in independent],
                       ensure_ascii=False,separators=(',',':')).encode()
    rows=[]; safe=[]; got=[]; entries=[]; manifest=[]
    sums={'dataset_mapping.pkl':H(b'mapping'),'dataset_summary.pkl':H(b'summary')}
    root='/synthetic/scenes'
    def scene(sid):
        valid=[1]*51+[0]*30
        return dict(metadata=dict(sdc_id='ego',ts=np.arange(81)/10,scenario_id=sid),
                    tracks={'ego':dict(type='VEHICLE',state=dict(valid=valid))})
    for i,rec in enumerate(sources):
        sid=bytes([i,0,0,0]).hex()
        rows.append(dict(recording_id=rec,actual_anchor_timestamp_us=14975000,start_token=sid,
                         start_timestamp_us=12975000))
        k=ab.key(rec,14975000,'ego')
        safe.append(dict(key=k,qualified=True))
        name='sd_nuplan_v1.1_'+sid+'.pkl'
        h=H(sid.encode())
        sums['scenarios/'+name]=h
        m=dict(recording_id=rec,actual_anchor_timestamp_us=14975000,scenario_id=sid,export_name=name,sha256=h)
        manifest.append(dict(m,path='/legacy/scenarios/'+name))
        entries.append(dict(m,path=root+'/scenarios/'+name))
        x=scene(sid)
        bits,ok=registered(elig,x,sid)
        hv,_=counts.history_validity(x,0)
        got.append(dict(key=k,sid=sid,start=12975000,bits=[1]*30,scene_bits=bits,
                        eligible=ok,N=counts.window_counts(hv,'ego')['N']))
    need(len(independent)==len(rows)==243,'source count')
    f=dict(grid=g,identity=(H(witness)+'\n').encode(),safe=data(safe),
       sums=''.join(h+'  '+k+'\n' for k,h in sums.items()).encode(),
       manifest=data(dict(scenes=manifest)),rows=data(dict(source_task='task_B',selection_rule='ALL_IN_LOCKED_ORDER',rows=rows)),
       coverage=data(dict(expected_duplicates=0,observed_duplicates=0,expected_rows=243,observed_rows=243,
                     missing=0,unexpected=0,ordered_equal=True,recordings=243)))
    f['receipt']=data(dict(schema='cl999b-protected-build-receipt-v1',mode='production',
      list_sha256=H(b'SYNTHETIC'),bytes_verdict='SAME',coverage_identity_sha256=H(witness),
      input_manifest_recordings=243,list_rows=243,input_manifest_rows=243,qualified=243,safe_keys_rows=243,
      list_recordings_without_anchors=0,bit_differences=0,partial_excluded=0,source_eligibility_failed=0,
      coverage_receipt_sha256=H(f['coverage']),input_manifest_sha256=H(f['manifest']),
      safe_keys_sha256=H(f['safe']),scene_sums_sha256=H(f['sums'])))
    origin=(H(f['receipt']),H(witness),H(b'SYNTHETIC'),243,243)
    def bind(x,direct=None):
        return reference(census,ab.key,x,origin=origin,independent_projection=direct)
    ref=bind(f)
    need(ref==bind(f,witness),'direct mode')
    stat,city=finish(census,ref,got[::-1],roster,build)
    need(stat['bits_checked']==7290 and sum(c['qualified'] for c in city.values())==243,'stats')
    static=dict(scenario_root=root,manifest_path_prefix=root+'/',batch_id='mock')
    man=(json.dumps(dict(batch_id='mock',scenes=entries),sort_keys=True)+'\n').encode()
    plan,_,actual=converted241(static,root,dict(sha256=H(man)),dict(path=root+'/dataset_mapping.pkl',
                  sha256=sums['dataset_mapping.pkl']),ref[1],{a['path']:a['sha256'] for a in entries})
    need(len(actual['rows'])==plan['expected_scene_count']==243,'writer arguments')
    failed=[]
    def reject(label,fn):
        try: fn()
        except ValueError: failed.append(label)
        else: raise RuntimeError(label)
    for field in ('receipt','coverage','identity','safe','manifest','sums','grid'):
        reject(field,lambda: bind(dict(f,**{field:f[field]+b'x'})))
    reject('direct changed',lambda:bind(f,witness+b'\n'))
    wrong=json.loads(f['rows'])
    wrong['rows'][0]['start_timestamp_us']+=1
    reject('untrusted start',lambda:bind(dict(f,rows=data(wrong))))
    for pos in (21,50):
        sc=scene('a')
        sc['tracks']['ego']['state']['valid'][pos]=0
        bits,ok=registered(elig,sc,'a')
        need(ok and bits[pos-21]==0 and sum(bits)==29,'eligibility alone insufficient')
        for where in ('scene','writer','both'):
            alt=copy.deepcopy(got)
            if where!='scene': alt[0]['bits']=bits
            if where!='writer': alt[0]['scene_bits']=bits
            reject(where+str(pos),lambda:finish(census,ref,alt,roster,build))
    sc=scene('a')
    sc['metadata']['ts'][20]+=0.01
    reject('time',lambda:registered(elig,sc,'a'))
    reject('city',lambda:finish(census,ref,got,roster,[dict(build[0],status='FAIL',reason='mock')]+build[1:]))
    need(len(failed)==17,'negative tests')
    report=dict(scope='SYNTHETIC ONLY, no real H5',recordings=len(sources),shards=sum(map(len,sources.values())),
        independent=len(independent),dual_source_match=True,bits=stat['bits_checked'],city_groups=len(city),
        bits_different=stat['bit_differences'],rejections=failed,passed=True)
    with (out/'receipt.json').open('xb') as stream: stream.write(data(report)+b'\n')
    print(json.dumps(report))
if __name__=='__main__':
    main()
