"""Build the CL829 auto-resume package from the manual recovery files (PC side; writes only under this package).

Produces (new files, exclusive create):
  out/INIT_production_a0012.json   initial supervisor state for the live attempt a0012 (deployment input)
  out/INIT_dryrun_a0011.json       state for the read-only server replay of the a0011 -> a0012 transition
  deploy/dryrun_replay_a0011_r1.sh read-only replay on 241 (no writes, no launch)
  deploy/status_auto_resume_r1.sh  read-only status of a deployed supervisor
  deploy/deploy_auto_resume_r1.sh  deployment (PREPARED ONLY; run only after the owner's signature)
  out/BUILD_RECORD_r1.json         inputs and outputs with SHA-256
usage: python -B build_package.py [OUTPUT_ROOT]   (default: this package; a scratch root is used by the rehearsal)
"""
import base64, hashlib, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
T5 = PKG.parent
H = T5 / 'cl829_mtr_formal_training_entry/exec/handoff_20261206'
SSH = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log'
POINTER = T5 / 'cl829_mtr_formal_training_entry/exec/CURRENT_WOMD_241_NAS.json'
BASE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else PKG
OUT, DEPLOY = BASE / 'out', BASE / 'deploy'
SUPERVISOR = HERE / 'auto_resume_s06.py'
inputs = {}


def read(p):
    raw = Path(p).read_bytes()
    inputs[str(Path(p).relative_to(T5))] = hashlib.sha256(raw).hexdigest()
    return raw


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def text(p):
    return read(p).decode('utf-8')


def changed(a, b):
    a, b = a.split('\n'), b.split('\n')
    assert len(a) == len(b)
    return [i for i in range(len(a)) if a[i] != b[i]]


def files_of(rec, k):
    d = H / ('recovery%d' % k)
    return {'prepare': text(d / ('prepare_resume%d.py' % k)), 'driver': text(d / 'run_three_seeds_nas.py'),
            'stage': text(d / ('stage_and_prepare%d.sh' % k)), 'launch': text(d / ('launch_resume%d.sh' % k)),
            'verify': text(d / ('verify_progress%d.sh' % k)), 'read_current': text(d / 'read_current.sh')}


def last_step(stdout):
    lines = stdout.split('\n')
    i = lines.index('== step_log (last 3)')
    row = lines[i + 3]
    return {key: int(re.search('"%s":(\\d+)' % key, row).group(1)) for key in ('epoch', 'batch_idx', 'global_step')}


def failure_facts(restart_path, receipt_path, run_failed_attempt, config_sha, receipt_sha, stdout_path):
    restart = json.loads(read(restart_path))
    failure = restart['evidence']['failure']
    origin = json.loads(read(receipt_path))[0]['resume']
    assert failure['last_complete_checkpoint']['checkpoint_sha256'] == origin['sha256']
    assert origin['root_id'] == 'cl829-mtr-womd-s20261006-a%04d' % run_failed_attempt
    return {'attempt': run_failed_attempt, 'run_id': origin['run_id'], 'completed_epochs': failure['completed_epochs'],
            'global_step': origin['global_step'], 'checkpoint_path': origin['checkpoint'], 'checkpoint_sha256': origin['sha256'],
            'config_sha256': config_sha, 'receipt_sha256': receipt_sha,
            'last_step': last_step(text(stdout_path))}


