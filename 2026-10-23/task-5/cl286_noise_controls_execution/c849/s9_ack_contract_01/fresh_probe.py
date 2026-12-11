import sys,os
def read_only(event,args):
    if event=='open' and len(args)>2 and args[2] & (os.O_WRONLY|os.O_RDWR|os.O_APPEND|os.O_CREAT|os.O_TRUNC):
        raise PermissionError('read-only continuation probe')
    if event in ('os.remove','os.rename','os.mkdir','os.rmdir','os.link','os.symlink','os.chmod','os.chown','os.kill','subprocess.Popen'):
        raise PermissionError('read-only continuation probe')
sys.addaudithook(read_only)
from pathlib import Path
import datetime,hashlib,json,os,shutil,sys,time,types
import numpy,h5py
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def process_identity(pid, include_command=True):
    """Collect basic stat/UID first; optional restricted metadata never erases that identity."""
    identity = dict(pid=int(pid))
    try:
        identity['uid'] = Path('/proc', str(pid)).stat().st_uid
        row = Path('/proc', str(pid), 'stat').read_text().rsplit(')', 1)[1].split()
        boot = Path('/proc/sys/kernel/random/boot_id').read_text().strip()
        btime = next(int(x.split()[1]) for x in Path('/proc/stat').read_text().splitlines() if x.startswith('btime '))
        identity.update(parent_pid=int(row[1]), process_group=int(row[2]), session=int(row[3]),
                        start_ticks=row[19], started_epoch=btime + int(row[19]) / os.sysconf('SC_CLK_TCK'),
                        state=row[0], boot_id=boot)
        if include_command:
            identity['command'] = Path('/proc', str(pid), 'cmdline').read_bytes().replace(b'\0', b' ').decode('utf-8', 'replace')
        return identity
    except (FileNotFoundError, ProcessLookupError):
        return None
    except PermissionError as exc:
        return dict(identity, observed_state=identity.get('state'), state='unknown',
                    error='process metadata permission denied for PID ' + str(pid) + ': ' + str(exc))
module=types.ModuleType('cl286_truth');module.process_identity=process_identity;sys.modules['cl286_truth']=module
class TrainingEpochPause(ValueError):
    training_pause = True

def training_process_present(cfg):
    from cl286_truth import process_identity
    process = process_identity(588710)
    if process is None or process['state'] == 'Z':
        return False
    if process['state'] == 'unknown':
        raise ValueError('training process identity cannot be established: permission denied')
    end = Path(cfg['training_watch']['end_record'])
    run_id = end.parent.name
    if run_id not in process['command']:
        return False
    return not end.exists() or process['started_epoch'] < end.stat().st_mtime

def training_epoch_check(cfg):
    watch = cfg.get('training_watch')
    if not watch:
        raise ValueError('training epoch monitor has no bound log/format')
    path = Path(watch['path'])
    # Only a bounded tail of a named timing log; no samples, losses, checkpoints or evaluation data.
    with path.open('rb') as stream:
        start = max(0, path.stat().st_size - 4 * 1024 * 1024)
        stream.seek(start)
        if start:
            stream.readline()
        text = stream.read().decode('utf-8')
    lines = text.splitlines()
    if text and not text.endswith('\n'):
        lines = lines[:-1]  # concurrent writer's incomplete final record
    rows = [json.loads(line) for line in lines if line.strip()]
    terminal_exists = Path(watch['end_record']).exists()
    process_present = training_process_present(cfg)
    finished = terminal_exists and not process_present
    if not terminal_exists and not process_present:
        raise ValueError("训练状态无法证明已结束：结束记录不存在且原训练进程已不在")
    if not rows and not finished:
        raise ValueError('training epoch duration cannot be established')
    latest = max((r['epoch'] for r in rows), default=0)
    durations = {}
    unavailable = []
    for epoch in (latest-1, latest):
        group = [r for r in rows if r['epoch'] == epoch]
        if not group:
            continue
        if group[0]['batch_idx'] != 0:
            if epoch == latest and not finished:
                raise ValueError('current epoch start absent from bounded timing tail')
            unavailable.append(epoch)
            continue
        begin = group[0]['end_s'] - group[0]['batch_s'] - group[0]['before_batch_s']
        end = max(r['end_s'] for r in group)
        if epoch == latest and not finished:
            end = max(end, time.monotonic())
        seconds = end - begin
        if not finished and (seconds < 0 or seconds > 1800):
            error = TrainingEpochPause if seconds > 1800 else ValueError
            raise error(f'third-seed training epoch {epoch} exceeds 30 minutes or invalid clock: {seconds}s')
        durations[str(epoch)] = seconds
    return dict(path=str(path), epochs_seconds=durations, terminal_record_exists=terminal_exists,
                training_pid=588710, training_process_present=process_present, training_finished=finished,
                epoch_start_unavailable=unavailable,
                sampled_at=now(), polling_interval_seconds=5)
