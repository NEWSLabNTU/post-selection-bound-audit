"""CPU stand-in rehearsal of auto_resume_142.py on 142 (no GPU, nothing of the formal runs is written).
Real: the watcher, derive_resume.py with the patched entry's own checks, the seed-07/08 launchers (as templates), the configuration of the
finished seed 06 run, its lineage, budget rows and copies of its epoch 3 and 4 checkpoints.  Stand-in: the training process
(standin_entry.py), nvidia-smi (a script answering for the case), the lab drive (a local folder).
usage: /usr/bin/python3 -I -S -B rehearse_resume.py --package DIR --work DIR [--only case,case]
Each case has its own root under --work; results go to --work/RESULTS.json and one line CASE ... per case."""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

R = Path('/tmp3/thsxw_mtr_formal')
ID = 'cl829-mtr-nuplan-s20261006'
SRC_CTRL, SRC_RUN = R / 'control' / ID, R / 'runs' / (ID + '-a0002')
SRC_CONFIG = SRC_CTRL / 'MTR_NUPLAN_S20261006_NAS_A0002.json'
TIMEOUT = ('AcceleratorError', 'CUDA error: the launch timed out and was terminated')
# case: (launcher template, first attempt's failure, behaviour of later attempts, fault put in)
CASES = {
    'timeout_once': ('07', TIMEOUT, {'a0003': 'train_to_end'}, None),
    'timeout_advance_oom': ('08', TIMEOUT, {'a0003': 'advance_then_timeout', 'a0004': 'oom_first_batch', 'a0005': 'train_to_end'}, None),
    'other_cause_ecc': ('08', ('AcceleratorError', 'CUDA error: uncorrectable ECC error encountered'), {}, None),
    'other_cause_nas': ('08', ('OSError', '[Errno 5] Input/output error'), {}, None),
    'other_cause_oom_mid_epoch': ('07', ('OutOfMemoryError', 'CUDA out of memory. Tried to allocate 1.00 GiB.'), {}, None),
    'other_cause_killed': ('07', None, {}, None),
    'process_alive': ('08', TIMEOUT, {}, 'alive'),
    'limit_used': ('08', TIMEOUT, {'a0003': 'timeout_no_checkpoint', 'a0004': 'timeout_no_checkpoint', 'a0005': 'timeout_no_checkpoint'}, None),
    'not_archived_no_event': ('08', TIMEOUT, {}, 'no_event'),
    'not_archived_bytes': ('08', TIMEOUT, {}, 'replica_bytes'),
    'not_archived_newer_file': ('07', TIMEOUT, {}, 'newer_file'),
    'no_checkpoint': ('07', TIMEOUT, {}, 'no_checkpoint'),
    'next_exists': ('07', TIMEOUT, {}, 'next_exists'),
    'no_release': ('08', TIMEOUT, {}, 'no_release'),
    'second_watcher': ('07', None, {}, 'second'),
}
SMI = '''#!/usr/bin/python3 -ISB
import sys
from pathlib import Path
a = ' '.join(sys.argv[1:])
G0, G1 = 'GPU-d675772b-2b14-5155-8855-14786b425f58', 'GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe'
one = ('-i 1' in a) or (G1 in a)
if '-L' in sys.argv:
    print('GPU 0: NVIDIA A100-PCIE-40GB (UUID: %s)\\n  MIG 7g.40gb     Device  0: (UUID: MIG-1f985427-c4d5-5325-8248-9d6294931ce8)' % G0)
elif 'query-compute-apps' in a:
    sys.stdout.write(Path(__file__).resolve().parents[1].joinpath('gpu_apps').read_text())
elif 'uuid,pci.bus_id' in a:
    print((G1 + ', 00000001:01:00.0, NVIDIA A100-PCIE-40GB, Disabled, 1, 0') if one else (G0 + ', 00000000:01:00.0, NVIDIA A100-PCIE-40GB, Enabled, 1, [N/A]'))
else:
    print('1, 0' if one else '1, [N/A]')
'''


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def dump(path, value):
    Path(path).write_text(json.dumps(value, sort_keys=True, ensure_ascii=False), encoding='utf-8')
    return {'path': str(path), 'sha256': sha(path)}


def rows(path):
    return [json.loads(x) for x in Path(path).read_bytes().splitlines() if x.strip()]


def identity(pid):
    return {'pid': pid, 'start_ticks': Path('/proc', str(pid), 'stat').read_text().rsplit(')', 1)[1].split()[19], 'boot_id': Path('/proc/sys/kernel/random/boot_id').read_text().strip()}


