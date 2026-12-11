"""Continue unperformed DB reads after a wrapper count error; retain first collection."""
import base64, collections, csv, datetime, gzip, hashlib, json, pathlib, subprocess, sys, time
from readonly_bindings_local_v01 import R, O, W, h, write, js

def main():
    out=O/'runtime_read_02'
    if out.exists():raise RuntimeError('followup evidence directory exists')
    original=(W/'readonly_bindings_remote_v01.py').read_text(encoding='utf-8')
    prefix=original.split('    # D: read-only state observation; no RPC is used.')[0]
    apart='    # A: execute unchanged registered binder in memory, instrument only its read cursor.\n'+original.split('    # A: execute unchanged registered binder in memory, instrument only its read cursor.\n',1)[1]
    old="    if len(groups)!=436: raise RuntimeError('recording/member mapping ambiguous')"
    new="    if any(len({r['recording_id'] for r in rs})!=1 for rs in groups.values()): raise RuntimeError('DB member belongs to multiple recordings')\n    emit('frozen_scope',recordings=436,db_members=len(groups),anchors=len(selected),note='One recording can have multiple registered shard DBs; each DB read once')"
    assert apart.count(old)==1
    apart=apart.replace(old,new).replace('total_recordings=len(groups)','total_db_members=len(groups)')
    small="""    # Previously observed first-batch correction directory; no scene/H5 reads.
    listing(ROOT/'isolation/task_D_ego_gate_readonly_reassessment_v0_14/attempt2')
    listing(ROOT/'data/h5/train-s02-batch-0001-autobot-sample-gate-recovery-v0-12',maxdepth=0)
    for name in ('autobot.stderr','convert.stdout','controller.stderr'):
        take(ROOT/'runtime/task_D_train_s02_batch_0001_v0_7_attempt2/logs'/name,category='batch1_original_log')
"""
    binder=(O/'code/frozen_bind_runtime_rows.py').read_bytes()
    remote='BINDER_BASE64='+repr(base64.b64encode(binder).decode())+'\n'+prefix+small+apart
    out.mkdir();write(out/'code/LOCAL_COLLECTOR.py',pathlib.Path(__file__).read_bytes());write(out/'code/REMOTE_STDIN.py',remote.encode())
    req=json.loads((O/'REQUEST.json').read_text(encoding='utf-8'))
    js(out/'REQUEST.json',dict(remote_script_sha256=h(remote.encode()),original_binder_sha256=h(binder),prior_attempt='no DB was opened before wrapper count failure',recordings=436,shard_db_members=4052,anchors=49751,local_started=datetime.datetime.now().astimezone().isoformat(),server_mutations_authorized=False))
    started=time.time_ns();events=[];files=[];errors=[];allrows=[]
    with (out/'ssh.stderr').open('xb') as err,(out/'ssh.stdout.jsonl').open('xb') as raw:
        p=subprocess.Popen(req['ssh_argv'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=err)
        p.stdin.write(remote.encode());p.stdin.close()
        for line in p.stdout:
            raw.write(line);raw.flush()
            try:e=json.loads(line)
            except Exception:errors.append({'unparsed_stdout':line[:1000].decode(errors='replace')});continue
            kind=e.get('kind');e['local_received_at']=datetime.datetime.now().astimezone().isoformat()
            if kind=='file':
                b=base64.b64decode(e.pop('base64'));rel=pathlib.PurePosixPath(e['path']).relative_to('/mnt/disk1/thsxw/unitraj_av2_v1');f=out/'retrieved'/pathlib.Path(*rel.parts)
                if h(b)!=e['sha256']:raise RuntimeError('transport hash differs')
                write(f,b);e.update(local_path=str(f),source_target_sha256_equal=True);files.append(e)
            elif kind=='runtime_recording':
                rows=e.pop('rows');allrows.extend(rows);e['rows_count']=len(rows);js(out/'db_evidence'/('%04d.json'%e['ordinal']),e)
                if e['ordinal']%100==0 or e['ordinal']==1:print(json.dumps(dict(db_members=e['ordinal'],total=e['total_db_members'],bound_rows=len(allrows),server_time=e['server_time'])),flush=True)
            elif kind in ('fatal','runtime_recording_error','file_unavailable','directory_unavailable'):errors.append(e)
            elif kind in ('nvidia_smi','frozen_scope','complete'):print(json.dumps({k:v for k,v in e.items() if k not in ('stdout','stderr')},ensure_ascii=False),flush=True)
            events.append(e)
        rc=p.wait()
    dispatch=R/'task_D_v0_6_batch_plan_and_tiny_tests/outputs/anchor_dispatch.csv.gz'
    dbytes=dispatch.read_bytes()
    if h(dbytes)!='4434dc893660790a9751845c51966baf64896c67827c76a02a2f11b5029902d6':raise RuntimeError('local frozen dispatch differs')
    rows=list(csv.DictReader(gzip.open(dispatch,'rt',encoding='utf-8-sig')))
    selected=[r for r in rows if 7<=int(r['batch_id'].rsplit('-',1)[1])<=20]
    key=lambda r:(r['recording_id'],int(r['actual_anchor_timestamp_us']),r['actual_anchor_token'])
    boundmap={key(r):r for r in allrows}
    if len(boundmap)!=len(allrows):raise RuntimeError('duplicate returned identity')
    batches=collections.defaultdict(list);mismatch=[];missing=[]
    for r in selected:
        v=boundmap.get(key(r))
        if v is None:missing.append(key(r));continue
        if any(str(v.get(k))!=str(x) for k,x in r.items()):mismatch.append(key(r));continue
        batches[r['batch_id']].append(v)
    bmanifest=[]
    for batch,rs in sorted(batches.items()):
        f=out/'runtime_cbound'/(batch+'.json');js(f,{'rows':rs})
        expected=sum(r['batch_id']==batch for r in selected)
        bmanifest.append(dict(batch_id=batch,path=str(f),sha256=h(f.read_bytes()),rows=len(rs),expected_rows=expected,recordings=len({r['recording_id'] for r in rs}),timestamp_digest_matches=all(r['model_timestamps_sha256']==r['expected_timestamps_sha256'] for r in rs),order='exact frozen dispatch row order, no target reselection'))
    js(out/'RETRIEVED_FILE_MANIFEST.json',files);js(out/'EVENTS.json',events);js(out/'READ_ERRORS.json',errors);js(out/'RUNTIME_BINDINGS.json',bmanifest)
    selected_keys={key(r) for r in selected}
    js(out/'A_CONSISTENCY.json',dict(expected_rows=49751,actual_rows=len(allrows),missing=missing,field_mismatches=mismatch,duplicates=len(allrows)-len(boundmap),unexpected=[k for k in boundmap if k not in selected_keys],binder_sha256=h(binder),local_dispatch_sha256=h(dbytes),all_A_fields_preserved=not mismatch,source_order_preserved=True))
    js(out/'SSH_RESULT.json',dict(exit_code=rc,start_ns=started,finish_ns=time.time_ns(),ssh_ended=True,bound_rows=len(allrows),db_members_completed=sum(e['kind']=='runtime_recording' for e in events),batch_files=len(bmanifest),read_errors=len(errors)))
    manifest=[dict(path=str(f.relative_to(out)),bytes=f.stat().st_size,sha256=h(f.read_bytes())) for f in sorted(out.rglob('*')) if f.is_file()]
    js(out/'FILES_SHA256.json',manifest)
    print(json.dumps(dict(output=str(out),exit_code=rc,rows=len(allrows),missing=len(missing),mismatches=len(mismatch),files=len(manifest)),ensure_ascii=False),flush=True)
    return rc
if __name__=='__main__':sys.exit(main())
