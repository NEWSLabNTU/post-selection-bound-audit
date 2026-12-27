"""supersedes rehearse_after_stop.py (stopped at its first mkdir, no case ran): facts R3, config check r2, and the work folder may lie anywhere as long as
it is new and named cl1103_rehearsal_*.
CPU rehearsal of resume_after_stop_142.py (R1, R2, R4, R5, R7, R8, R9 of CL1103); no GPU, no training; nothing outside the work folder is written.
Real: the program, the armed watcher and derive_resume.py it uses, the resume entry's own checks, the seed-08 configuration, registration, application and
launcher, the stop request that lies on 142 and the two evidence records.  The records of the stopped first attempt are written by the formal entry's own
code (budget guard, publisher, stop watch, end state).  Stand-in: the training process, the checkpoint's content, torch.load (pickle), nvidia-smi, the lab
drive (a folder), and the bytes of the server files a configuration names (their digests in the configuration are replaced accordingly).
usage: /usr/bin/python3 -I -S -B rehearse_after_stop_r2.py --exec EXEC_FOLDER --work NEW_DIR [--only case,case]"""
import argparse
import hashlib
import json
import os
import pickle
import shutil
import subprocess
import sys
import time
from pathlib import Path

ID = 'cl829-mtr-nuplan-s20261008'
RUN_ID, BRANCH = 'eed49eb172ed4230971a61e701593bb8', 'beed49eb172ed4230'
WORDS = {k: {'words': 'stand-in words', 'said_at': 'rehearsal', 'record_sha256': '0' * 64} for k in ('card_returned', 'restart_basis')}
# case: (fault, behaviour of later attempts, expected fields)
GO = dict(outcome='TRAINED', reason=None, dry='DRY_RUN_PASS', dry_left_nothing=True, config_check=['PASS', 'PASS'], binding_equal=[True], basis='有证据的基础设施中断')
NO = dict(attempts_started=[])
CASES = {
    'stop_then_resume': (None, {'a0002': 'train_to_end'}, dict(GO, attempts_started=['a0002'], causes=['controlled_stop_requested_by_owner'], origin_epochs=[1], verified=1, entry_files_changed=[['mtr_runtime.py']])),
    'later_timeout_resumed': (None, {'a0002': 'advance_then_timeout', 'a0003': 'train_to_end'},
                              dict(GO, attempts_started=['a0002', 'a0003'], causes=['controlled_stop_requested_by_owner', 'cuda_launch_timeout'], origin_epochs=[1, 2], verified=2, binding_equal=[True, True],
                                   config_check=['PASS', 'PASS', None], chain_epochs=[[1], [1, 2]])),
    'card_still_in_use': ('busy', {'a0002': 'train_to_end'}, dict(GO, attempts_started=['a0002'], waited_for_card=True)),
    'R1_checkpoint_byte': ('ckpt_byte', {}, dict(NO, outcome='REPORT', reason='last_checkpoint_not_archived', dry='last_checkpoint_not_archived')),
    'R1_lab_copy_byte': ('replica_byte', {}, dict(NO, outcome='REPORT', reason='last_checkpoint_not_archived', dry='last_checkpoint_not_archived')),
    'R2_other_mig_device': ('mig', {}, dict(NO, outcome='REPORT', reason='mig_layout_changed')),
    'R4_approval_record_changed': ('approval', {}, dict(NO, outcome='REPORT', reason='other_cause', dry='other_cause')),
    'R4_no_accepted_line': ('no_accept', {}, dict(NO, outcome='REPORT', reason='other_cause', dry='other_cause')),
    'killed_not_stopped': ('killed', {}, dict(NO, outcome='REPORT', reason='other_cause', dry='other_cause')),
    'R7_request_at_old_place': ('old_request', {}, dict(NO, outcome='REPORT', reason='other_cause', dry='other_cause')),
    'R8_no_owner_words': ('no_words', {}, dict(NO, outcome=None, rc=1, dry='DRY_RUN_PASS')),
    'next_attempt_exists': ('next', {}, dict(NO, outcome='REPORT', reason='next_attempt_already_exists', dry='DRY_RUN_PASS')),
}
SMI = '''#!/usr/bin/python3 -ISB
import sys
from pathlib import Path
a, root = ' '.join(sys.argv[1:]), Path(__file__).resolve().parents[1]
if '-L' in sys.argv:
    print('GPU 0: NVIDIA A100-PCIE-40GB (UUID: GPU-d675772b-2b14-5155-8855-14786b425f58)\\n  MIG 7g.40gb     Device  0: (UUID: %s)' % (root / 'mig').read_text())
elif 'query-compute-apps' in a:
    sys.stdout.write((root / 'gpu_apps').read_text())
elif 'uuid,pci.bus_id' in a:
    print('GPU-d675772b-2b14-5155-8855-14786b425f58, 00000000:01:00.0, NVIDIA A100-PCIE-40GB, Enabled, 1, [N/A]')
else:
    print('1, [N/A]')
'''
TORCH = 'import pickle\n\n\ndef load(path, map_location=None, weights_only=None):\n    with open(path, "rb") as h:\n        return pickle.load(h)\n'


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def dump(p, v):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(v, sort_keys=True, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    return {'path': str(p), 'sha256': sha(p)}


def rows(p):
    return [json.loads(x) for x in Path(p).read_bytes().splitlines() if x.strip()] if Path(p).is_file() else []


def mount_of(path):
    best = None
    for line in open('/proc/self/mountinfo'):
        left, right = line.rstrip().split(' - ')
        m, d = left.split()[4], right.split()
        if (str(path) + '/').startswith(m.rstrip('/') + '/') and (best is None or len(m) > len(best['path'])):
            best = {'path': m, 'fstype': d[0], 'source': d[1]}
    return best


class Case:
    def __init__(self, ex, work, name):
        self.ex, self.name, self.c = ex, name, work / name
        self.fault, self.behaviour, self.want = CASES[name]
        self.ar, self.pause = ex / 'mtr0708_autoresume_20261212', ex / 'mig08_accept_r2_20261213/pause08'
        self.r = self.c / 'tmp3'
        self.map = [('/tmp3/thsxw_mtr_formal', str(self.r)), ('/tmp3/thsxw_cl722_mtr_trial_20261128/src', str(self.c / 'src')),
                    ('/home/thsxw/labdrive_home', str(self.c / 'nas')), ('/home/thsxw/cl464/venv310', str(self.c / 'venv'))]
        self.ctrl, self.p1, self.p2 = self.r / 'control' / ID, self.r / 'mtr0708_resume/package_r1', self.r / 'mtr0708_resume/package_r2_after_stop'

    def moved(self, text):
        for a, b in self.map:
            text = text.replace(a, b)
        return text

    def standin(self, path):
        p = Path(path)
        if not p.is_file():
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text('stand-in for %s\n' % p)
        return sha(p)

    def configuration(self):
        cfg = self.ex / 'nuplan_mig08_acceptance_20261206/configs/r2'
        self.ctrl.mkdir(parents=True)
        doc = json.loads(self.moved((cfg / 'MTR_NUPLAN_S20261008_CANDIDATE.json').read_text(encoding='utf-8')))
        v, m = {k: x for k, x in doc['fields'].items()}, doc['mtr']
        shutil.copyfile(cfg / 'registration_s08.json', m['registration']['path'])
        Path(v['formal_run_application']['value']['path']).write_text(self.moved((cfg / 'application_s08_a0001.json').read_text(encoding='utf-8')), encoding='utf-8')
        for b in (m['anchors'], m['order'], v['frozen_root_record']['value'], v['frozen_h_manifest']['value'], v['method_yaml']['value'], v['upstream_config_yaml']['value']):
            b['sha256'] = self.standin(b['path'])
        for b in (v['formal_run_application']['value'], m['registration']):
            b['sha256'] = sha(b['path'])
        for base, names in ((v['unitraj_root']['value'], v['bound_source_sha256']['value']), (v['site_pth_bindings']['value']['purelib'], v['bound_import_sha256']['value'])):
            for n in names:
                names[n] = self.standin(Path(base) / n)
        for r in v['train_roots']['value']:
            for n in ('0.h5', 'file_list.pkl'):
                self.standin(Path(r['h5_dir']) / n)
        v['local_budget']['value']['free_floor_bytes'] = 1 << 30
        self.config = dump(self.ctrl / 'MTR_NUPLAN_S20261008_CANDIDATE.json', doc)
        self.nas = Path(m['replica']['path'])
        self.nas.mkdir(parents=True)
        return doc

    def attempt(self, doc, out, run_id, branch, epochs, request):
        """The formal entry's own code writes a run of `epochs` epochs; the trainer is a stub that pickles the state the checks ask for."""
        import entry_checkpoint
        import train_entry as te
        from train_entry import entry_budget, entry_config, entry_stop, mtr_runtime
        raw = {k: x for k, x in doc.items() if k != 'mtr'}
        values = entry_config.resolve(raw, 'train')
        values['mtr'] = mtr_runtime.check_options(values, doc['mtr'], 'train', {})
        binding = {'binding_config_sha256': entry_checkpoint.binding_config_sha256(values), 'manifest_sha256': '5' * 64, 'seed': values['seed'],
                   'source_sha256': hashlib.sha256(json.dumps(values['bound_source_sha256'], sort_keys=True).encode()).hexdigest()}
        limits = entry_budget.BudgetLimits.from_values(values)
        backend = entry_budget.LocalBudgetBackend(str(out), values['local_budget']['quota_bytes'], values['local_budget']['free_floor_bytes'], values['write_domain'])
        run_dir, lineage, root_id = out / 'runs' / run_id, str(out / 'RUN_LINEAGE.jsonl'), out.name
        guard = entry_budget.BudgetGuard(limits, backend, str(run_dir / 'budget_log.jsonl'))
        files = entry_budget.ControlledFiles(str(out), guard)
        out.parent.mkdir(parents=True, exist_ok=True)
        guard.open(files)
        files.make_root()
        for d in (out / 'runs', run_dir, out / 'checkpoints'):
            files.makedirs(str(d))
        events = lambda row, budget='log': files.append_row(str(run_dir / 'run_events.jsonl'), row, budget=budget)
        nas = self.nas if request else self.c / 'base_nas'
        nas.mkdir(exist_ok=True)

        def replica(checkpoint, ctx):
            target = nas / (Path(checkpoint).name + '.replica')
            shutil.copyfile(checkpoint, target)
            receipt = json.dumps({'checkpoint': checkpoint, 'replica': str(target), 'identity': ID, 'observed_at': 'rehearsal', 'components': {}}, sort_keys=True).encode()
            files.write_new(checkpoint + '.tensor_digests.json', receipt)
            Path(str(target) + '.tensor_digests.json').write_bytes(receipt)
            return {'checkpoint_replica': str(target), 'tensor_digest_receipt': checkpoint + '.tensor_digests.json'}

        mtr_runtime.publish_replica = replica
        ctx = entry_checkpoint.PublishContext(None, None, None, lineage, str(out / 'checkpoints'), run_id, branch, guard, binding, None, events, files, root_id)
        files.append_row(lineage, {'kind': 'run_start', 'schema': 'cl94-run-lineage-v2', 'run_id': run_id, 'root_id': root_id, 'branch_id': branch, 'mode': 'train', 'resume_origin': None,
                                   'recovery_reasons': values['preregistered_recovery_reasons'], 'binding_config_sha256': binding['binding_config_sha256'], 'manifest_sha256': '5' * 64})
        control = values['controlled_stop'] if request else {'control_path': str(self.c / 'none.json')}
        ctx.stop_watch = entry_stop.StopWatch(control, {'run_identity': root_id, 'run_id': run_id, 'branch_id': branch}, events, 40)

        class Trainer:
            is_global_zero, should_stop, global_step = True, False, 0

            def save_checkpoint(self, path):
                meta = dict(binding, run_id=run_id, branch_id=branch, root_id=root_id, epoch_completed=ctx.completed + 1, at_epoch_boundary=True)
                with open(path, 'xb') as h:
                    pickle.dump({'state_dict': {}, 'optimizer_states': [], 'lr_schedulers': [], 'epoch': ctx.completed, 'global_step': self.global_step, 'cl89_rng': {}, 'cl89_meta': meta,
                                 'standin': os.urandom(3 << 20)}, h)

        t, publisher = Trainer(), entry_checkpoint.build_publisher(object, ctx)
        files.append_row(str(run_dir / 'step_log_rank0.jsonl'), {'batch_idx': 0, 'epoch': 1, 'global_step': 0})
        for e in range(1, epochs + 1):
            t.global_step = 2758 * e
            publisher._publish(t)
        if request:
            assert t.should_stop, 'the real request was not accepted'
            te._formal_end(values, files, guard, {'settled': False}, events, ctx, lineage, run_id, branch, root_id, str(run_dir), 40)
        return ctx, run_dir

    def build(self):
        self.c.mkdir(parents=True)
        for src, dst in ((self.ar / 'tools', self.p1 / 'tools'), (self.ar / 'entry_resume', self.p1 / 'entry_resume'), (self.pause / 'resume/tools', self.p2 / 'tools')):
            shutil.copytree(src, dst, ignore=shutil.ignore_patterns('__pycache__'))
        for d in ('bin', 'standin_entry', 'pylib', 'base'):
            (self.c / d).mkdir()
        for n, text in (('bin/nvidia-smi', SMI), ('pylib/torch.py', TORCH), ('gpu_apps', ''), ('mig', 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8')):
            (self.c / n).write_text(text)
        (self.c / 'bin/nvidia-smi').chmod(0o755)
        shutil.copyfile(self.ar / 'tools/standin_entry.py', self.c / 'standin_entry/entry_launcher.py')
        real = json.loads((self.pause / 'resume/facts/FACTS_S08_R3.json').read_text(encoding='utf-8'))
        ps = real['planned_stop']
        for b in ps['evidence'].values():
            p = Path(self.moved(b['path']))
            p.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(self.pause / p.name, p)
        doc = self.configuration()
        # an undisturbed two-epoch run supplies the checkpoint of a later attempt that advances
        ctx, base_dir = self.attempt(doc, self.c / 'base_runs' / (ID + '-a0001'), 'f' * 32, 'b' + 'f' * 16, 2, False)
        last = rows(ctx.lineage_path)[-1]
        shutil.copyfile(last['checkpoint_path'] + '.tensor_digests.json', self.c / 'base/receipt.json')
        dump(self.c / 'base/base.json', {'run_id': 'f' * 32, 'budget': rows(base_dir / 'budget_log.jsonl'),
                                         'epochs': {'2': {'row': last, 'file': last['checkpoint_path'], 'receipt': str(self.c / 'base/receipt.json')}}})
        dump(self.c / 'case.json', {'behaviour': self.behaviour, 'entry_resume': str(self.p1 / 'entry_resume'), 'base': str(self.c / 'base'), 'nas': str(self.nas)})
        # the stopped first attempt: the request file that lies on 142, byte for byte
        placed = Path(self.moved(ps['request_placed_at']))
        shutil.copyfile(self.pause / 'controlled_stop.json', placed)
        ctx, run_dir = self.attempt(doc, self.r / 'runs' / (ID + '-a0001'), RUN_ID, BRANCH, 1, True)
        if self.fault != 'old_request':
            os.rename(placed, self.moved(ps['request_kept_at']))
        job = self.ctrl / ('runner-' + ID + '-a0001')
        p = subprocess.Popen(['/usr/bin/true'])
        ident = {'pid': p.pid, 'start_ticks': '1', 'boot_id': Path('/proc/sys/kernel/random/boot_id').read_text().strip()}
        p.wait()
        for n, x in (('runner.json', ident), ('training.json', ident), ('terminal.json', {'rc': -9 if self.fault == 'killed' else 12, 'time': 'rehearsal'})):
            dump(job / n, x)
        (job / 'stderr.log').write_text('')
        # faults
        ck = Path(ctx.last_complete['checkpoint_path'])
        for flaw, path in (('ckpt_byte', ck), ('replica_byte', self.nas / (ck.name + '.replica'))):
            if self.fault == flaw:
                b = bytearray(path.read_bytes())
                b[1 << 20] ^= 1
                path.write_bytes(bytes(b))
        if self.fault == 'mig':
            (self.c / 'mig').write_text('MIG-00000000-c4d5-5325-8248-9d6294931ce8')
        if self.fault == 'approval':
            with open(self.p2 / 'evidence/OWNER_APPROVAL_STOP_AFTER_EPOCH1_20261213.md', 'a') as h:
                h.write('x')
        if self.fault == 'no_accept':
            e = run_dir / 'run_events.jsonl'
            e.write_text(''.join(json.dumps(x, sort_keys=True, ensure_ascii=False) + '\n' for x in rows(e) if x['kind'] != 'controlled_stop_accepted'), encoding='utf-8')
        if self.fault == 'next':
            (self.ctrl / 'resume_a0002').mkdir()
        if self.fault == 'busy':
            (self.c / 'gpu_apps').write_text('4242\n')
        # launcher and facts
        text = self.moved((self.ex / 'mtr0708_chains_20261212/launchers/launch_08_a0001.py').read_text(encoding='utf-8'))
        for old, new in (("SHA = '775b300480e25fe77e0e990cf0f9ed8a8594534fb48ec2185d3da9af4c33c4dc'", "SHA = '%s'" % self.config['sha256']),
                         ("PYTHON = '%s/venv/bin/python'" % self.c, "PYTHON = '/usr/bin/python3'")):
            assert text.count(old) == 1, old
            text = text.replace(old, new)
        launcher = self.ctrl / 'launch_08_a0001.py'
        launcher.write_text(text, encoding='utf-8')
        f = json.loads(self.moved(json.dumps(real, ensure_ascii=False)))
        f.update(config_sha256=self.config['sha256'], launcher_sha256=sha(launcher), launch_entry=str(self.c / 'standin_entry/entry_launcher.py'), python='/usr/bin/python3',
                 nas_mount=mount_of(self.c), poll=0.5, heartbeat=5.0, exit_wait=4.0, first_step_wait=60.0)
        self.facts, self.state = dump(self.p2 / 'facts/FACTS_S08_R3.json', f), Path(f['state'])
        program = self.p2 / 'tools/resume_after_stop_142.py'
        rel = {'schema': 'cl1103-mtr-resume-after-stop-release-v1', 'seed': 20261008, 'program_sha256': sha(program), 'facts_sha256': self.facts['sha256'], 'release_doc': 'rehearsal',
               'release_doc_sha256': '0' * 64, 'owner_words': WORDS}
        if self.fault == 'no_words':
            rel['owner_words'] = {'restart_basis': WORDS['restart_basis']}
        dump(self.ctrl / 'RELEASE_RESUME_AFTER_STOP_S08.json', rel)
        self.cmd = ['/usr/bin/python3', '-I', '-S', '-B', str(program), '--facts', self.facts['path'], '--facts-sha256', self.facts['sha256']]

    def listing(self):
        return sorted(str(p) for d in (self.ctrl, self.r / 'runs', self.r / 'mtr0708_resume', self.c / 'nas') for p in d.rglob('*'))

    def check_config(self, folder):
        made = sorted(folder.glob('MTR_NUPLAN_*_RESUME_*.json')) if folder.is_dir() else []
        if not made:
            return None
        r = subprocess.run(['/usr/bin/python3', '-I', '-S', '-B', str(self.p2 / 'tools/check_resume_config_r2.py'), self.config['path'], str(made[0])], capture_output=True, text=True)
        (self.c / ('config_check_%s.txt' % folder.name)).write_text(r.stdout + r.stderr)
        return r.stdout.strip().splitlines()[-1].split()[-1] if r.stdout.strip() else 'ERROR ' + r.stderr[-200:]

    def run(self):
        t0 = time.time()
        self.build()
        env = dict(os.environ, PATH=str(self.c / 'bin') + ':/usr/bin:/bin', OMP_NUM_THREADS='1', PYTHONPATH=str(self.c / 'pylib'))
        before = self.listing()
        dry = subprocess.run(self.cmd + ['--dry', str(self.c / 'dry')], env=env, capture_output=True, text=True)
        (self.c / 'dry_out.txt').write_text(dry.stdout + dry.stderr)
        line = (dry.stdout.strip().splitlines() or ['?'])[-1]
        said = line.split()[0] if line.startswith('DRY_RUN_PASS') else json.loads(line[8:])['reason'] if line.startswith('STOPPED {') else line + dry.stderr[-300:]
        clean = self.listing() == before
        with open(self.c / 'watcher_out.txt', 'w') as h:
            w = subprocess.Popen(self.cmd, env=env, stdout=h, stderr=subprocess.STDOUT)
        waited = None
        while w.poll() is None and time.time() - t0 < 400:
            if self.fault == 'busy' and waited is None and 'WAIT_CARD' in ((self.state / 'watch.log').read_text() if (self.state / 'watch.log').is_file() else ''):
                time.sleep(4)
                waited = not list(self.ctrl.glob('runner-*a0002'))
                (self.c / 'gpu_apps').write_text('')
            if self.fault is None and (self.c / 'gpu_apps').read_text().strip():
                (self.c / 'gpu_apps').write_text('')
            time.sleep(0.5)
        if w.poll() is None:
            w.kill()     # our own child
        log = rows(self.state / 'watch.log')
        done = json.loads((self.state / 'WATCH_DONE.json').read_bytes()) if (self.state / 'WATCH_DONE.json').is_file() else {}
        record = rows(self.ctrl / 'RESUME_RECORD.jsonl')
        before_, derived = [r for r in record if r['event'] == 'stop_cause_before_resume'], [r for r in record if r['event'] == 'resume_submitted']
        started = sorted(p.name[-5:] for p in self.ctrl.glob('runner-*') if not p.name.endswith('a0001'))
        restart = json.loads((self.ctrl / 'resume_a0002/restart.json').read_bytes()) if (self.ctrl / 'resume_a0002/restart.json').is_file() else {}
        checks = [self.check_config(self.c / 'dry/resume_a0002'), self.check_config(self.ctrl / 'resume_a0002')] + [None for a in started[1:]]
        got = {'rc': w.returncode, 'outcome': done.get('outcome'), 'reason': done.get('reason'), 'attempts_started': started, 'dry': said, 'dry_left_nothing': clean, 'config_check': checks,
               'causes': [r['cause'] for r in before_], 'origin_epochs': [r['origin']['epoch'] for r in before_], 'verified': sum(r['event'] == 'RESUME_VERIFIED' for r in log),
               'binding_equal': [r['checks']['equal_to_origin_run'] for r in derived], 'chain_epochs': [r['checks']['chain_epochs'] for r in derived],
               'entry_files_changed': [r['checks']['entry_files_changed'] for r in derived], 'basis': restart.get('basis'), 'waited_for_card': waited,
               'why': (done.get('seen') or {}).get('why') or done.get('error'), 'said': (self.c / 'watcher_out.txt').read_text().strip()[-200:], 'seconds': round(time.time() - t0)}
        bad = ['%s is %r, want %r' % (k, got.get(k), x) for k, x in self.want.items() if got.get(k) != x]
        print('CASE ' + json.dumps(dict(got, case=self.name), sort_keys=True, ensure_ascii=False))
        print('%s  %s%s' % ('FAIL' if bad else 'PASS', self.name, ''.join('\n        ' + b for b in bad)), flush=True)
        return not bad


def config_faults(case):
    """One field changed in the resume documents of a passing case; check_resume_config_r2.py must refuse each."""
    folder, parent = case.ctrl / 'resume_a0002', case.config['path']
    good = next(folder.glob('MTR_NUPLAN_*_RESUME_*.json'))
    tool, out = str(case.p2 / 'tools/check_resume_config_r2.py'), []

    def variant(name, rule, change):
        doc = json.loads(good.read_bytes())
        restart = json.loads(Path(doc['mtr']['restart']['path']).read_bytes())
        reg = json.loads(Path(restart['evidence']['attempt_registration']['path']).read_bytes())
        change(doc, restart, reg)
        d = case.c / 'config_faults' / name
        restart['evidence']['attempt_registration'] = dump(d / 'registration.json', reg)
        doc['mtr']['restart'] = dump(d / 'restart.json', restart)
        r = subprocess.run(['/usr/bin/python3', '-I', '-S', '-B', tool, parent, dump(d / 'config.json', doc)['path']], capture_output=True, text=True)
        tail = [x.strip() for x in r.stdout.splitlines() if x.startswith('  ')]
        ok = (r.returncode == 0 and not tail) if rule is None else (r.returncode == 1 and len(tail) == 1 and tail[0].startswith(rule))
        print('%s  config: %-32s %s' % ('PASS' if ok else 'FAIL', name, tail or r.stdout.strip().splitlines()[-1:]))
        out.append(ok)

    variant('unchanged', None, lambda d, s, g: None)
    variant('R5_learning_rate', 'R5', lambda d, s, g: d['fields']['learning_rate'].update(value=0.0002))
    variant('R5_visible_device', 'R5', lambda d, s, g: d['fields']['required_process_env']['value'].update(CUDA_VISIBLE_DEVICES='0'))
    variant('R5_order_file', 'R5', lambda d, s, g: d['mtr']['order'].update(sha256='0' * 64))
    variant('R5_second_entry_file', 'R5', lambda d, s, g: d['fields']['entry_code_sha256']['value'].update({'train_entry.py': '0' * 64}))
    variant('R5_registration_seed', 'R5', lambda d, s, g: g.update(seed=1))
    variant('R5_registration_two_attempts', 'R5', lambda d, s, g: g['attempt_ids'].append('another'))
    variant('R4_basis_not_registered', 'R4', lambda d, s, g: s.update(basis='planned_smoke_boundary'))
    variant('R4_training_curve_used', 'R4', lambda d, s, g: s.update(training_curve_used=True))
    variant('R4_no_approval_record', 'R4', lambda d, s, g: s['evidence']['stop'].pop('owner_approval'))
    variant('R4_no_evidence', 'R4', lambda d, s, g: s['evidence'].update(stop={}))
    return all(out), len(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--exec', type=Path, required=True)
    ap.add_argument('--work', type=Path, required=True)
    ap.add_argument('--only')
    a = ap.parse_args()
    if not a.work.is_absolute() or not a.work.name.startswith('cl1103_rehearsal_') or os.path.lexists(a.work):
        sys.exit('REFUSED: the work folder must be new and named cl1103_rehearsal_*')
    sys.path.insert(0, str(a.exec / 'mtr0708_autoresume_20261212/entry_bound_142'))
    a.work.mkdir()
    names, ok, n = a.only.split(',') if a.only else list(CASES), [], 0
    for name in names:
        case = Case(a.exec, a.work, name)
        ok.append(case.run())
        n += 1
        if name == 'stop_then_resume':
            good, k = config_faults(case)
            ok.append(good)
            n += k
    print('RESULT: %s (%d rows)' % ('PASS' if all(ok) else 'FAIL', n))
    return not all(ok)


if __name__ == '__main__':
    sys.exit(main())