def make_base(work):
    """Own copies of two checkpoints of the finished seed 06 run; the formal files are only read."""
    base = work / 'base'
    base.mkdir(parents=True)
    lineage = rows(SRC_RUN / 'RUN_LINEAGE.jsonl')
    run_id, epochs = lineage[0]['run_id'], {}
    for r in lineage[1:5]:
        epochs[r['epoch']] = {'row': r}
        if r['epoch'] >= 3:
            target = base / ('epoch%d.ckpt' % r['epoch'])
            shutil.copyfile(r['checkpoint_path'], target)
            shutil.copyfile(r['checkpoint_path'] + '.tensor_digests.json', str(target) + '.receipt')
            assert sha(target) == r['checkpoint_sha256']
            epochs[r['epoch']].update(file=str(target), receipt=str(target) + '.receipt')
    events = rows(SRC_RUN / 'runs' / run_id / 'run_events.jsonl')
    dump(base / 'base.json', {'run_id': run_id, 'start': lineage[0], 'epochs': epochs, 'budget': rows(SRC_RUN / 'runs' / run_id / 'budget_log.jsonl'),
                              'replica_events': [e for e in events if e.get('kind') == 'checkpoint_replica' and e['epoch'] <= 3]})
    return base


def build(work, pkg, name):
    ss, failure, behaviour, fault = CASES[name]
    c, base = work / name, json.loads((work / 'base/base.json').read_bytes())
    ctrl, run, job, nas = c / 'control' / ID, c / 'runs' / (ID + '-a0002'), c / 'control' / ID / ('runner-' + ID + '-a0002'), c / 'nas'
    native = run / 'runs' / base['run_id']
    for p in (ctrl, job, native, run / 'checkpoints', nas, c / 'bin', c / 'standin_entry'):
        p.mkdir(parents=True)
    (c / 'bin/nvidia-smi').write_text(SMI)
    (c / 'bin/nvidia-smi').chmod(0o755)
    (c / 'gpu_apps').write_text('')
    shutil.copyfile(pkg / 'tools/standin_entry.py', c / 'standin_entry/entry_launcher.py')
    dump(c / 'case.json', {'behaviour': behaviour, 'entry_resume': str(pkg / 'entry_resume'), 'base': str(work / 'base'), 'nas': str(nas)})
    # configuration: that of seed 06 a0002 with its output paths moved into the case
    doc = json.loads(SRC_CONFIG.read_bytes())
    v = doc['fields']
    app = json.loads(Path(v['formal_run_application']['value']['path']).read_bytes())
    mine, = [r for r in app['runs'] if r['run_identity'] == ID + '-a0002']
    mine.update(output_dir=str(run), controlled_stop={'control_path': str(ctrl / 'controlled_stop.json')})
    v['formal_run_application']['value'] = dump(ctrl / 'application.json', app)
    v['output_dir']['value'], v['controlled_stop']['value'] = mine['output_dir'], mine['controlled_stop']
    config = dump(ctrl / 'MTR_NUPLAN_S20261006_STANDIN.json', doc)
    # the first attempt's records
    last, lineage = None, [base['start']]
    for n in ([] if fault == 'no_checkpoint' else [1, 2, 3]):
        r = dict(base['epochs'][str(n)]['row'])
        ck = run / 'checkpoints' / Path(r['checkpoint_path']).name
        r['checkpoint_path'] = str(ck)
        lineage.append(r)
        last = {k: r[k] for k in ('epoch', 'checkpoint_path', 'checkpoint_sha256', 'global_step')}
    (run / 'RUN_LINEAGE.jsonl').write_text(''.join(json.dumps(r, sort_keys=True, ensure_ascii=False) + '\n' for r in lineage), encoding='utf-8')
    events = []
    if last:
        e, rep = base['epochs']['3'], nas / (ck.name + '.replica')
        os.link(e['file'], ck)
        if fault == 'replica_bytes':
            shutil.copyfile(e['file'], rep)
            with open(rep, 'r+b') as h:
                h.seek(1 << 20)
                b = h.read(1)
                h.seek(1 << 20)
                h.write(bytes([b[0] ^ 1]))
        else:
            os.link(e['file'], rep)
        for p in (ck, rep):
            dump(str(p) + '.tensor_digests.json', dict(json.loads(Path(e['receipt']).read_bytes()), checkpoint=str(ck), replica=str(rep)))
        for x in base['replica_events']:
            if x['epoch'] == 3 and fault == 'no_event':
                continue
            events.append(dict(x, checkpoint_replica=str(rep) if x['epoch'] == 3 else x['checkpoint_replica']))
    if fault == 'newer_file':
        (run / 'checkpoints/epoch=004-b0.ckpt').write_bytes(b'x')
    if failure:
        events.append({'kind': 'run_failed', 'type': failure[0], 'message': failure[1], 'completed_epochs': last['epoch'] if last else 0, 'last_complete_checkpoint': last})
    (native / 'run_events.jsonl').write_text(''.join(json.dumps(x, sort_keys=True) + '\n' for x in events))
    (native / 'step_log_rank0.jsonl').write_text('{"batch_idx": 0, "epoch": 1, "global_step": 0}\n')
    (native / 'budget_log.jsonl').write_text(''.join(json.dumps(x, sort_keys=True) + '\n' for x in base['budget']))
    (job / 'stderr.log').write_text('torch.%s: %s\n' % failure if failure else 'Killed\n')
    # the launcher template: the seed's real one with names of the case
    text = (pkg / ('launchers/launch_%s_a0001.py' % ss)).read_text(encoding='utf-8')
    seed = '2026100' + ss[1]
    line = {k: [x for x in text.splitlines() if x.startswith(k)][0] for k in ('ROOT = ', 'CONFIG = ', 'SHA = ')}
    for old, new in ((line['ROOT = '], 'ROOT = Path(%r)' % str(c)), (line['CONFIG = '], 'CONFIG = Path(%r)' % config['path']), (line['SHA = '], "SHA = '%s'" % config['sha256']),
                     ("ID = 'cl829-mtr-nuplan-s%s'" % seed, 'ID = %r' % ID), ("ATTEMPT = ID + '-a0001'", "ATTEMPT = ID + '-a0002'"), ("'tmp-n%s-a1'" % ss, "'tmp-n06-a2'")):
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    (ctrl / 'launch_06_a0002.py').write_text(text, encoding='utf-8')
    uuid = 'GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe' if ss == '07' else 'GPU-d675772b-2b14-5155-8855-14786b425f58'
    entry = {p.name: sha(p) for p in sorted((pkg / 'entry_resume').glob('*.py'))}
    facts = {'seed': 20261006, 'ss': '06', 'identity': ID, 'first_attempt': 2, 'target_epochs': 40, 'max_resumes': 3, 'gpu_uuid': uuid,
             'control': str(ctrl), 'runs': str(c / 'runs'), 'state': str(c / 'state'), 'nas': str(nas), 'nas_mount': mount_of(work),
             'config': config['path'], 'config_sha256': config['sha256'], 'launcher': str(ctrl / 'launch_06_a0002.py'), 'launcher_sha256': sha(ctrl / 'launch_06_a0002.py'),
             'derive': str(pkg / 'tools/derive_resume.py'), 'derive_sha256': sha(pkg / 'tools/derive_resume.py'), 'entry_resume': str(pkg / 'entry_resume'), 'entry_resume_sha256': entry,
             'launch_entry': str(c / 'standin_entry/entry_launcher.py'), 'python': '/home/thsxw/cl464/venv310/bin/python',
             'poll': 0.5, 'heartbeat': 5.0, 'exit_wait': 4.0, 'first_step_wait': 60.0}
    facts_b = dump(c / 'FACTS.json', facts)
    if fault != 'no_release':
        dump(ctrl / 'RELEASE_RESUME_S06.json', {'schema': 'cl1017-21-mtr-resume-release-v1', 'seed': 20261006, 'program_sha256': sha(pkg / 'tools/auto_resume_142.py'),
                                                'facts_sha256': facts_b['sha256'], 'release_doc': 'rehearsal', 'release_doc_sha256': '0' * 64})
    if fault == 'next_exists':
        (ctrl / 'resume_a0003').mkdir()
    # processes of the first attempt: both gone, or (process_alive) the training process still there, or still running (second_watcher)
    long = fault in ('alive', 'second')
    p = subprocess.Popen(['/usr/bin/python3', '-I', '-S', '-B', '-c', 'import sys,time; time.sleep(float(sys.argv[1]))', '45' if long else '4', config['path']], start_new_session=True)
    dump(job / 'runner.json', identity(p.pid))
    dump(job / 'training.json', identity(p.pid))
    terminal = {'rc': 1 if failure else -9, 'time': 'rehearsal'}
    if fault == 'alive':
        dump(job / 'terminal.json', terminal)
    return c, facts_b, p, terminal, fault