def main():
    OUT.mkdir(exist_ok=True)
    DEPLOY.mkdir(exist_ok=True)
    f10, f11, f12 = files_of(None, 10), files_of(None, 11), files_of(None, 12)
    stage11_no_ps = '\n'.join(l for l in f11['stage'].split('\n') if not l.startswith('ps -o pid,etime,ni,rss,args -u thsxw'))
    ref_prod = {kind: changed(f11[kind] if kind != 'stage' else stage11_no_ps, f12[kind])
                for kind in ('prepare', 'driver', 'launch', 'verify', 'read_current')}
    ref_dry = {kind: changed(f10[kind], f11[kind]) for kind in ('prepare', 'driver', 'launch', 'verify', 'read_current')}
    assert ref_prod == ref_dry, (ref_prod, ref_dry)
    C10 = sha(read(H / 'recovery10/observed/6117/MTR_WOMD_S20261006_NAS.json'))
    R10 = sha(read(H / 'recovery10/observed/6117/TARGET_NAS_PARSE_RECEIPT.json'))
    C11 = sha(read(H / 'recovery11/observed/6151/MTR_WOMD_S20261006_NAS.json'))
    R11 = sha(read(H / 'recovery11/observed/6151/TARGET_NAS_PARSE_RECEIPT.json'))
    C12 = sha(read(H / 'recovery12/observed/6181/MTR_WOMD_S20261006_NAS.json'))
    R12 = sha(read(H / 'recovery12/observed/6181/TARGET_NAS_PARSE_RECEIPT.json'))
    D11, D12 = sha(f11['driver'].encode()), sha(f12['driver'].encode())
    a0010 = failure_facts(H / 'recovery11/observed/6151/restart_s20261006_nas.json',
                          H / 'recovery11/observed/6151/TARGET_NAS_PARSE_RECEIPT.json', 10, C10, R10,
                          SSH / '6150_10.4.42.241/stdout.txt')
    a0011 = failure_facts(H / 'recovery12/observed/6181/restart_s20261006_nas.json',
                          H / 'recovery12/observed/6181/TARGET_NAS_PARSE_RECEIPT.json', 11, C11, R11,
                          SSH / '6179_10.4.42.241/stdout.txt')
    assert 'Fourth CUDA launch-timeout interruption' in f11['prepare'] and 'Fifth CUDA launch-timeout interruption' in f12['prepare']
    pc = json.loads(read(POINTER))
    assert pc['active_attempt'] == 'cl829-mtr-womd-s20261006-a0012'
    pointer = dict((key, pc[key]) for key in ('active_attempt', 'active_seed', 'active_training_pid', 'server_serial_pid',
                                               'server_package_root', 'server_work_root', 'gpu_uuid', 'host',
                                               'last_complete_checkpoint', 'last_complete_epoch', 'last_failure',
                                               'historical_attempts_preserved', 'observed_utc', 'verified_last_step', 'status'))
    pointer['nas_archive_epochs_observed'] = pc['nas_new_publisher_production_publications_observed']
    pointer['source'] = 'PC live pointer CURRENT_WOMD_241_NAS.json sha %s at package build' % sha(read(POINTER))
    templates12 = dict((kind, sha(f12[kind].encode())) for kind in f12)
    init_prod = {'schema': 'cl829-auto-resume-init-v1', 'seed': 20261006,
                 'current': {'attempt': 12, 'config_sha256': C12, 'receipt_sha256': R12, 'driver_sha256': D12, 'ordinal_index': 4},
                 'previous_failure': a0011, 'templates': templates12, 'reference_changed_lines': ref_prod, 'pointer': pointer}
    init_dry = {'schema': 'cl829-auto-resume-init-v1', 'seed': 20261006,
                'current': {'attempt': 11, 'config_sha256': C11, 'receipt_sha256': R11, 'driver_sha256': D11, 'ordinal_index': 3},
                'previous_failure': a0010, 'templates': dict((kind, sha(f11[kind].encode())) for kind in f11),
                'reference_changed_lines': ref_dry}
    lv12 = text(H / 'recovery12/launch_verify12.sh')
    expected_dry = dict((kind, sha(f12[kind].encode())) for kind in f12)
    expected_dry['launch_verify'] = sha(lv12.encode())
    expected_dry['stage_text'] = f12['stage']
    sup = read(SUPERVISOR)
    compile(sup, 'auto_resume_s06.py', 'exec')
    out = {}

    def put(path, raw):
        with open(path, 'xb') as handle:
            handle.write(raw)
        out[str(Path(path).relative_to(BASE))] = sha(raw)

    def js(value):
        return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + '\n').encode('utf-8')

    put(OUT / 'INIT_production_a0012.json', js(init_prod))
    put(OUT / 'INIT_dryrun_a0011.json', js(init_dry))
    b64 = lambda raw: base64.b64encode(raw).decode()

    # ---------------- read-only replay on 241 (no writes, no launch)
    dry_payload = {'supervisor': b64(sup), 'init': init_dry,
                   'templates': dict((kind, b64(f11[kind].encode())) for kind in f11), 'expected': expected_dry}
    dry = """set -u
# CL829 auto-resume package: READ-ONLY replay of the a0011 -> a0012 transition with the supervisor's own code
# (fact gathering, rendering, document check). Nothing is written on 241, nothing is launched or signalled.
date -Iseconds
/usr/bin/python3 -I -S -B - <<'CL829_AUTO_DRYRUN'
import base64,json,sys
payload=json.loads(base64.b64decode(PAYLOAD_B64).decode('utf-8'))
src=base64.b64decode(payload['supervisor'])
assert __import__('hashlib').sha256(src).hexdigest()==SUP_SHA
ns={'__name__':'auto_resume_s06'}
exec(compile(src,'auto_resume_s06.py','exec'),ns)
templates=dict((k,base64.b64decode(v).decode('utf-8')) for k,v in payload['templates'].items())
try:
    report=ns['dryrun'](ns['Host'](),payload['init'],templates,payload['expected'])
    print('CL829_AUTO_DRYRUN',json.dumps(report,sort_keys=True),flush=True)
except ns['Stop'] as stop:
    print('CL829_AUTO_DRYRUN_STOP',json.dumps({'reason':stop.reason,'details':stop.details},sort_keys=True,default=str),flush=True)
CL829_AUTO_DRYRUN
echo CL829_AUTO_DRYRUN_END
""".replace('PAYLOAD_B64', repr(b64(js(dry_payload)))).replace('SUP_SHA', repr(sha(sup)))
    put(DEPLOY / 'dryrun_replay_a0011_r1.sh', dry.encode())

    # ---------------- read-only status of a deployed supervisor
    status = """set -u
# CL829 auto-resume: read-only status (supervisor state, live pointer, current attempt progress). No writes.
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
/usr/bin/python3 -I -S -B - <<'CL829_AUTO_STATUS'
import json,time
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241');state=root/'auto_resume_s06'
def read(p):return json.loads(p.read_bytes()) if p.is_file() else None
def alive(r):
    if not r:return None
    try:
        f=(Path('/proc')/str(r['pid'])/'stat').read_text().rsplit(')',1)[1].split()
        return f[19]==str(r['start_ticks'])
    except OSError:return False
out={'observed_utc':datetime.now(timezone.utc).isoformat(),'state_exists':state.is_dir()}
if state.is_dir():
    hb=state/'heartbeat.json'
    out.update(current=read(state/'CURRENT.json'),heartbeat=read(hb),heartbeat_age_s=time.time()-hb.stat().st_mtime if hb.is_file() else None,
        stopped=read(state/'STOPPED.json'),lock=read(state/'lock.json'),
        log_tail=[json.loads(l) for l in (state/'log.jsonl').read_bytes().splitlines()[-30:]] if (state/'log.jsonl').is_file() else [],
        records=sorted(p.name for p in (state/'records').glob('*.json')))
    out['supervisor_alive']=alive(out['lock'])
    cur=out['current'] or read(state/'INIT.json')['pointer']
    work=Path(cur['server_work_root']);attempt=cur['active_attempt']
    serial=read(work/'serial_launch.json');child=read(work/'s20261006/launch.json')
    item={'attempt':attempt,'serial_exit':read(work/'serial_exit.json'),'child_exit':read(work/'s20261006/exit.json'),
        'driver_alive':alive(serial),'child_alive':alive(child)}
    runs=list((root/'runs'/attempt/'runs').glob('*/step_log_rank0.jsonl'))
    if len(runs)==1:
        with runs[0].open('rb') as f:f.seek(max(0,runs[0].stat().st_size-8192));last=json.loads(f.read().splitlines()[-1])
        item.update(last_step={k:last[k] for k in ('epoch','batch_idx','global_step')},step_age_s=time.time()-runs[0].stat().st_mtime)
    out['progress']=item
print('CL829_AUTO_STATUS',json.dumps(out,sort_keys=True,default=str),flush=True)
CL829_AUTO_STATUS
echo CL829_AUTO_STATUS_END
"""
    put(DEPLOY / 'status_auto_resume_r1.sh', status.encode())

    # ---------------- deployment (PREPARED ONLY)
    files = {'auto_resume_s06.py': b64(sup), 'INIT.json': b64(js(init_prod))}
    names12 = {'prepare': 'prepare_resume12.py', 'driver': 'run_three_seeds_nas.py', 'stage': 'stage_and_prepare12.sh',
               'launch': 'launch_resume12.sh', 'verify': 'verify_progress12.sh', 'read_current': 'read_current.sh'}
    for kind, name in names12.items():
        files['attempts/a0012/' + name] = b64(f12[kind].encode())
    shas = dict((name, sha(base64.b64decode(v))) for name, v in files.items())
    deploy = """set -euo pipefail
umask 077
# CL829 auto-resume DEPLOYMENT. PREPARED ONLY: run only after the owner has signed the release.
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
df -B1 /home/thsxw/mtr_formal_241
/usr/bin/python3 -I -S -B - <<'CL829_AUTO_DEPLOY'
import base64,hashlib,json,os,shutil,subprocess,time
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241');state=root/'auto_resume_s06'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert not state.exists()
assert shutil.disk_usage(root).free>50*2**30
serial=json.loads((root/'fr12/serial_launch.json').read_bytes())
assert serial['parse_receipt_sha256']==__CL829_RECEIPT__ and serial['script_sha256']==__CL829_DRIVER__
assert not (root/'fr12/serial_exit.json').exists()
f=(Path('/proc')/str(serial['pid'])/'stat').read_text().rsplit(')',1)[1].split()
assert f[19]==str(serial['start_ticks'])
files=__CL829_FILES__
shas=__CL829_SHAS__
assert sha(root/'nas_cuda_recovery12/prepare_resume12.py')==shas['attempts/a0012/prepare_resume12.py']
assert sha(root/'nas_cuda_recovery12/run_three_seeds_nas.py')==shas['attempts/a0012/run_three_seeds_nas.py']
for d in (state,state/'attempts',state/'attempts/a0012',state/'records'):d.mkdir(mode=0o700)
for name,item in files.items():
    raw=base64.b64decode(item,validate=True);assert hashlib.sha256(raw).hexdigest()==shas[name]
    with (state/name).open('xb') as h:h.write(raw)
with (state/'supervisor_stdout.txt').open('xb') as o,(state/'supervisor_stderr.txt').open('xb') as e:
    proc=subprocess.Popen(['/usr/bin/python3','-I','-S','-B',str(state/'auto_resume_s06.py'),'run',str(state)],cwd='/home/thsxw',stdin=subprocess.DEVNULL,stdout=o,stderr=e,start_new_session=True)
record={'observed_utc':datetime.now(timezone.utc).isoformat(),'supervisor_pid':proc.pid,'files':shas,'release':__CL829_RELEASE__}
with (state/'deploy_record.json').open('x') as h:json.dump(record,h,indent=2,sort_keys=True)
print('CL829_AUTO_DEPLOYED',json.dumps(record,sort_keys=True),flush=True)
time.sleep(90)
def read(p):return json.loads(p.read_bytes()) if p.is_file() else None
print('CL829_AUTO_DEPLOY_READBACK',json.dumps({'heartbeat':read(state/'heartbeat.json'),'lock':read(state/'lock.json'),
    'stopped':read(state/'STOPPED.json'),'log':[json.loads(l) for l in (state/'log.jsonl').read_bytes().splitlines()] if (state/'log.jsonl').is_file() else []},sort_keys=True),flush=True)
CL829_AUTO_DEPLOY
echo CL829_AUTO_DEPLOY_END
""".replace('__CL829_RECEIPT__', repr(R12)).replace('__CL829_DRIVER__', repr(D12)).replace('__CL829_SHAS__', repr(shas)) \
        .replace('__CL829_RELEASE__', repr('FILLED_AFTER_SIGNATURE')).replace('__CL829_FILES__', repr(files))
    put(DEPLOY / 'deploy_auto_resume_r1.sh', deploy.encode())
    put(OUT / 'BUILD_RECORD_r1.json', js({'inputs': inputs, 'supervisor_sha256': sha(sup), 'reference_changed_lines': ref_prod,
                                          'reference_equal_for_10_11_and_11_12': True, 'outputs_before_this_record': dict(out)}))
    for name, value in sorted(out.items()):
        print(value, name)


if __name__ == '__main__':
    main()