cfg={'desktop': {'free_bytes': 80000000000, 'python': 'C:\\Users\\12254\\AppData\\Local\\Programs\\Python\\Python39\\python.exe', 'ssh': 'C:\\Windows\\System32\\OpenSSH\\ssh.exe', 'target': 'thsxw@10.4.42.241'}, 'free_bytes': 1000000000000, 'launch': {'python': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'}, 'training_watch': {'end_record': '/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/runs/84282ba2af3d479da07b27cf86a78bc9/run_end_record.json', 'format': 'train_entry.py on_train_batch_end monotonic timing, batch_idx 0 establishes epoch start', 'interval_seconds': 5, 'max_epoch_seconds': 1800, 'path': '/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/runs/84282ba2af3d479da07b27cf86a78bc9/timing_rank0.jsonl'}, 'transport': {'ack_wait_hours': 24, 'heartbeat_seconds': 60, 'poll_seconds': 30, 'reconnect_seconds': 60}}

root=Path('/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01')
print('READONLY_CLOCK '+now(),flush=True)
print('INTERPRETER '+json.dumps(dict(executable=sys.executable,version=sys.version,numpy=numpy.__version__,h5py=h5py.__version__)),flush=True)
assert Path(sys.executable).resolve()==Path(cfg['launch']['python']).resolve()
"""S8 read-only prepared-state checks. The generated probe embeds this source and the bound S7 rows."""
import stat
import re
import tarfile
import io
from pathlib import Path

CASE_SCRIPTS=('p14_common.py','p14_runtime.py','p14_roles.py','p14_entry.py','p14_writer.py','fixture_distinct_scorers.py','f4_hooks.py','f4_witness.py','p14_compare.py','f4_main_auth.py','f4_main_driver.py','cl822_scope.py','check_main.py')

def require(ok, reason):
    if not ok: raise ValueError(reason)

def json_bytes(obj):
    return (json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode('utf8')

def checked_path(base,path):
    path=Path(path)
    require(path.is_absolute() and path.is_relative_to(base) and path.resolve(strict=True)==path,
            'non-canonical synthetic member '+str(path))
    require(stat.S_ISREG(path.lstat().st_mode),'member not regular '+str(path))
    return path

def hash_file(base,path):
    path=checked_path(base,path)
    out=hashlib.sha256()
    with path.open('rb') as stream:
        for data in iter(lambda:stream.read(1<<20),b''):
            out.update(data)
    return out.hexdigest()

def equal(want, got, label):
    if got!=want: raise ValueError(label+': expected '+str(want)+' observed '+str(got))

def initial_children(label,observed):
    expected=set(CASE_SCRIPTS)|{'amendment04','inputs','amendment04_deploy.tar','CODE_FREEZE_CL286_AMENDMENT_04.md','REPORT_CL286.md','SYNTHETIC_NOT_RESULTS.txt','PREPARED.json','fixture_bindings.json'}
    equal(expected,observed,'no launch/run/main/observation evidence at '+label)

def process_disposition(pid,ident,last_write):
    if ident is None:
        return 'pid_absent'
    require(ident.get('state') not in (None,'unknown'),'unknown owned-preparer identity at '+str(pid))
    if ident['started_epoch']>last_write+2:
        return 'pid_reused_after_scope_write'
    raise ValueError('recorded preparation PID remains present/ambiguous: '+str(pid))

def names_below(directory):
    require(directory.is_dir() and directory.resolve(strict=True)==directory,'untrusted directory '+str(directory))
    return {item.name for item in directory.iterdir()}

def exact_subdirectories(base,keys):
    branches={}
    for key in keys:
        parts=Path(key).parts
        for end in range(1,len(parts)):
            branches.setdefault(parts[:end],set()).add(parts[end])
    for parts,names in sorted(branches.items()):
        equal(names,names_below(base.joinpath(*parts)),'prepared directory entries '+str(base.joinpath(*parts)))

def preparation_processes(root,logs):
    # All eight processes call install_scope(ROOT) before any preparation action.
    # PIDs are taken from that native record. No other process is searched.
    equal(8,len(logs),'one preparer plus seven children')
    require(not names_below(root/'preparation_records'),'unexpected artifact in preparation_records')
    result=[]
    for name in sorted(logs):
        path=checked_path(root,root/name)
        require(path.stat().st_uid==os.getuid() and path.stat().st_size>0,'empty/unowned preparation scope')
        pid=int(re.fullmatch(r'CL822_SCOPE_([1-9][0-9]*)\.jsonl',name)[1])
        ident=process_identity(pid,include_command=False)
        status=process_disposition(pid,ident,path.stat().st_mtime)
        result.append(dict(pid=pid,disposition=status))
    return result

def verify_case(root, row, payload):
    name=row['case'];case=root/'cases'/name
    equal(str(case),row['root'],'case root')
    files=set(row['members'])
    code_names={n.removeprefix('amendment04/') for n in files if n.startswith('amendment04/')}
    seen=names_below(case)
    if name=='F4a':
        extras={'truth_run_01','.cl286_startup','F4_OBSERVATIONS.jsonl','ROLE_SPAWNS.jsonl'}
        require(extras<=seen,'missing prior artifacts')
        scopes={s for s in seen if re.fullmatch(r'CL822_SCOPE_[1-9][0-9]*\.jsonl',s)}
        require(bool(scopes),'missing native scope')
        for s in scopes: checked_path(case,case/s)
        initial_children(name,seen-extras-scopes)
        run=case/'truth_run_01'
        equal({'0001.json'},names_below(run/'launches'),'exact generation history')
        old_launch=json.loads(checked_path(case,run/'launch.json').read_bytes())
        equal({old_launch['request']+'.json'},names_below(run/'launch_requests'),'exact nonce history')
    else:
        initial_children(name,seen)
    exact_subdirectories(case,files)
    equal(json_bytes(row),checked_path(case,case/'PREPARED.json').read_bytes(),'prepared receipt '+name)
    for member,digest in row['members'].items():
        equal(digest,hash_file(case,case/member),'prepared member '+name+'/'+member)
    for entry in CASE_SCRIPTS:
        equal(payload[entry],hash_file(case,case/entry),'installed case script '+entry)
    equal('S6 synthetic fixture only\n',(case/'SYNTHETIC_NOT_RESULTS.txt').read_text(encoding='utf8'),'synthetic marker')
    freeze=checked_path(case,case/'CODE_FREEZE_CL286_AMENDMENT_04.md')
    equal(row['freeze_sha256'],hash_file(case,freeze),'freeze')
    mark='\n'+chr(96)*3+'json\n'
    require(freeze.read_text(encoding='utf8').count(mark)==1,'nonunique freeze')
    freeze_meta=json.loads(freeze.read_text(encoding='utf8').split(mark)[1].split('\n'+chr(96)*3)[0])
    archive=checked_path(case,case/'amendment04_deploy.tar')
    equal(freeze_meta['package_sha256'],hash_file(case,archive),'deployed tar')
    equal(freeze_meta['manifest_sha256'],hash_file(case,case/'amendment04/manifest.json'),'code manifest')
    with tarfile.open(archive,'r:') as tf:
        items=tf.getmembers()
        require(len(items)==len(code_names) and {i.name for i in items}==code_names and all(i.isfile() for i in items),'deploy archive member set')
        for i in items:
            equal(row['members']['amendment04/'+i.name],hashlib.sha256(tf.extractfile(i).read()).hexdigest(),'deploy member '+i.name)
    equal(str(case/'fixture_bindings.json'),row['bindings_path'],'binding destination')
    equal(row['bindings_sha256'],hash_file(case,Path(row['bindings_path'])),'binding digest')
    bindings=json.loads((case/'fixture_bindings.json').read_bytes())
    equal(row['freeze_sha256'],bindings['freeze_sha256'],'binding freeze')
    for item in bindings['files'].values():
        equal(item['sha256'],hash_file(case,Path(item['path'])),'synthetic binding '+item['path'])
    cfg=json.loads((case/'amendment04/config.json').read_bytes())
    equal(str(case/'truth_run_01'),cfg['paths']['run'],'case run binding')
    equal(str(case),cfg['launch']['work'],'case work path')
    for p in (Path(cfg['paths']['data']),case):
        require(p.resolve(strict=True)==p and p.is_relative_to(case) and shutil.disk_usage(p).free>=cfg['free_bytes'],'actual capacity for '+str(p))
    for n in ('cl286_truth.py','cl286_runtime.py'):
        equal(row['members']['amendment04/'+n],payload[row['version']+'/'+n],'candidate source '+n)
    print('PREPARED_CASE '+json.dumps(dict(case=name,version=row['version'],members=len(files),bindings=len(bindings['files']),launch_evidence=('capacity_refused generation 1' if name=='F4a' else 'absent'),package=freeze_meta['package_sha256'])),flush=True)

def verify_prepared(root, evidence):
    require(root.is_dir() and root.resolve(strict=True)==root,'wrong prepared bundle')
    equal(evidence['approval_sha256'],hash_file(root,root/'APPROVAL.json'),'original approval bytes')
    equal(evidence['payload_manifest_sha256'],hash_file(root,root/'PAYLOAD_MANIFEST.json'),'original payload manifest bytes')
    approval=json.loads((root/'APPROVAL.json').read_bytes())
    equal(evidence['payload_manifest_sha256'],approval['payload_manifest_sha256'],'approved manifest')
    manifest=json.loads((root/'PAYLOAD_MANIFEST.json').read_bytes())
    exact_subdirectories(root,manifest)
    for member,expected in sorted(manifest.items()):
        equal(expected,hash_file(root,root/member),'payload '+member)
    names=names_below(root)
    logs={n for n in names if re.fullmatch(r'CL822_SCOPE_[1-9][0-9]*\.jsonl',n)}
    expected_names={m.split('/')[0] for m in manifest}|{'PAYLOAD_MANIFEST.json','APPROVAL.json','cases','preparation_records'}
    equal(expected_names,names-logs,'prepared bundle children')
    dispositions=preparation_processes(root,logs)
    rows=evidence['cases']
    equal({row['case'] for row in rows},names_below(root/'cases'),'seven case roots')
    for row in rows:
        verify_case(root,row,manifest)
    print('PREPARED_BUNDLE '+json.dumps(dict(approval_sha256=evidence['approval_sha256'],manifest_sha256=evidence['payload_manifest_sha256'],members=len(manifest),preparer_processes=dispositions,verified_cases=len(rows))),flush=True)

EXPECTED_PREPARED = {'source_sha256': 'f66dd480e15b25696b8c5221fed1e968f9f8788002abccc594938684e5bca5b4', 'approval_sha256': '6d893bc25a20fc47552c58fcb43b9e1dffcdf430a491ccd7eab4266a4db32175', 'payload_manifest_sha256': '83769da05ec04247ca903166626181d625238d022f9d4900568473d52dc5610b', 'cases': [{'case': 'F4a', 'root': '/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4a', 'version': 'revision12', 'truth_sha256': 'b1895272994c4111a41b0505afc02916720c05e9b935a0ce6533245698922611', 'runtime_sha256': '92c43a51b62b508460823b2134fc10d0065d65eb12fe991e07c49e3e0c9ad37d', 'freeze_sha256': '56b8b8bdab8f1045cffff21c991685a177028c7d3c5a4b1eec38ab62409bbba8', 'bindings_sha256': '09900e6b1872022030e049234aeda1fcd304ac19a2850003b7a3ed33536580ed', 'bindings_path': '/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4a/fixture_bindings.json', 'archive_sha256': '13990a79945e1c1943221e232f5df5b7249cb45aa3ee42350439715ecae37f75', 'members': {'amendment04/manifest.json': '70bfa23f357f139e75e1c083b09050e8b1f32847a98089ba6484c818ead92458', 'amendment04/cl286_analysis.py': 'c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e', 'amendment04/cl286_controller.py': 'c8317837ad017df42ad2447b65a0910e89626ea6540982311881202cec0734af', 'amendment04/cl286_runtime.py': '92c43a51b62b508460823b2134fc10d0065d65eb12fe991e07c49e3e0c9ad37d', 'amendment04/cl286_roles.py': '84085bbd13eadcb9ff911062c9f6d4e8566a3af6fe1e720d6bf5935fd0557aed', 'amendment04/cl286_preflight.py': '86f7af12dd702d8e36fc1297f6316014d99afc8d2c9729dcbcca30509587be85', 'amendment04/cl286_constructed.py': 'f3e2b60c72a1eef6fd42b6af4f46581ceff3b76da95b59b5ca2d01418a21d3ba', 'amendment04/cl286_truth.py': 'b1895272994c4111a41b0505afc02916720c05e9b935a0ce6533245698922611', 'amendment04/config.json': '996739b441541f80b4bc8c79621274d6e903eae03fa07857c64d134e632a3c1d', 'amendment04/vendor/cl168_cross.py': 'ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902', 'amendment04/vendor/wrap_cl168.py': '2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301', 'amendment04/tests/test_capacity_revision12.py': '359fef8413b5f5ec1d402b90ffcfb5634d45d2033c81bc293119e24526886027', 'amendment04/tests/test_exit_evidence_revision11.py': 'ec6f972d9b75f4487e46e664e8022f3ee8caa17596368332c8aaee2e6bc03f66', 'amendment04/tests/test_child_exit_revision10.py': '000b1584555de6893817826b08796c4d897859705d8b65d4699c37aa3d815794', 'amendment04/tests/verify_release_revision01.py': 'a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4', 'amendment04/tests/release_revision01.py': '133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4', 'amendment04/authority/SPEC_CL286_AMENDMENT_01_v1_0.md': 'c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85', 'amendment04/authority/CODE_FREEZE_CL286.md': 'c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f', 'amendment04/authority/RULINGS_2026-11-19_1658_addendum03_freeze.md': 'e95a1b7209e32dee3f93a5dea9d8f7744c15b96aeb61f3a26e12c49b7bdb2dfc', 'amendment04/authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md': 'ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504', 'CODE_FREEZE_CL286_AMENDMENT_04.md': '56b8b8bdab8f1045cffff21c991685a177028c7d3c5a4b1eec38ab62409bbba8', 'REPORT_CL286.md': 'a93b573e493b562245464114a153abb3d12d4494be957ea11c3ee6e6ccaec07f'}}, {'case': 'F4b', 'root': '/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4b', 'version': 'revision12', 'truth_sha256': 'b1895272994c4111a41b0505afc02916720c05e9b935a0ce6533245698922611', 'runtime_sha256': '92c43a51b62b508460823b2134fc10d0065d65eb12fe991e07c49e3e0c9ad37d', 'freeze_sha256': '2c6702658d8d9e914cba487e35ff9d90d688a8a8d7a94e12c2703bfc93e083a3', 'bindings_sha256': '18c42f75b073f346c1092cf60ee76b464d134f8d0c9579574f79aa9a9efe7367', 'bindings_path': '/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4b/fixture_bindings.json', 'archive_sha256': 'e770a9d5e2b5b2f5957432daf75d41d575aa60b0ff975c953b7a196f577523c1', 'members': {'amendment04/manifest.json': '6ccc37210ec2305ad2989cdf81b40d4350ad06850eb4473af9f63af52847875b', 'amendment04/cl286_analysis.py': 'c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e', 'amendment04/cl286_controller.py': 'c8317837ad017df42ad2447b65a0910e89626ea6540982311881202cec0734af', 'amendment04/cl286_runtime.py': '92c43a51b62b508460823b2134fc10d0065d65eb12fe991e07c49e3e0c9ad37d', 'amendment04/cl286_roles.py': '84085bbd13eadcb9ff911062c9f6d4e8566a3af6fe1e720d6bf5935fd0557aed', 'amendment04/cl286_preflight.py': '86f7af12dd702d8e36fc1297f6316014d99afc8d2c9729dcbcca30509587be85', 'amendment04/cl286_constructed.py': 'f3e2b60c72a1eef6fd42b6af4f46581ceff3b76da95b59b5ca2d01418a21d3ba', 'amendment04/cl286_truth.py': 'b1895272994c4111a41b0505afc02916720c05e9b935a0ce6533245698922611', 'amendment04/config.json': '26c1e1ab44823ced5ab9030fcb645bda6f5287d51e88029864a05c8b29d62697', 'amendment04/vendor/cl168_cross.py': 'ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902', 'amendment04/vendor/wrap_cl168.py': '2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301', 'amendment04/tests/test_capacity_revision12.py': '359fef8413b5f5ec1d402b90ffcfb5634d45d2033c81bc293119e24526886027', 'amendment04/tests/test_exit_evidence_revision11.py': 'ec6f972d9b75f4487e46e664e8022f3ee8caa17596368332c8aaee2e6bc03f66', 'amendment04/tests/test_child_exit_revision10.py': '000b1584555de6893817826b08796c4d897859705d8b65d4699c37aa3d815794', 'amendment04/tests/verify_release_revision01.py': 'a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4', 'amendment04/tests/release_revision01.py': '133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4', 'amendment04/authority/SPEC_CL286_AMENDMENT_01_v1_0.md': 'c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85', 'amendment04/authority/CODE_FREEZE_CL286.md': 'c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f', 'amendment04/authority/RULINGS_2026-11-19_1658_addendum03_freeze.md': 'e95a1b7209e32dee3f93a5dea9d8f7744c15b96aeb61f3a26e12c49b7bdb2dfc', 'amendment04/authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md': 'ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504', 'CODE_FREEZE_CL286_AMENDMENT_04.md': '2c6702658d8d9e914cba487e35ff9d90d688a8a8d7a94e12c2703bfc93e083a3', 'REPORT_CL286.md': 'a93b573e493b562245464114a153abb3d12d4494be957ea11c3ee6e6ccaec07f'}}, {'case': 'F4c', 'root': '/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4c', 'version': 'revision12', 'truth_sha256': 'b1895272994c4111a41b0505afc02916720c05e9b935a0ce6533245698922611', 'runtime_sha256': '92c43a51b62b508460823b2134fc10d0065d65eb12fe991e07c49e3e0c9ad37d', 'freeze_sha256': '6bd3047843595b2675b6b4317291ab5ec997a0851e74255cf0b4cc5914cc3043', 'bindings_sha256': 'e718cc3ad9c919cac9478e32d365505c62de5fd9c12d796a7b2939f2cd942d8c', 'bindings_path': '/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4c/fixture_bindings.json', 'archive_sha256': '6ad21a723e4492183a7d99f9de03c4ce6655cc2ba18d6d274d5d5da698429551', 'members': {'amendment04/manifest.json': '6451b4de0c8599381a73bbfc085c9a5bba109ffef24e435ac2d1c5d259305229', 'amendment04/cl286_analysis.py': 'c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e', 'amendment04/cl286_controller.py': 'c8317837ad017df42ad2447b65a0910e89626ea6540982311881202cec0734af', 'amendment04/cl286_runtime.py': '92c43a51b62b508460823b2134fc10d0065d65eb12fe991e07c49e3e0c9ad37d', 'amendment04/cl286_roles.py': '84085bbd13eadcb9ff911062c9f6d4e8566a3af6fe1e720d6bf5935fd0557aed', 'amendment04/cl286_preflight.py': '86f7af12dd702d8e36fc1297f6316014d99afc8d2c9729dcbcca30509587be85', 'amendment04/cl286_constructed.py': 'f3e2b60c72a1eef6fd42b6af4f46581ceff3b76da95b59b5ca2d01418a21d3ba', 'amendment04/cl286_truth.py': 'b1895272994c4111a41b0505afc02916720c05e9b935a0ce6533245698922611', 'amendment04/config.json': '5c0ad2dd29993da7f44e6c3902ac1bc3f16ca97276132412124df8cb16f1e6bf', 'amendment04/vendor/cl168_cross.py': 'ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902', 'amendment04/vendor/wrap_cl168.py': '2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301', 'amendment04/tests/test_capacity_revision12.py': '359fef8413b5f5ec1d402b90ffcfb5634d45d2033c81bc293119e24526886027', 'amendment04/tests/test_exit_evidence_revision11.py': 'ec6f972d9b75f4487e46e664e8022f3ee8caa17596368332c8aaee2e6bc03f66', 'amendment04/tests/test_child_exit_revision10.py': '000b1584555de6893817826b08796c4d897859705d8b65d4699c37aa3d815794', 'amendment04/tests/verify_release_revision01.py': 'a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4', 'amendment04/tests/release_revision01.py': '133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4', 'amendment04/authority/SPEC_CL286_AMENDMENT_01_v1_0.md': 'c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85', 'amendment04/authority/CODE_FREEZE_CL286.md': 'c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f', 'amendment04/authority/RULINGS_2026-11-19_1658_addendum03_freeze.md': 'e95a1b7209e32dee3f93a5dea9d8f7744c15b96aeb61f3a26e12c49b7bdb2dfc', 'amendment04/authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md': 'ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504', 'CODE_FREEZE_CL286_AMENDMENT_04.md': '6bd3047843595b2675b6b4317291ab5ec997a0851e74255cf0b4cc5914cc3043', 'REPORT_CL286.md': 'a93b573e493b562245464114a153abb3d12d4494be957ea11c3ee6e6ccaec07f'}}, {'case': 'F4d', 'root': '/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4d', 'version': 'revision12', 'truth_sha256': 'b1895272994c4111a41b0505afc02916720c05e9b935a0ce6533245698922611', 'runtime_sha256': '92c43a51b62b508460823b2134fc10d0065d65eb12fe991e07c49e3e0c9ad37d', 'freeze_sha256': '6a31bbf9bbfa05c86a764d9df45c38a1ae9444aa406f8194e3eaf8cfbab44c7f', 'bindings_sha256': '36867851612f01b734e8801bfbb32b68d3b9c0070261c7440aa5045e4a31de99', 'bindings_path': '/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4d/fixture_bindings.json', 'archive_sha256': '01252aba49c2b345f5bf2d2168e17eb0fc53b817e57ef53bc6a7ed1253dfcc30', 'members': {'amendment04/manifest.json': '7855d1674a4723ba31514fc0dafa857a326ea46a53d92aa1bd10cb06e6b696e8', 'amendment04/cl286_analysis.py': 'c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e', 'amendment04/cl286_controller.py': 'c8317837ad017df42ad2447b65a0910e89626ea6540982311881202cec0734af', 'amendment04/cl286_runtime.py': '92c43a51b62b508460823b2134fc10d0065d65eb12fe991e07c49e3e0c9ad37d', 'amendment04/cl286_roles.py': '84085bbd13eadcb9ff911062c9f6d4e8566a3af6fe1e720d6bf5935fd0557aed', 'amendment04/cl286_preflight.py': '86f7af12dd702d8e36fc1297f6316014d99afc8d2c9729dcbcca30509587be85', 'amendment04/cl286_constructed.py': 'f3e2b60c72a1eef6fd42b6af4f46581ceff3b76da95b59b5ca2d01418a21d3ba', 'amendment04/cl286_truth.py': 'b1895272994c4111a41b0505afc02916720c05e9b935a0ce6533245698922611', 'amendment04/config.json': 'b581e651fd5059deae4135a49928a7faaab55978c3db3312a519368dcfe15051', 'amendment04/vendor/cl168_cross.py': 'ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902', 'amendment04/vendor/wrap_cl168.py': '2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301', 'amendment04/tests/test_capacity_revision12.py': '359fef8413b5f5ec1d402b90ffcfb5634d45d2033c81bc293119e24526886027', 'amendment04/tests/test_exit_evidence_revision11.py': 'ec6f972d9b75f4487e46e664e8022f3ee8caa17596368332c8aaee2e6bc03f66', 'amendment04/tests/test_child_exit_revision10.py': '000b1584555de6893817826b08796c4d897859705d8b65d4699c37aa3d815794', 'amendment04/tests/verify_release_revision01.py': 'a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4', 'amendment04/tests/release_revision01.py': '133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4', 'amendment04/authority/SPEC_CL286_AMENDMENT_01_v1_0.md': 'c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85', 'amendment04/authority/CODE_FREEZE_CL286.md': 'c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f', 'amendment04/authority/RULINGS_2026-11-19_1658_addendum03_freeze.md': 'e95a1b7209e32dee3f93a5dea9d8f7744c15b96aeb61f3a26e12c49b7bdb2dfc', 'amendment04/authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md': 'ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504', 'CODE_FREEZE_CL286_AMENDMENT_04.md': '6a31bbf9bbfa05c86a764d9df45c38a1ae9444aa406f8194e3eaf8cfbab44c7f', 'REPORT_CL286.md': 'a93b573e493b562245464114a153abb3d12d4494be957ea11c3ee6e6ccaec07f'}}, {'case': 'F4e', 'root': '/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4e', 'version': 'revision12', 'truth_sha256': 'b1895272994c4111a41b0505afc02916720c05e9b935a0ce6533245698922611', 'runtime_sha256': '92c43a51b62b508460823b2134fc10d0065d65eb12fe991e07c49e3e0c9ad37d', 'freeze_sha256': '759db3fcd49262ae63d6aac9165380ffbd58745059eaf9391dee98f0feb4f9fb', 'bindings_sha256': '1351246742bd7716283786d6ee24d7de0ce933f287e66499108fb4e130fcd9e2', 'bindings_path': '/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4e/fixture_bindings.json', 'archive_sha256': '63f79bc66fd9bce2b6a96fad4662a19ae7f790daf33ec27a41beab5a5798b9cf', 'members': {'amendment04/manifest.json': 'eb62f83f1e4cb88f5a19263ee6a51608fc8c5b58471cf8251e25638ce56e967c', 'amendment04/cl286_analysis.py': 'c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e', 'amendment04/cl286_controller.py': 'c8317837ad017df42ad2447b65a0910e89626ea6540982311881202cec0734af', 'amendment04/cl286_runtime.py': '92c43a51b62b508460823b2134fc10d0065d65eb12fe991e07c49e3e0c9ad37d', 'amendment04/cl286_roles.py': '84085bbd13eadcb9ff911062c9f6d4e8566a3af6fe1e720d6bf5935fd0557aed', 'amendment04/cl286_preflight.py': '86f7af12dd702d8e36fc1297f6316014d99afc8d2c9729dcbcca30509587be85', 'amendment04/cl286_constructed.py': 'f3e2b60c72a1eef6fd42b6af4f46581ceff3b76da95b59b5ca2d01418a21d3ba', 'amendment04/cl286_truth.py': 'b1895272994c4111a41b0505afc02916720c05e9b935a0ce6533245698922611', 'amendment04/config.json': '26d4d2feae8d36faef9e97d3d7836626939507fa4a9b4558801a41eea772a609', 'amendment04/vendor/cl168_cross.py': 'ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902', 'amendment04/vendor/wrap_cl168.py': '2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301', 'amendment04/tests/test_capacity_revision12.py': '359fef8413b5f5ec1d402b90ffcfb5634d45d2033c81bc293119e24526886027', 'amendment04/tests/test_exit_evidence_revision11.py': 'ec6f972d9b75f4487e46e664e8022f3ee8caa17596368332c8aaee2e6bc03f66', 'amendment04/tests/test_child_exit_revision10.py': '000b1584555de6893817826b08796c4d897859705d8b65d4699c37aa3d815794', 'amendment04/tests/verify_release_revision01.py': 'a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4', 'amendment04/tests/release_revision01.py': '133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4', 'amendment04/authority/SPEC_CL286_AMENDMENT_01_v1_0.md': 'c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85', 'amendment04/authority/CODE_FREEZE_CL286.md': 'c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f', 'amendment04/authority/RULINGS_2026-11-19_1658_addendum03_freeze.md': 'e95a1b7209e32dee3f93a5dea9d8f7744c15b96aeb61f3a26e12c49b7bdb2dfc', 'amendment04/authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md': 'ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504', 'CODE_FREEZE_CL286_AMENDMENT_04.md': '759db3fcd49262ae63d6aac9165380ffbd58745059eaf9391dee98f0feb4f9fb', 'REPORT_CL286.md': 'a93b573e493b562245464114a153abb3d12d4494be957ea11c3ee6e6ccaec07f'}}, {'case': 'F4old', 'root': '/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old', 'version': 'revision11', 'truth_sha256': 'eacdf27403bff7cb0b0f93ddb5e535b8c004d78b68ef01e7b92c4a6b15c22eed', 'runtime_sha256': 'd1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f', 'freeze_sha256': '5c4972422683bac4829c5ad40fb241792d6693a012d469d1b5bb5e25633b34d9', 'bindings_sha256': '2699a6a41fad562cf04a6d9df720ebb9fed906ee2cd7902e84c988ea272695af', 'bindings_path': '/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4old/fixture_bindings.json', 'archive_sha256': '65f0e34edc9b52cfe9423fa91dd7cf25479f33308514a0b34ed074548b3fa6dc', 'members': {'amendment04/manifest.json': 'df45a1d029b572cc947f54b430725805b10a2132e50e8fbef4e6c852078ea9d4', 'amendment04/cl286_analysis.py': 'c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e', 'amendment04/cl286_controller.py': 'c8317837ad017df42ad2447b65a0910e89626ea6540982311881202cec0734af', 'amendment04/cl286_runtime.py': 'd1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f', 'amendment04/cl286_roles.py': '84085bbd13eadcb9ff911062c9f6d4e8566a3af6fe1e720d6bf5935fd0557aed', 'amendment04/cl286_preflight.py': '86f7af12dd702d8e36fc1297f6316014d99afc8d2c9729dcbcca30509587be85', 'amendment04/cl286_constructed.py': 'f3e2b60c72a1eef6fd42b6af4f46581ceff3b76da95b59b5ca2d01418a21d3ba', 'amendment04/cl286_truth.py': 'eacdf27403bff7cb0b0f93ddb5e535b8c004d78b68ef01e7b92c4a6b15c22eed', 'amendment04/config.json': '764ae25907a911c8432d31e8c62f742d260b7fb2665458833547bb2ed5b49697', 'amendment04/vendor/cl168_cross.py': 'ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902', 'amendment04/vendor/wrap_cl168.py': '2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301', 'amendment04/tests/test_exit_evidence_revision11.py': 'ec6f972d9b75f4487e46e664e8022f3ee8caa17596368332c8aaee2e6bc03f66', 'amendment04/tests/test_child_exit_revision10.py': '000b1584555de6893817826b08796c4d897859705d8b65d4699c37aa3d815794', 'amendment04/tests/verify_release_revision01.py': 'a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4', 'amendment04/tests/release_revision01.py': '133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4', 'amendment04/authority/SPEC_CL286_AMENDMENT_01_v1_0.md': 'c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85', 'amendment04/authority/CODE_FREEZE_CL286.md': 'c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f', 'amendment04/authority/RULINGS_2026-11-19_1658_addendum03_freeze.md': 'e95a1b7209e32dee3f93a5dea9d8f7744c15b96aeb61f3a26e12c49b7bdb2dfc', 'amendment04/authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md': 'ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504', 'CODE_FREEZE_CL286_AMENDMENT_04.md': '5c4972422683bac4829c5ad40fb241792d6693a012d469d1b5bb5e25633b34d9', 'REPORT_CL286.md': 'a93b573e493b562245464114a153abb3d12d4494be957ea11c3ee6e6ccaec07f'}}, {'case': 'F4main', 'root': '/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4main', 'version': 'revision12', 'truth_sha256': 'b1895272994c4111a41b0505afc02916720c05e9b935a0ce6533245698922611', 'runtime_sha256': '92c43a51b62b508460823b2134fc10d0065d65eb12fe991e07c49e3e0c9ad37d', 'freeze_sha256': '121880ce9168f32683499ea273d1a06601e86328cd67673e9a2a305dc8bfeacf', 'bindings_sha256': '4436b422f2f0b0237eb5289e1e2c3c4bd6b636c6991ebbd568c0b204043947e1', 'bindings_path': '/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4main/fixture_bindings.json', 'archive_sha256': 'cf68319ed7e1389e51dcc3b55bea6c50b1eb6c3e7736bdf779f23ece0f636aa3', 'members': {'amendment04/manifest.json': '35d4ced4d4088ec8d9e6f1e4c23e6b2ed63b5fd4fc2bda3f9ac47fe0a0b5b827', 'amendment04/cl286_analysis.py': 'c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e', 'amendment04/cl286_controller.py': 'c8317837ad017df42ad2447b65a0910e89626ea6540982311881202cec0734af', 'amendment04/cl286_runtime.py': '92c43a51b62b508460823b2134fc10d0065d65eb12fe991e07c49e3e0c9ad37d', 'amendment04/cl286_roles.py': '84085bbd13eadcb9ff911062c9f6d4e8566a3af6fe1e720d6bf5935fd0557aed', 'amendment04/cl286_preflight.py': '86f7af12dd702d8e36fc1297f6316014d99afc8d2c9729dcbcca30509587be85', 'amendment04/cl286_constructed.py': 'f3e2b60c72a1eef6fd42b6af4f46581ceff3b76da95b59b5ca2d01418a21d3ba', 'amendment04/cl286_truth.py': 'b1895272994c4111a41b0505afc02916720c05e9b935a0ce6533245698922611', 'amendment04/config.json': '7fcb229cd7925b6897bdcfcf6c757368de62862467fd52bfe627b8c5cd6adaa5', 'amendment04/vendor/cl168_cross.py': 'ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902', 'amendment04/vendor/wrap_cl168.py': '2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301', 'amendment04/tests/test_capacity_revision12.py': '359fef8413b5f5ec1d402b90ffcfb5634d45d2033c81bc293119e24526886027', 'amendment04/tests/test_exit_evidence_revision11.py': 'ec6f972d9b75f4487e46e664e8022f3ee8caa17596368332c8aaee2e6bc03f66', 'amendment04/tests/test_child_exit_revision10.py': '000b1584555de6893817826b08796c4d897859705d8b65d4699c37aa3d815794', 'amendment04/tests/verify_release_revision01.py': 'a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4', 'amendment04/tests/release_revision01.py': '133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4', 'amendment04/authority/SPEC_CL286_AMENDMENT_01_v1_0.md': 'c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85', 'amendment04/authority/CODE_FREEZE_CL286.md': 'c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f', 'amendment04/authority/RULINGS_2026-11-19_1658_addendum03_freeze.md': 'e95a1b7209e32dee3f93a5dea9d8f7744c15b96aeb61f3a26e12c49b7bdb2dfc', 'amendment04/authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md': 'ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504', 'CODE_FREEZE_CL286_AMENDMENT_04.md': '121880ce9168f32683499ea273d1a06601e86328cd67673e9a2a305dc8bfeacf', 'REPORT_CL286.md': 'a93b573e493b562245464114a153abb3d12d4494be957ea11c3ee6e6ccaec07f'}}]}
verify_prepared(root,EXPECTED_PREPARED)
free=shutil.disk_usage(root.parent).free
print('CAPACITY '+json.dumps(dict(path=str(root.parent),observed=free,expected_minimum=cfg['free_bytes'])),flush=True)
assert free>=cfg['free_bytes']
assert os.getpriority(os.PRIO_PROCESS,0)==19
assert all(os.environ.get(k)=='1' for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'))
reference=root.parent/'cl558_p2_01'
for role in ['A1','A2','A3']+[p+str(i) for i in range(1,7) for p in ('B','C')]:
    ref=reference/'truth_run_01'/(role+'.result.json')
    value=json.loads(ref.read_bytes());path=Path(value['path']).resolve()
    assert path.is_relative_to(reference.resolve()) and path.is_file()
    assert hashlib.sha256(path.read_bytes()).hexdigest()==value['sha256']
assert (reference/'truth_run_01/REPORT_CL286.md').is_file()
print('TRAINING_WATCH '+json.dumps(training_epoch_check(cfg)),flush=True)
print('READONLY_PRECONDITIONS_PASS',flush=True)

"""Observe native checkpoint eligibility and role outputs in the fresh synthetic case."""
from pathlib import Path
import hashlib
import json
import sys
import time
root=Path('/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4a')
sys.modules.pop('cl286_truth',None)
sys.path.insert(0,str(root))
sys.path.insert(0,str(root/'amendment04'))
from p14_common import approval,install_io_guard

def main():
    approval()
    # Fresh observation uses no scope writer.
    install_io_guard(root)
    import cl286_truth as t
    run=root/'truth_run_01'
    term=t.load(run/'terminal.json')
    launch=t.load(run/'launch.json')
    assert term['generation']==launch['generation'] and term['run_id']==launch['run_id']=='truth_run_01'
    attempts=[]
    for _ in range(20):
        status=dict(pid=t.same_process(launch),group=t.group_present(launch),starter=t.starter_present(run,launch))
        attempts.append(status)
        if not any(status.values()):break
        time.sleep(1)
    assert not any(status.values()),attempts
    assert Path(t.__file__).resolve()==root/'amendment04/cl286_truth.py'
    from cl286_runtime import __file__ as runtime_file
    assert Path(runtime_file).resolve()==root/'amendment04/cl286_runtime.py'
    source={k:t.digest(root/'amendment04'/k) for k in ('cl286_truth.py','cl286_runtime.py','manifest.json')}
    roles=['A1','A2','A3']+[r+str(i) for i in range(1,7) for r in ('B','C')]
    evidence={}
    for role in roles:
        stem='%03d_%s'%(t.FileJournal.sequence(role),role)
        paths={k:run/(role+'.'+k+'.json') for k in ('draft','opened','actual','interrupted','acknowledged')}
        paths.update(envelope=run/'journal'/(stem+'.receipt.json'),ack=run/'journal'/(stem+'.ack.json'))
        row={k:hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None for k,p in paths.items()}
        if row['actual']:
            doc=t.load(paths['actual']);row.update(status=doc['status'],opens=doc['opens'],closes=doc['closes'])
        if row['actual']:
            row['payload']=doc
            row['envelope_record']=t.load(paths['envelope']) if row['envelope'] else None
            row['ack_record']=t.load(paths['ack']) if row['ack'] else None
            row['acknowledged_record']=t.load(paths['acknowledged']) if row['acknowledged'] else None
            reference=run/(role+'.result.json'); ref=t.load(reference)
            p=Path(ref['path'])
            assert p.resolve().is_relative_to(root) and p==p.resolve()
            row['reference_digest']=t.digest(reference);row['reduced_digest']=t.digest(p)
            assert ref['role']==role and ref['sha256']==doc['resume_result_sha256']==row['reduced_digest']
        if row['ack']:
            row['number']=t.load(paths['ack'])['acknowledgement']['number']
        if role=='A2' and row['actual']:
            reference=run/'A2.result.json'
            obj=t.load(reference)
            data=Path(obj['path'])
            assert data.is_relative_to(root) and not data.is_symlink()
            row.update(three=[data.stat().st_size,reference.stat().st_size,paths['actual'].stat().st_size],raw=doc.get('raw_gains'))
        evidence[role]=row
    file=root/'F4_OBSERVATIONS.jsonl'
    observations=[json.loads(line) for line in file.read_text().splitlines()] if file.exists() else []
    spawns=[json.loads(line)['role'] for line in (root/'ROLE_SPAWNS.jsonl').read_text().splitlines()]
    cfg=t.load(root/'amendment04/config.json')
    data=Path(cfg['paths']['data']).resolve()
    assert data.is_relative_to(root)
    first=data/'N2'/t.AN.SEEDS[0]/'0'
    archived=list(first.glob('cross_attempt_history/*/staging/F4_PARTIAL.txt'))
    for p in archived:assert p.resolve().is_relative_to(root)
    archive_digests=[t.digest(p) for p in archived]
    partial=first/'staging/F4_PARTIAL.txt'
    attempts_files=sorted((run/'cross_1.attempts').glob('*.json'))
    attempt_digests=[t.digest(p) for p in attempts_files]
    cross1=t.load(run/'cross_1.completed.json') if (run/'cross_1.completed.json').is_file() else None
    checks=sorted(p.name for p in run.glob('cross_*.completed.json'))
    print('F4_WITNESS '+json.dumps(dict(terminal=term,launch=launch,source=source,archive_digests=archive_digests,partial_digest=t.digest(partial) if partial.is_file() else None,attempt_digests=attempt_digests,cross1=cross1,exit_checks=attempts,roles=evidence,spawns=spawns,observations=observations,crosses=checks,archived=[str(p) for p in archived],report_sha=t.digest(run/'REPORT_CL286.md') if (run/'REPORT_CL286.md').is_file() else None)),flush=True)
if __name__=='__main__':main()

print('S9_FRESH_PRECONDITIONS_PASS',flush=True)
