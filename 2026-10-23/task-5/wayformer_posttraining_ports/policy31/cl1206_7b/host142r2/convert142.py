"""Proposed protected producer, not the independent census. Signed staged inputs required."""
import csv,json,hashlib,os,subprocess,sys
from pathlib import Path as P

def need(x):
    if not x:raise ValueError('conversion refused')
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda:f.read(1<<20),b''):h.update(block)
    return h.hexdigest()
def binding(p):
    need(p.resolve()==p)
    return dict(path=str(p),sha256=sha(p))
def load(p):return json.loads(p.read_bytes())
def emit(p,v):
    with p.open('xb') as f:
        f.write((json.dumps(v,sort_keys=True,allow_nan=False)+'\n').encode())
        f.flush()
        os.fsync(f.fileno())
    return binding(p)
def csv_rows(p):
    with p.open('r',encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))

def main(config,inventory,ih):
    root=P('/tmp3/thsxw_wf/wf1206')
    need(inventory==root/'inventory.json' and inventory.resolve()==inventory and sha(inventory)==ih)
    inv=load(inventory)
    def check(spec,want=None):
        p=P(spec['path'])
        need(p.is_absolute() and p.resolve()==p and any(P(r) in p.parents for r in inv['input_roots']+[str(root)]))
        need((want is None or want==spec['sha256']) and sha(p)==spec['sha256'])
        return p
    need(config==check(inv['conversion_config']))
    cfg=load(config)
    need(cfg['accepted_storage_contract']=='owner-approved-s05-accounting' and cfg['phase']=='build')
    path=root/'converted'
    path.mkdir()
    db=P(cfg['dbroot'])
    need(db.is_absolute() and db.resolve()==db)
    selected=check(inv['selected_csv'],'e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494')
    rows=csv_rows(selected)
    roster=load(check(inv['roster']))['recordings']
    pair=lambda r:(r['recording_id'],r['vehicle_day'])
    need(len(rows)==len(roster)==len(set(r['recording_id'] for r in rows))==len(set(r['vehicle_day'] for r in rows))==243)
    need(sorted(map(pair,rows))==sorted(map(pair,roster)))
    approved=[]
    for rec in roster:
        need(rec['shards'])
        for spec in rec['shards']:
            member=check(spec)
            need(db in member.parents and member.suffix=='.db')
            approved.append((rec['recording_id'],member.relative_to(db).as_posix()))
    allow=check(cfg['allowlist'])
    declared=csv_rows(allow)
    need(all(r['split']==cfg['split'] for r in declared))
    need(len(set(m for _,m in approved))==len(approved) and
         sorted(approved)==sorted((r['recording_id'],r['member_path']) for r in declared))
    taskb=check(cfg['task_b'],'4b18235731854a3737c3ea0c01ac4cb2e9809c50a9df46b38e140f5f4ef5e823')
    taskd=check(cfg['task_d'],'e4fdf39e7495f12395342b9c84236492f589e716abc245bff25a3b1001b77d54')
    original=check(cfg['task_b_config'],'8d4c91fdeb0989b4abc69476614140d02eb9a4c842f0504db50ab4039459833a')
    driver=check(cfg['s05'],'36d05ea454a71ed835cc24d38c715ba5353174a10cc7fa371306aa91b5c0294c')
    entry=check(cfg['entry'],'550cc8e04d627ceba7c83a1890421a7f3253fcaa342da9d2057679868637bfae')
    need(check(cfg['adapter81'],'96e58bc6dfe763e1cc7248b102b98a2611af11a254264979bab3958139b60076')==entry.parent/'anchor_81_adapter.py')
    need(check(cfg['velocity'],'d1f1f2fb269384ff6dd8eec9b7f577f984f62192f5cb98ea663c61f103b3d7b7')==entry.parent/'anchor_backward_velocity_adapter.py')
    sn=P(cfg['scenarionet_root'])
    need(check(cfg['nuplan_utils'],'70a31a49dca460b87e514d072f545e37924fb84319dad19d43026009d9ffe11e')==sn/'scenarionet/converter/nuplan/utils.py')
    need(cfg['map_files'] and cfg['runtime_files'] and cfg['map_root'].endswith('/nuplan-maps-v1.0'))
    for f in cfg['map_files']:need(P(cfg['map_root']) in check(f).parents)
    for f in cfg['runtime_files']:check(f)
    py=check(cfg['python'])
    env=dict(os.environ,HOME=str(path),XDG_DATA_HOME=str(path/'xdg'),PYTHONPATH=str(sn),PYTHONHASHSEED='0',
             CUDA_VISIBLE_DEVICES='',TMPDIR=str(path))
    def run(*argv):
        subprocess.run([py,'-B',*map(str,argv)],cwd=path,env=env,check=True,
                       stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    task=path/'anchors'
    run(taskb,'--allowlist',allow,'--dev-split',selected,'--dbroot',db,'--outdir',task,'--config',original,
        '--split',cfg['split'],'--expected-recordings',243)
    n=load(task/'run_result.json')['selected_anchor_count']
    need(type(n) is int and n>0)
    anchors=task/'dev_anchors.csv'
    ordered=path/'rows.cbound.json'
    run(taskd,'--task-b-csv',anchors,'--task-b-csv-sha256',sha(anchors),'--dbroot',db,'--smoke-output',
        path/'smoke.cbound.json','--dev-output',ordered,'--expected-rows',n)
    scenes=path/'scenes'
    report=path/'drive_report.json'
    run(driver,'--code-dir',entry.parent,'--expect-entry-sha',sha(entry),'--env-prefix',cfg['env_prefix'],
        '--list',ordered,'--list-sha256',sha(ordered),'--dbroot',db,'--map-root',cfg['map_root'],'--output',scenes,
        '--runtime-root',scenes/'.runtime','--allowed-root',path,'--report',report)
    rep=load(report)
    need(rep['status']=='COMPLETED' and rep['rows_converted']==n and not rep['refused_writes'])
    actual=load(ordered)['rows']
    need(len(actual)==n==len(set(r['start_token'] for r in actual))==len(set((r['recording_id'],r['actual_anchor_timestamp_us']) for r in actual)))
    writer=dict(inv['writer_static'])
    need(writer['manifest_path_prefix']==str(scenes)+'/' and writer['scenario_root']==str(scenes))
    entries=[]
    for r in actual:
        sid=r['start_token']
        need(sid and all(x in '0123456789abcdef' for x in sid))
        name='sd_nuplan_v1.1_'+sid+'.pkl'
        spec=binding(scenes/'scenarios'/name)
        entries.append(dict(recording_id=r['recording_id'],actual_anchor_timestamp_us=r['actual_anchor_timestamp_us'],
                            scenario_id=sid,export_name=name,**spec))
        r.update(scenario_id=sid,scene=spec)
    manifest=emit(path/'manifest.json',dict(batch_id=writer['batch_id'],scenes=entries))
    writer.update(dataset_mapping=binding(scenes/'dataset_mapping.pkl'),scene_manifest=manifest,expected_scene_count=n)
    plan=emit(path/'s14.json',writer)
    # PASS means all source members verified and conversion returned without failures.
    # Recordings with zero selected windows stay in the denominator.
    counts=load(task/'count_summary.json')
    need(counts['db_shards_read']==len(approved) and counts['recordings']==243)
    need(sorted(x['recording_id'] for x in counts['per_recording'])==sorted(x['recording_id'] for x in roster))
    from collections import Counter
    by_id=Counter(r['recording_id'] for r in actual)
    coverage=[]
    for rec in counts['per_recording']:
        rid=rec['recording_id']
        need(by_id[rid]==min(20,rec['qualified']))
        coverage.append(dict(recording_id=rid,status='PASS',reason=None,selected=by_id[rid]))
    covered=emit(path/'coverage.json',dict(recordings=coverage,summary=binding(task/'count_summary.json')))
    actual_file=emit(path/'actual_scenes.json',dict(rows=actual))
    emit(path/'receipt.json',dict(status='PASS',roster_sha256=inv['roster']['sha256'],
         grid_sha256=inv['grid']['sha256'],windows=n,plan=plan,actual_scenes=actual_file,
         build_coverage=covered,conversion_receipt=binding(report),anchors=binding(anchors),ordered=binding(ordered)))
if __name__=='__main__':main(P(sys.argv[1]),P(sys.argv[2]),sys.argv[3])