def mount_of(path):
    best = None
    for line in open('/proc/self/mountinfo'):
        left, right = line.rstrip().split(' - ')
        m, d = left.split()[4], right.split()
        if (str(path) + '/').startswith(m.rstrip('/') + '/') and (best is None or len(m) > len(best['path'])):
            best = {'path': m, 'fstype': d[0], 'source': d[1]}
    return best


def run(work, pkg, name):
    t0 = time.time()
    c, facts, first, terminal, fault = build(work, pkg, name)
    env = dict(os.environ, PATH=str(c / 'bin') + ':' + os.environ['PATH'], OMP_NUM_THREADS='1')
    cmd = ['/usr/bin/python3', '-I', '-S', '-B', str(pkg / 'tools/auto_resume_142.py'), '--facts', facts['path'], '--facts-sha256', facts['sha256']]
    with open(c / 'watcher_out.txt', 'w') as h:
        w = subprocess.Popen(cmd, env=env, stdout=h, stderr=subprocess.STDOUT)
    second = None
    if fault == 'second':
        time.sleep(2)
        q = subprocess.run(cmd, env=env, capture_output=True, text=True)
        second = {'rc': q.returncode, 'said': q.stderr.strip()[-120:]}
        (c / 'state/STOP').write_text('')
    if fault not in ('alive', 'second', 'no_release'):
        first.wait()
        dump(c / 'term.part', terminal)
        os.link(c / 'term.part', c / 'control' / ID / ('runner-' + ID + '-a0002') / 'terminal.json')
    freed = None
    while w.poll() is None and time.time() - t0 < 1500:
        if freed is None and (c / 'gpu_apps').read_text().strip() and 'WAIT_CARD' in (c / 'state/watch.log').read_text():
            time.sleep(4)
            (c / 'gpu_apps').write_text('')
            freed = time.time()
        time.sleep(0.5)
    if w.poll() is None:
        w.kill()          # our own child
    log = rows(c / 'state/watch.log') if (c / 'state/watch.log').is_file() else []
    done = json.loads((c / 'state/WATCH_DONE.json').read_bytes()) if (c / 'state/WATCH_DONE.json').is_file() else {}
    rec = c / 'control' / ID / 'RESUME_RECORD.jsonl'
    record = rows(rec) if rec.is_file() else []
    started = sorted(p.name[-5:] for p in (c / 'control' / ID).glob('runner-*') if not p.name.endswith('a0002'))
    subm = {r['attempt'][-5:]: r['unix'] for r in log if r['event'] == 'SUBMITTED'}
    before = [r for r in record if r['event'] == 'stop_cause_before_resume']
    derived = [r for r in record if r['event'] == 'resume_submitted']
    res = {'case': name, 'rc': w.returncode, 'outcome': done.get('outcome'), 'reason': done.get('reason'), 'attempts_started': started,
           'causes': [r['cause'] for r in before], 'origin_epochs': [r['origin']['epoch'] for r in before], 'verified': sum(r['event'] == 'RESUME_VERIFIED' for r in log),
           'record_events': [r['event'] for r in record], 'binding_equal': [r['checks']['equal_to_origin_run'] for r in derived], 'parents': [r['checks']['parents'] for r in derived],
           'chain_epochs': [r['checks']['chain_epochs'] for r in derived], 'entry_files_changed': [r['checks']['entry_files_changed'] for r in derived],
           'submitted_after_card_freed': None if freed is None else [a for a, t in sorted(subm.items()) if t > freed], 'second': second,
           'said': (c / 'watcher_out.txt').read_text().strip()[-160:], 'why': (done.get('seen') or {}).get('why') or done.get('error'), 'tail': (done.get('seen') or {}).get('tail'), 'seconds': round(time.time() - t0)}
    first.wait()
    print('CASE ' + json.dumps(res, sort_keys=True, ensure_ascii=False), flush=True)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--package', type=Path, required=True)
    ap.add_argument('--work', type=Path, required=True)
    ap.add_argument('--only')
    a = ap.parse_args()
    names = a.only.split(',') if a.only else list(CASES)
    a.work.mkdir(parents=True)
    make_base(a.work)
    formal = {str(p): sha(p) for p in (SRC_CONFIG, SRC_RUN / 'RUN_LINEAGE.jsonl')}
    results = [run(a.work, a.package, n) for n in names]
    dump(a.work / 'RESULTS.json', {'results': results, 'formal_files_unchanged': all(sha(p) == h for p, h in formal.items())})
    print('REHEARSAL_DONE %d' % len(results), flush=True)


if __name__ == '__main__':
    sys.exit(main())
