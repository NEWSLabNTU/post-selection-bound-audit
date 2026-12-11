"""Local collector: all output is new local evidence; no remote files are created."""
import base64, collections, datetime, hashlib, json, pathlib, subprocess, sys, time
R=pathlib.Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23')
O=R/'task_D_recovery_readonly_bindings_v0_1'
W=pathlib.Path(__file__).parent
def h(b):return hashlib.sha256(b).hexdigest()
def write(p,b):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('xb') as f:f.write(b)
def js(p,o):write(p,(json.dumps(o,ensure_ascii=False,indent=2)+'\n').encode())
def main():
    if O.exists():raise RuntimeError('NEW OUTPUT DIRECTORY ALREADY EXISTS; STOP')
    binder=R/'task_D_batch6_recovery_glue_v0_3/code/bind_runtime_rows.py'
    bb=binder.read_bytes()
    if h(bb)!='950e3c03f4a2c5f767bd12bc0aba5445204fb4af17ce01abab3637e0c29afa73':raise RuntimeError('binder differs')
    # Verify the already trusted ED25519 host entry; never inspect the private key.
    kh=pathlib.Path(r'C:\Users\12254\.ssh\known_hosts')
    expected='SHA256:byleXj0cb66aHD3OHjb/lQ181pSSKDxVNyxCYEQv2gc'
    fp=subprocess.run(['ssh-keygen','-lf',str(kh)],capture_output=True,text=True,check=True)
    if not any(expected in l and '10.4.42.243 (ED25519)' in l for l in fp.stdout.splitlines()):raise RuntimeError('registered ED25519 fingerprint differs')
    O.mkdir()
    for name in ('readonly_bindings_remote_v01.py','readonly_bindings_local_v01.py'):write(O/'code'/name,(W/name).read_bytes())
    write(O/'code/frozen_bind_runtime_rows.py',bb)
    remote=(W/'readonly_bindings_remote_v01.py').read_text(encoding='utf-8')
    script='BINDER_BASE64='+repr(base64.b64encode(bb).decode())+'\n'+remote
    write(O/'code/REMOTE_STDIN.py',script.encode())
    ssh=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243']
    cmd='env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python -B -'
    js(O/'REQUEST.json',dict(scope='READONLY_A_B_C_D',local_started=datetime.datetime.now().astimezone().isoformat(),remote_script_sha256=h(script.encode()),binder_sha256=h(bb),host_fingerprint=expected,ssh_argv=ssh+[cmd],remote_mutation_authorized=False,production_authorized=False))
    started=time.time_ns();filelist=[];events=[];batches=collections.defaultdict(list);errors=[]
    with (O/'ssh.stderr').open('xb') as err,(O/'ssh.stdout.jsonl').open('xb') as raw:
        p=subprocess.Popen(ssh+[cmd],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=err)
        p.stdin.write(script.encode());p.stdin.close()
        for line in p.stdout:
            raw.write(line);raw.flush()
            try:e=json.loads(line)
            except Exception:
                errors.append({'unparsed_stdout':line[:1000].decode(errors='replace')});continue
            kind=e.get('kind');local_at=datetime.datetime.now().astimezone().isoformat()
            if kind=='file':
                b=base64.b64decode(e.pop('base64'));rel=pathlib.PurePosixPath(e['path']).relative_to('/mnt/disk1/thsxw/unitraj_av2_v1')
                target=O/'retrieved'/pathlib.Path(*rel.parts)
                if h(b)!=e['sha256']:raise RuntimeError('transport SHA mismatch')
                write(target,b);e.update(local_path=str(target),local_received_at=local_at,source_target_sha256_equal=True);filelist.append(e)
            elif kind=='runtime_recording':
                rows=e.pop('rows');batches[e['batch_id']].extend(rows)
                js(O/'recording_evidence'/('%04d.json'%e['ordinal']),e)
                if e['ordinal']%20==0 or e['ordinal']==1:print(json.dumps(dict(progress=e['ordinal'],total=e['total_recordings'],bound_rows=sum(map(len,batches.values())),server_time=e['server_time'])),flush=True)
                e['local_rows_count']=len(rows)
            elif kind in ('fatal','runtime_recording_error','file_unavailable','directory_unavailable'):errors.append(e)
            else:
                if kind in ('nvidia_smi','small_evidence_complete','complete','business_summary','registered_service'):
                    print(json.dumps({k:v for k,v in e.items() if k not in ('stdout','stderr','unsettled','budgets','metadata','before','after')},ensure_ascii=False),flush=True)
            e['local_received_at']=local_at;events.append(e)
        rc=p.wait()
    bound=[]
    for batch,rows in sorted(batches.items()):
        path=O/'runtime_cbound'/(batch+'.json');js(path,{'rows':rows})
        bound.append(dict(batch_id=batch,path=str(path),sha256=h(path.read_bytes()),rows=len(rows),recordings=len({r['recording_id'] for r in rows}),a_timestamps_matches=all(r['expected_timestamps_sha256']==r['model_timestamps_sha256'] for r in rows)))
    js(O/'RETRIEVED_FILE_MANIFEST.json',filelist);js(O/'EVENTS.json',events);js(O/'RUNTIME_BINDINGS.json',bound);js(O/'READ_ERRORS.json',errors)
    js(O/'SSH_RESULT.json',dict(exit_code=rc,start_ns=started,finish_ns=time.time_ns(),ssh_ended=True,bound_rows=sum(x['rows'] for x in bound),recordings=sum(x['recordings'] for x in bound),batch_files=len(bound),read_errors=len(errors)))
    files=[]
    for f in sorted(O.rglob('*')):
        if f.is_file():files.append(dict(path=str(f.relative_to(O)),bytes=f.stat().st_size,sha256=h(f.read_bytes())))
    js(O/'FILES_SHA256.json',files)
    print(json.dumps(dict(output=str(O),exit_code=rc,files=len(files),bound_rows=sum(x['rows'] for x in bound)),ensure_ascii=False),flush=True)
    return rc
if __name__=='__main__':sys.exit(main())
