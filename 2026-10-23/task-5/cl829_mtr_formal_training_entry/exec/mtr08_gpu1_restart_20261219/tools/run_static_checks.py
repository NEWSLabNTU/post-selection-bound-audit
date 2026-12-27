"""Run the two static checkers on the delivered files (must pass) and on copies with one violation each (must fail, on the named property).
The checkers are the same files for all cases.  usage: python -B run_static_checks.py CASE_DIR"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

N = Path(__file__).resolve().parents[1]
X, C, D = N.parent, N / 'package/control', Path(sys.argv[1])
CFG = X / 'nuplan_mig08_acceptance_20261206/configs/r2'
D.mkdir(parents=True, exist_ok=False)
B08, B07 = CFG / 'MTR_NUPLAN_S20261008_CANDIDATE.json', CFG / 'MTR_NUPLAN_S20261007_CANDIDATE.json'
NEW, LAU = C / 'MTR_NUPLAN_S20261008_A0002.json', C / 'launch_08_a0002.py'
text, ltext, seven = NEW.read_text(encoding='utf-8'), LAU.read_text(encoding='utf-8'), B07.read_text(encoding='utf-8')
old = json.loads(B08.read_bytes())['fields']
new = json.loads(text)['fields']
MIG = old['required_process_env']['value']['CUDA_VISIBLE_DEVICES']
GPU1 = new['required_process_env']['value']['CUDA_VISIBLE_DEVICES']


def one(t, a, b):
    if t.count(a) != 1:
        sys.exit('case cannot be built: %d x %r' % (t.count(a), a))
    return t.replace(a, b)


def field(name, value):
    doc = json.loads(text)
    doc['fields'][name]['value'] = value
    return json.dumps(doc, indent=2, ensure_ascii=False)


def mtr(name, value):
    doc = json.loads(text)
    doc['mtr'][name] = value
    return json.dumps(doc, indent=2, ensure_ascii=False)


CASES = {  # name: (text, properties that must be reported as violated)
    'learning_rate': (field('learning_rate', 0.0002), ['C1']),
    'batch': (field('train_batch_size', 32), ['C1']),
    'accumulation': (field('accumulate_grad_batches', 2), ['C1']),
    'still_mig': (one(text, GPU1, MIG), ['C1', 'C2', 'C7']),
    'still_gpu0_bus': (one(text, '"00000001:01:00.0"', '"00000000:01:00.0"'), ['C1', 'C2', 'C7']),
    'built_from_seed_07': (seven.replace('20261007', '20261008'), ['C1', 'C3', 'C4', 'C5']),
    'old_run_folder': (field('output_dir', old['output_dir']['value']), ['C1', 'C3', 'C5']),
    'restart_record': (mtr('restart', {'path': '/x', 'sha256': '0' * 64}), ['C1', 'C4']),
    'seed': (field('seed', 20261007), ['C1', 'C4', 'C5']),
}
cfg_args = lambda p: [sys.executable, '-B', str(N / 'tools/check_config.py'), '--base', str(B08), '--ref07', str(B07), '--new', str(p), '--application', str(C / 'application_s08_a0002.json'),
                      '--registration', str(C / 'registration_s08_a0002.json'), '--base-application', str(CFG / 'application_s08_a0001.json'), '--base-registration', str(CFG / 'registration_s08.json'),
                      '--site', str(N / 'records/READ_state_01.txt')]
lau_args = lambda p: [sys.executable, '-B', str(N / 'tools/check_launcher.py'), '--model', str(X / 'mtr0708_chains_20261212/launchers/launch_07_a0001.py'), '--new', str(p), '--config', str(NEW),
                      '--entry', str(X / 'mtr0708_autoresume_20261212/entry_bound_142'), '--resume-program', str(X / 'mtr0708_autoresume_20261212/tools/auto_resume_142.py'),
                      '--resume-facts', str(N / 'package/prog/facts/FACTS_S08_A0002.json')]
resumed = one(ltext, "'--config-sha256',SHA]", "'--config-sha256',SHA,'--resume-checkpoint','%s/checkpoints/epoch=001-beed49eb172ed4230.ckpt']" % old['output_dir']['value'])
LAUNCHERS = {'old_checkpoint_given': (resumed, ['L1', 'L2', 'L6', 'L7']), 'launcher_on_gpu0': (one(ltext, "UUID = '%s'" % GPU1, "UUID = '%s'" % MIG), ['L1', 'L3', 'L6', 'L7']),
             'launcher_old_attempt': (one(ltext, "-a0002'", "-a0001'"), ['L1', 'L6', 'L7'])}
jobs = [('delivered configuration', cfg_args(NEW), None), ('delivered launcher', lau_args(LAU), None)]
for group, args, ext in ((CASES, cfg_args, '.json'), (LAUNCHERS, lau_args, '.py')):
    for name, (body, want) in group.items():
        p = D / (name + ext)
        p.write_text(body, encoding='utf-8')
        jobs.append((name, args(p), want))


def run(job):
    r = subprocess.run(job[1], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=dict(__import__('os').environ, PYTHONIOENCODING='utf-8'))
    return r.returncode, r.stdout.decode('utf-8', 'replace')


good = []
with ThreadPoolExecutor(8) as pool:
    for (name, _, want), (rc, out) in zip(jobs, pool.map(run, jobs)):
        violated = sorted({x.split()[1] for x in out.splitlines() if x.startswith('VIOLATED ')})
        if want is None:
            ok = rc == 0 and not violated
            print('---- %s (raw output)\n%s----' % (name, out))
        else:
            ok = rc == 1 and violated == sorted(want)
        good.append(ok)
        print('%s %-24s must %s: rc %d, violated %s%s' % ('PASS' if ok else 'FAIL', name, 'pass' if want is None else 'fail', rc, violated, '' if want is None else ', expected ' + str(sorted(want))))
        if not ok:
            print(out[-2500:])
print('STATIC_CHECKS %s %d/%d' % ('PASS' if all(good) else 'FAIL', sum(good), len(good)))
sys.exit(0 if all(good) else 1)
