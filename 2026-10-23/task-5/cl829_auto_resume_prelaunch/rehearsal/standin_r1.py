"""Stand-in server tree and fake host for the local rehearsal of auto_resume_s06.py (CL829 auto-resume package).

Rehearsal tooling only; nothing here is deployed. Sources (all records of this task, read-only):
  #6179 stdout   a0011 failure readback (serial_exit, child exit, run_failed, nas_archive_complete, lineage, step log)
  #6181 stdout   the manual a0012 stage output       #6184 stdout   the manual a0012 launch + verify output
  recovery11/observed/6151, recovery12/observed/6181   package documents of a0011 and a0012
  recovery12/observed/6184/serial_launch.json          the live a0012 driver record

What is a stand-in (not real): checkpoint and replica bytes, tensor-digest sidecars, RUN_LINEAGE and run_events
files beyond the real lines copied from #6179, pids of attempts after a0012, the entry-module qualification inside
prepare (resolve / check_flow / check_options / application loader / qualify_row are NOT simulated), the native
training itself, nvidia-smi, /proc and the disk.
"""
import ast
import base64
import hashlib
import json
import re
from pathlib import Path

T5 = Path(__file__).resolve().parents[2]
H = T5 / 'cl829_mtr_formal_training_entry/exec/handoff_20261206'
SSH = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log'
P6179 = SSH / '6179_10.4.42.241/stdout.txt'
P6181 = SSH / '6181_10.4.42.241/stdout.txt'
P6184 = SSH / '6184_10.4.42.241/stdout.txt'
ROOT = '/home/thsxw/mtr_formal_241'
REPLICA_DIR = '/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/20261006'
GPU1 = 'GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
BUS1 = '00000000:04:00.0'
GPU0 = 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
STEPS_PER_EPOCH = 1901          # (51327 - 47525) / (27 - 25), a0011 and a0010 published checkpoints
DOCS = ('TARGET_NAS_PARSE_RECEIPT.json', 'MTR_WOMD_S20261006_NAS.json', 'MTR_WOMD_S20261007_NAS.json',
        'MTR_WOMD_S20261008_NAS.json', 'application_nas.json', 'registration_s20261006_nas.json',
        'restart_s20261006_nas.json')
BINDING = '62db9531ad516569962af558c6aa42f1116d3b300ee781918c9e359822ffefcb'
TIMEOUT_MESSAGE = 'CUDA error: the launch timed out and was terminated\n(stand-in run_failed message)'


class RehearsalTimeout(Exception):
    pass


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def dumps(value):
    # the write() format of prepare_resume12.py
    return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + '\n').encode('utf-8')


def ident(k):
    return 'cl829-mtr-womd-s20261006-a%04d' % k


def sections(path):
    out, cur = {}, None
    for line in Path(path).read_text(encoding='utf-8').split('\n'):
        if line.startswith('== '):
            cur = line[3:]
            out[cur] = []
        elif cur is not None:
            out[cur].append(line)
    return out


def json_lines(lines):
    return [json.loads(l) for l in lines if l.strip().startswith('{')]


def json_block(lines):
    return json.loads('\n'.join(lines).strip())


def lit(pattern, text, cast=str):
    m = re.search(pattern, text)
    if not m:
        raise AssertionError('literal not found: ' + pattern)
    return cast(m.group(1))


def tagged(stdout, tag):
    return [l.split(' ', 1)[1] for l in stdout.splitlines() if l.startswith(tag + ' ')]


class World(object):
    """The stand-in server: a directory tree under `tree` plus a virtual clock, live pids and scheduled events."""

    def __init__(self, tree, init_current, hooks=None):
        self.tree = Path(tree)
        self.tree.mkdir(parents=True)
        self.clock = 0.0
        self.limit = 30 * 86400.0
        self.live = {}
        self.att = {}
        self.queue = []
        self.seq = 0
        self.written = set()
        self.calls = []
        self.plan = {}
        self.hooks = hooks or {}
        self.pid_seq = 3000000
        self.snapshots = {}
        self.cur = init_current

    # ------------------------------------------------------------------ files
    def p(self, logical):
        s = str(logical)
        if not s.startswith('/'):
            raise AssertionError('non-absolute logical path: ' + s)
        return self.tree / s.lstrip('/')

    def write(self, logical, raw, mode='xb'):
        path = self.p(logical)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(str(path), mode) as handle:
            handle.write(raw)
        self.written.add(str(logical))

    def write_json(self, logical, value, mode='xb'):
        self.write(logical, dumps(value), mode)

    def append_jsonl(self, logical, value):
        self.write(logical, (json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False) + '\n').encode('utf-8'), 'ab')

    def read_json(self, logical):
        return json.loads(self.p(logical).read_bytes())

    def fsha(self, logical):
        return sha(self.p(logical).read_bytes())

    def remove(self, logical):
        # stand-in world only (to build a "checkpoint missing" case); the supervisor never removes anything
        self.p(logical).unlink()
        self.written.add(str(logical))

    def snapshot(self, exclude):
        out = {}
        for path in self.tree.rglob('*'):
            if path.is_file() and exclude not in path.parents:
                out['/' + path.relative_to(self.tree).as_posix()] = sha(path.read_bytes())
        return out

    # ------------------------------------------------------------------ clock
    def schedule(self, delay, fn):
        self.seq += 1
        self.queue.append((self.clock + delay, self.seq, fn))
        self.queue.sort(key=lambda item: (item[0], item[1]))

    def tick(self):
        if self.clock > self.limit:
            raise RehearsalTimeout('virtual clock passed %d s' % self.limit)
        while self.queue and self.queue[0][0] <= self.clock:
            _, _, fn = self.queue.pop(0)
            fn()

    def new_pid(self):
        self.pid_seq += 1
        return self.pid_seq

    # ------------------------------------------------------------------ attempts
    def run_ids(self, k):
        run_id = sha(('stand-in run of %s' % ident(k)).encode())[:32]
        return run_id, 'b' + run_id[:16]

    def rundir(self, k):
        a = self.att[k]
        return '%s/runs/%s/runs/%s' % (ROOT, ident(k), a['run_id'])

    def start_outcome(self, k):
        plan = self.plan.get(k, ('none',))
        if plan[0] == 'fail':
            self.schedule(plan[2], lambda: self.fail(k, plan[1], **(plan[3] if len(plan) > 3 else {})))
        elif plan[0] == 'complete':
            self.schedule(plan[1], lambda: self.complete(k))
        elif plan[0] == 'vanish':
            self.schedule(plan[1], lambda: self.vanish(k))
        elif plan[0] == 'serial_exit':
            self.schedule(plan[2], lambda: self.serial_exit_only(k, plan[1]))

    def publish_epoch(self, k, epoch):
        a = self.att[k]
        root = '%s/runs/%s' % (ROOT, ident(k))
        gs = a['gs0'] + (epoch - a['e0']) * STEPS_PER_EPOCH
        name = 'epoch=%03d-%s.ckpt' % (epoch, a['branch'])
        ckpt = root + '/checkpoints/' + name
        raw = ('stand-in checkpoint %s epoch %d\n' % (ident(k), epoch)).encode()
        replica = REPLICA_DIR + '/' + name + '.replica'
        self.write(ckpt, raw)
        self.write(replica, raw)
        side = dumps({'replica': replica, 'stand_in': True})
        self.write(ckpt + '.tensor_digests.json', side)
        self.write(replica + '.tensor_digests.json', side)
        row = {'branch_id': a['branch'], 'checkpoint_path': ckpt, 'checkpoint_sha256': sha(raw), 'epoch': epoch,
               'global_step': gs, 'kind': 'checkpoint_complete', 'root_id': ident(k), 'run_id': a['run_id']}
        self.append_jsonl(root + '/RUN_LINEAGE.jsonl', row)
        self.append_jsonl(self.rundir(k) + '/run_events.jsonl',
                          {'attempts': 1, 'checkpoint': ckpt, 'checkpoint_replica': replica, 'kind': 'nas_archive_complete',
                           'source_bytes': len(raw)})
        a['lcc'] = {'checkpoint_path': ckpt, 'checkpoint_sha256': sha(raw), 'epoch': epoch, 'global_step': gs}
        a['published'] = epoch

    def kill_pids(self, k):
        a = self.att[k]
        for key in ('child', 'driver'):
            self.live.pop(a[key][0], None)

    def fail(self, k, upto, failure_type='AcceleratorError', message=TIMEOUT_MESSAGE):
        a = self.att[k]
        for epoch in range(a['published'] + 1, upto + 1):
            self.publish_epoch(k, epoch)
        self.append_jsonl(self.rundir(k) + '/step_log_rank0.jsonl',
                          {'batch_idx': 1234, 'epoch': upto + 1, 'global_step': a['lcc']['global_step'] + 617})
        self.append_jsonl(self.rundir(k) + '/run_events.jsonl',
                          {'completed_epochs': upto, 'kind': 'run_failed', 'last_complete_checkpoint': dict(a['lcc']),
                           'message': message, 'type': failure_type})
        work = '%s/fr%d/s20261006' % (ROOT, k)
        self.write(work + '/stderr.txt', b'stand-in failure traceback\n', 'ab')
        self.write_json(work + '/exit.json', {'exit_code': 1, 'observed_utc': 'stand-in t=%d' % self.clock})
        self.live.pop(a['child'][0], None)
        self.write_json('%s/fr%d/serial_exit.json' % (ROOT, k),
                        {'error': "RuntimeError('Preserve failed seed without automatic restart: 20261006')", 'exit_code': 1,
                         'observed_utc': 'stand-in t=%d' % self.clock})
        self.live.pop(a['driver'][0], None)
        if 'after_fail' in self.hooks:
            self.hooks['after_fail'](self, k)

    def complete(self, k):
        a = self.att[k]
        for epoch in range(a['published'] + 1, 41):
            self.publish_epoch(k, epoch)
        work = '%s/fr%d' % (ROOT, k)
        self.write_json(work + '/s20261006/exit.json', {'exit_code': 0, 'observed_utc': 'stand-in t=%d' % self.clock})
        self.write_json(work + '/serial_exit.json', {'exit_code': 0, 'observed_utc': 'stand-in t=%d' % self.clock})
        self.kill_pids(k)

    def vanish(self, k):
        self.kill_pids(k)

    def serial_exit_only(self, k, value):
        self.write_json('%s/fr%d/serial_exit.json' % (ROOT, k), value)
        self.kill_pids(k)

    # ------------------------------------------------------------------ initial states
    def seed_a0011_failing(self, sources, fail_after):
        """a0011 running from a0010 epoch 25, failing after fail_after s exactly as #6179 read it back."""
        s = sections(P6179)
        serial_exit = json_block(s['serial_exit'])
        child_exit = json_block(s['s20261006 exit'])
        run_failed = json.loads(s['run_failed'][0])
        archives = json_lines(s['nas_archive_complete'])
        lineage = json_lines(s['lineage (last 3)'])
        steps = json_lines(s['step_log (last 3)'])
        run_id = lineage[-1]['run_id']
        for name in DOCS:
            self.write('%s/evo_nas_cuda_recovery11/%s' % (ROOT, name), (H / 'recovery11/observed/6151' / name).read_bytes())
        for name in ('run_three_seeds_nas.py', 'prepare_resume11.py'):
            self.write('%s/nas_cuda_recovery11/%s' % (ROOT, name), (H / 'recovery11' / name).read_bytes())
        driver, child = (1332925, '1332925'), (1333141, '1333141')     # pids from #6179 (start ticks are stand-ins)
        self.write_json(ROOT + '/fr11/serial_launch.json',
                        {'boot_id': 'stand-in', 'gpu_uuid': GPU1, 'pid': driver[0], 'start_ticks': driver[1],
                         'parse_receipt_sha256': self.cur['receipt_sha256'], 'script_sha256': self.cur['driver_sha256'],
                         'script': ROOT + '/nas_cuda_recovery11/run_three_seeds_nas.py'})
        self.write_json(ROOT + '/fr11/s20261006/launch.json',
                        {'pid': child[0], 'start_ticks': child[1], 'config_sha256': self.cur['config_sha256']})
        self.write(ROOT + '/fr11/s20261006/stderr.txt', b'stand-in stderr of a0011\n')
        root = '%s/runs/%s' % (ROOT, ident(11))
        rundir = '%s/runs/%s' % (root, run_id)
        for row in lineage:
            self.append_jsonl(root + '/RUN_LINEAGE.jsonl', row)
        for row in archives:
            self.append_jsonl(rundir + '/run_events.jsonl', row)
        for row in steps:
            self.append_jsonl(rundir + '/step_log_rank0.jsonl', row)
        for row, arch in zip([r for r in lineage if r['kind'] == 'checkpoint_complete'], archives):
            raw = ('stand-in checkpoint %s epoch %d\n' % (ident(11), row['epoch'])).encode()
            self.write(row['checkpoint_path'], raw)
            self.write(arch['checkpoint_replica'], raw)
            side = dumps({'replica': arch['checkpoint_replica'], 'stand_in': True})
            self.write(row['checkpoint_path'] + '.tensor_digests.json', side)
            self.write(arch['checkpoint_replica'] + '.tensor_digests.json', side)
        self.att[11] = {'run_id': run_id, 'branch': lineage[-1]['branch_id'], 'e0': 25, 'gs0': 47525, 'published': 27,
                        'lcc': run_failed['last_complete_checkpoint'], 'driver': driver, 'child': child}
        self.live.update([driver, child])

        def failure():
            self.append_jsonl(rundir + '/run_events.jsonl', run_failed)
            self.write_json(ROOT + '/fr11/s20261006/exit.json', child_exit)
            self.live.pop(child[0], None)
            self.write_json(ROOT + '/fr11/serial_exit.json', serial_exit)
            self.live.pop(driver[0], None)
            if 'after_fail' in self.hooks:
                self.hooks['after_fail'](self, 11)
        self.schedule(fail_after, failure)
        return {'run_failed': run_failed, 'child_exit': child_exit, 'serial_exit': serial_exit}

    def seed_a0012_running(self):
        """a0012 as deployed on 12-07 00:09: real package documents, driver and driver record; stand-in run tree."""
        for name in DOCS:
            self.write('%s/evo_nas_cuda_recovery12/%s' % (ROOT, name), (H / 'recovery12/observed/6181' / name).read_bytes())
        for name in ('run_three_seeds_nas.py', 'prepare_resume12.py'):
            self.write('%s/nas_cuda_recovery12/%s' % (ROOT, name), (H / 'recovery12' / name).read_bytes())
        serial_raw = (H / 'recovery12/observed/6184/serial_launch.json').read_bytes()
        self.write(ROOT + '/fr12/serial_launch.json', serial_raw)
        serial = json.loads(serial_raw)
        driver = (serial['pid'], str(serial['start_ticks']))
        child = (1438838, 'stand-in-1438838')
        self.write_json(ROOT + '/fr12/s20261006/launch.json',
                        {'pid': child[0], 'start_ticks': child[1], 'config_sha256': self.cur['config_sha256']})
        self.write(ROOT + '/fr12/s20261006/stderr.txt', b'stand-in stderr of a0012\n')
        receipt = json.loads((H / 'recovery12/observed/6181/TARGET_NAS_PARSE_RECEIPT.json').read_bytes())
        origin = receipt[0]['resume']
        self.begin_attempt(12, origin, driver, child)

    def begin_attempt(self, n, origin, driver, child):
        run_id, branch = self.run_ids(n)
        self.att[n] = {'run_id': run_id, 'branch': branch, 'e0': origin['epoch'], 'gs0': origin['global_step'],
                       'published': origin['epoch'], 'driver': driver, 'child': child,
                       'lcc': {'checkpoint_path': origin['checkpoint'], 'checkpoint_sha256': origin['sha256'],
                               'epoch': origin['epoch'], 'global_step': origin['global_step']}}
        root = '%s/runs/%s' % (ROOT, ident(n))
        self.append_jsonl(root + '/RUN_LINEAGE.jsonl',
                          {'kind': 'run_start', 'mode': 'resume', 'root_id': ident(n), 'run_id': run_id, 'branch_id': branch,
                           'resume_origin': {'epoch': origin['epoch'], 'root_id': origin['root_id'], 'run_id': origin['run_id'],
                                             'checkpoint_sha256': origin['sha256']}})
        self.append_jsonl(self.rundir(n) + '/run_events.jsonl', {'kind': 'parent_chain_verified'})
        self.append_jsonl(self.rundir(n) + '/run_events.jsonl', {'kind': 'rng_restored', 'at_completed_epoch': origin['epoch']})
        self.append_jsonl(self.rundir(n) + '/step_log_rank0.jsonl',
                          {'batch_idx': 0, 'epoch': origin['epoch'] + 1, 'global_step': origin['global_step']})
        self.append_jsonl(self.rundir(n) + '/step_log_rank0.jsonl',
                          {'batch_idx': 37, 'epoch': origin['epoch'] + 1, 'global_step': origin['global_step'] + 9})
        self.live.update([driver, child])
        self.start_outcome(n)

    # ------------------------------------------------------------------ stand-in scripts
    def stage(self, n, text):
        """Stand-in for stage_and_prepare<n>.sh: its asserts, its file staging, and the JSON part of prepare."""
        k = n - 1
        out = []
        old_work = lit(r"root/'(fr\d+)/s20261006/exit\.json'", text)
        assert old_work == 'fr%d' % k, old_work
        assert self.read_json('%s/%s/s20261006/exit.json' % (ROOT, old_work))['exit_code'] == 1
        control = '%s/%s' % (ROOT, lit(r"control=root/'(nas_cuda_recovery\d+)'", text))
        assert control == '%s/nas_cuda_recovery%d' % (ROOT, n), control
        assert not self.p(control).exists(), 'control exists'
        out.append('CL829_PREP_HEALTH {"stand_in": true}')
        files_line, = [l for l in text.split('\n') if l.startswith('files=')]
        files = ast.literal_eval(files_line[len('files='):])
        self.p(control).mkdir(parents=True)
        for name, item in files.items():
            raw = base64.b64decode(item['base64'], validate=True)
            assert sha(raw) == item['sha256']
            self.write(control + '/' + name, raw)
        if 'stage_after_files' in self.hooks:
            self.hooks['stage_after_files'](self, n, control)
        prep = files['prepare_resume%d.py' % n]
        out += self.prepare(n, base64.b64decode(prep['base64']).decode('utf-8'))
        if 'stage_after_prepare' in self.hooks:
            self.hooks['stage_after_prepare'](self, n)
        out.append('CL829_CUDA_FILES []')
        out.append('CL829_PREP%d_END' % n)
        real = self.hooks.get('real_12')
        if n == 12 and real:
            # the supervisor parses the real #6181 output; only the receipt digest is the stand-in one
            new_receipt = self.fsha(ROOT + '/evo_nas_cuda_recovery12/TARGET_NAS_PARSE_RECEIPT.json')
            return 0, P6181.read_text(encoding='utf-8').replace(real['R12'], new_receipt)
        return 0, '\n'.join(out) + '\n'

    def prepare(self, n, prep):
        """The JSON part of prepare_resume<n>.py (lines 17-86 of prepare_resume12.py), driven by its literals."""
        L = {'old': lit(r"OLD=ROOT/'([^']+)'", prep), 'dest': lit(r"DEST=ROOT/'([^']+)'", prep),
             'failed': lit(r"FAILED=ROOT/'([^']+)'", prep), 'failed_run': lit(r"FAILED_RUN='([0-9a-f]+)'", prep),
             'identity': lit(r"IDENTITY='([^']+)'", prep), 'source_sha': lit(r"assert sha\(source\)=='([0-9a-f]{64})'", prep),
             'receipt_sha': lit(r"assert sha\(old_receipt\)=='([0-9a-f]{64})'", prep), 'work': lit(r"work=ROOT/'([^']+)'", prep),
             'epochs': lit(r"failure\['completed_epochs'\]==(\d+)", prep, int),
             'gs': lit(r"checkpoint\['global_step'\]==(\d+)", prep, int),
             'ckpt_sha': lit(r"assert checkpoint\['checkpoint_sha256'\]=='([0-9a-f]{64})'", prep),
             'next_glob': lit(r"glob\('(epoch=\d+\*)'\)", prep),
             'reg_last': lit(r"registration\['attempt_ids'\]\[-1\]=='([^']+)'", prep),
             'failed_attempt': lit(r"'failed_attempt':'([^']+)'", prep), 'disposition': lit(r"'disposition':'([^']*)'", prep),
             'mine': lit(r"r\['run_identity'\]=='([^']+)'", prep),
             'controlled_stop': lit(r"(controlled_stop_a\d+\.json)", prep), 'mount_lost': lit(r"(mount_lost_a\d+\.json)", prep),
             'origin_epoch': lit(r"'epoch':(\d+),'global_step':\d+\}", prep, int)}
        OLD, DEST, FAILED = ROOT + '/' + L['old'], ROOT + '/' + L['dest'], ROOT + '/' + L['failed']
        IDENTITY = L['identity']

        def b(logical):
            return {'path': logical, 'sha256': self.fsha(logical)}

        def w(name, value):
            self.write_json(DEST + '/' + name, value)
            return b(DEST + '/' + name)
        source = OLD + '/MTR_WOMD_S20261006_NAS.json'
        assert self.fsha(source) == L['source_sha'], 'source config sha'
        previous = self.read_json(source)
        assert self.fsha(OLD + '/TARGET_NAS_PARSE_RECEIPT.json') == L['receipt_sha'], 'old receipt sha'
        work = ROOT + '/' + L['work']
        failed_exit = self.read_json(work + '/exit.json')
        assert failed_exit['exit_code'] == 1
        events_path = FAILED + '/runs/' + L['failed_run'] + '/run_events.jsonl'
        events = [json.loads(l) for l in self.p(events_path).read_bytes().splitlines()]
        failure, = [e for e in events if e.get('kind') == 'run_failed']
        assert failure['completed_epochs'] == L['epochs'] and failure['type'] == 'AcceleratorError'
        assert 'the launch timed out and was terminated' in failure['message']
        rows = [json.loads(l) for l in self.p(FAILED + '/RUN_LINEAGE.jsonl').read_bytes().splitlines()]
        checkpoint = rows[-1]
        assert checkpoint['kind'] == 'checkpoint_complete' and checkpoint['epoch'] == L['epochs'] and checkpoint['global_step'] == L['gs']
        assert checkpoint['checkpoint_sha256'] == L['ckpt_sha'] == failure['last_complete_checkpoint']['checkpoint_sha256']
        assert not list(self.p(FAILED + '/checkpoints').glob(L['next_glob']))
        assert L['origin_epoch'] == L['epochs']
        origin = {'root_id': checkpoint['root_id'], 'run_id': checkpoint['run_id'], 'checkpoint': checkpoint['checkpoint_path'],
                  'sha256': checkpoint['checkpoint_sha256'], 'epoch': L['epochs'], 'global_step': L['gs']}
        receipt = self.read_json(origin['checkpoint'] + '.tensor_digests.json')
        assert self.p(origin['checkpoint']).stat().st_size == self.p(receipt['replica']).stat().st_size
        assert self.p(origin['checkpoint'] + '.tensor_digests.json').read_bytes() == self.p(receipt['replica'] + '.tensor_digests.json').read_bytes()
        last_archive = [e for e in events if e.get('kind') == 'nas_archive_complete'][-1]
        assert last_archive['checkpoint'] == origin['checkpoint'] and last_archive['attempts'] == 1
        assert not self.p(DEST).exists() and not self.p(ROOT + '/runs/' + IDENTITY).exists()
        self.p(DEST).mkdir(parents=True)          # (the real prepare also copies entry_evo by digest: not simulated)
        old_restart = previous['mtr']['restart']
        assert self.fsha(old_restart['path']) == old_restart['sha256']
        prior = self.read_json(old_restart['path'])
        reg = prior['evidence']['attempt_registration']
        assert self.fsha(reg['path']) == reg['sha256']
        registration = self.read_json(reg['path'])
        assert registration['attempt_ids'][-1] == L['reg_last']
        registration['attempt_ids'].append(IDENTITY)
        attempt_registration = w('registration_s20261006_nas.json', registration)
        restart = w('restart_s20261006_nas.json', {
            'identity': registration['identity'], 'attempt_id': IDENTITY, 'basis': registration['approved_restart_bases'][0],
            'training_curve_used': False, 'replica_migration': prior['replica_migration'],
            'evidence': {'attempt_registration': attempt_registration, 'completed_epoch': L['epochs'],
                         'checkpoint_sha256': origin['sha256'], 'failed_attempt': L['failed_attempt'],
                         'failed_exit': failed_exit, 'failure_events': b(events_path), 'failed_stderr': b(work + '/stderr.txt'),
                         'failure': failure, 'parent_config': b(source), 'disposition': L['disposition']}})
        appbind = previous['fields']['formal_run_application']['value']
        assert self.fsha(appbind['path']) == appbind['sha256']
        app = self.read_json(appbind['path'])
        mine, = [r for r in app['runs'] if r['run_identity'] == L['mine']]
        mine.update(run_identity=IDENTITY, output_dir=ROOT + '/runs/' + IDENTITY,
                    controlled_stop={'control_path': ROOT + '/control/cl829-mtr-womd-s20261006/' + L['controlled_stop']})
        application = w('application_nas.json', app)
        documents = {}
        for seed in (20261006, 20261007, 20261008):
            doc = self.read_json('%s/MTR_WOMD_S%d_NAS.json' % (OLD, seed))
            f = doc['fields']
            f['formal_run_application']['value'] = application
            if seed == 20261006:
                for key in ('run_identity', 'output_dir', 'controlled_stop'):
                    f[key]['value'] = mine[key]
                if not self.hooks.get('skip_parent_root'):
                    f['parent_roots']['value'] += [{'root_id': L['failed_attempt'], 'path': FAILED,
                                                    'lineage_sha256': self.fsha(FAILED + '/RUN_LINEAGE.jsonl')}]
                if self.p(FAILED + '/verification_records.jsonl').is_file():
                    f['verification_roots']['value'].append(b(FAILED + '/verification_records.jsonl'))
                doc['mtr']['restart'] = restart
                doc['mtr']['mount_status_path'] = ROOT + '/control/cl829-mtr-womd-s20261006/' + L['mount_lost']
            documents[seed] = (doc, w('MTR_WOMD_S%d_NAS.json' % seed, doc))
        results = []
        for seed, (doc, config) in documents.items():
            mode = 'resume' if seed == 20261006 else 'train'
            r = {'seed': seed, 'mode': mode, 'config': config, 'resolve': 'PASS', 'check_flow': 'PASS',
                 'mtr_check_options': 'PASS', 'application_loader': 'PASS', 'replica': doc['mtr']['replica']}
            if seed == 20261006:
                r.update(resume=origin, binding_config_sha256=BINDING, scientific_binding_equal_to_parent=True)
            results.append(r)
        w('TARGET_NAS_PARSE_RECEIPT.json', results)
        return ['CL829_CUDA_RESUME_PREPARED ' + json.dumps(results, sort_keys=True),
                'CL829_CUDA_RESUME_RECEIPT_SHA ' + self.fsha(DEST + '/TARGET_NAS_PARSE_RECEIPT.json')]

    def launch(self, n, text):
        """Stand-in for launch_verify<n>.sh: the asserts of the submit part, a finite-driver record, the verify asserts."""
        package = '%s/evo_nas_cuda_recovery%d' % (ROOT, n)
        control = '%s/nas_cuda_recovery%d' % (ROOT, n)
        assert lit(r"package=root/'(evo_nas_cuda_recovery\d+)'", text) == 'evo_nas_cuda_recovery%d' % n
        receipt_sha = lit(r"receipt_sha='([0-9a-f]{64})'", text)
        if self.fsha(package + '/TARGET_NAS_PARSE_RECEIPT.json') != receipt_sha:
            return 1, 'AssertionError receipt sha (stand-in launch)\n'
        assert self.read_json('%s/fr%d/s20261006/exit.json' % (ROOT, n - 1))['exit_code'] != 0
        if self.p('%s/fr%d' % (ROOT, n)).exists():
            return 1, 'AssertionError fr exists (stand-in launch)\n'
        driver_sha = lit(r"script\.read_bytes\(\)\)\.hexdigest\(\)=='([0-9a-f]{64})'", text)
        if self.fsha(control + '/run_three_seeds_nas.py') != driver_sha:
            return 1, 'AssertionError driver sha (stand-in launch)\n'
        mode = self.hooks.get('launch_mode', {}).get(n, 'ok')
        if mode == 'not_submitted':
            return 1, 'Traceback (stand-in): submit refused before Popen\n'
        receipt = self.read_json(package + '/TARGET_NAS_PARSE_RECEIPT.json')
        origin = receipt[0]['resume']
        config_sha = self.fsha(package + '/MTR_WOMD_S20261006_NAS.json')
        real = n == 12 and self.hooks.get('real_12')
        if real:
            text12 = P6184.read_text(encoding='utf-8').replace(real['R12'], receipt_sha).replace(real['C12'], config_sha)
            sub = json.loads(tagged(text12, 'CL829_CUDA_SUBMITTED')[0])
            rb = json.loads(tagged(text12, 'CL829_CUDA_READBACK')[0])
            driver, child = (sub['pid'], str(rb['serial_launch'].get('start_ticks', 'stand-in'))), (rb['launch']['pid'], str(rb['launch']['start_ticks']))
        else:
            driver, child = (self.new_pid(), 'stand-in'), (self.new_pid(), 'stand-in')
        submitted = {'observed_utc': 'stand-in t=%d' % self.clock, 'pid': driver[0], 'script': control + '/run_three_seeds_nas.py',
                     'script_sha256': driver_sha, 'parse_receipt_sha256': receipt_sha, 'scope': 'stand-in submit'}
        self.write_json(control + '/serial_submission.json', submitted)
        serial = {'boot_id': 'stand-in', 'gpu_uuid': GPU1, 'pid': driver[0], 'start_ticks': driver[1],
                  'parse_receipt_sha256': receipt_sha, 'script_sha256': driver_sha, 'script': control + '/run_three_seeds_nas.py'}
        self.write_json('%s/fr%d/serial_launch.json' % (ROOT, n), serial)
        launch = {'pid': child[0], 'start_ticks': child[1], 'config_sha256': config_sha}
        self.write_json('%s/fr%d/s20261006/launch.json' % (ROOT, n), launch)
        self.write('%s/fr%d/s20261006/stderr.txt' % (ROOT, n), b'stand-in stderr\n')
        self.begin_attempt(n, origin, driver, child)
        out = ['CL829_CUDA_SUBMITTED ' + json.dumps(submitted, sort_keys=True), 'CL829_CUDA_FILES []', 'CL829_SUBMIT%d_DONE' % n]
        # the verify part's literal asserts, against the stand-in run
        checks = [(lit(r"work=root/'(fr\d+)'", text), 'fr%d' % n), (lit(r"out=root/'runs/([^']+)'", text), ident(n)),
                  (lit(r"step\['epoch'\]==(\d+)", text, int), origin['epoch'] + 1),
                  (lit(r"step\['global_step'\]>=(\d+)", text, int), origin['global_step'] + 2),
                  (lit(r"launch\['config_sha256'\]=='([0-9a-f]{64})'", text), config_sha),
                  (lit(r"e\['at_completed_epoch'\]==(\d+)", text, int), origin['epoch']),
                  (lit(r"first\['epoch'\]==(\d+)", text, int), origin['epoch'] + 1),
                  (lit(r"first\['global_step'\]==(\d+)", text, int), origin['global_step'])]
        bad = [c for c in checks if c[0] != c[1]]
        if bad or mode == 'verify_fails':
            out.append('Traceback (stand-in verify): %r' % (bad or 'no qualified resumed progress'))
            return 1, '\n'.join(out) + '\n'
        if real:
            return 0, text12
        events = [{'kind': 'parent_chain_verified'}, {'kind': 'rng_restored', 'at_completed_epoch': origin['epoch']}]
        if mode == 'no_rng_event':
            events = events[:1]
        first = {'batch_idx': 0, 'epoch': origin['epoch'] + 1, 'global_step': origin['global_step']}
        readback = {'observed_utc': 'stand-in t=%d' % self.clock, 'launch': launch, 'first_step': first,
                    'last_step': {'batch_idx': 37, 'epoch': origin['epoch'] + 1, 'global_step': origin['global_step'] + 9},
                    'serial_launch': serial, 'serial_exit': None, 'recovery_events': events,
                    'later_seeds_launched': {'20261007': False, '20261008': False}}
        out += ['CL829_CUDA_READBACK ' + json.dumps(readback, sort_keys=True), 'CL829_CUDA_RUNTIME_FILES []', 'CL829_VERIFY%d_END' % n]
        return 0, '\n'.join(out) + '\n'


def make_fake_host(ns, world, opts):
    """A subclass of the supervisor's own Host whose every access goes to the stand-in World."""
    Base = ns['Host']

    class FakeHost(Base):
        def p(self, logical):
            return world.p(logical)

        def now(self):
            return world.clock

        def sleep(self, seconds):
            world.clock += seconds
            world.tick()

        def alive(self, record):
            return world.live.get(record.get('pid')) == str(record.get('start_ticks'))

        def identity(self, pid):
            return {'pid': pid, 'start_ticks': 'stand-in', 'boot_id': 'stand-in'}

        def task_processes(self, watched):
            world.calls.append({'t': world.clock, 'call': 'task_processes', 'watched': list(watched)})
            return list(opts.get('task_processes', []))

        def card(self):
            fn = opts.get('card')
            return fn(world) if fn else [GPU1, BUS1, '7569', '24582', '73']

        def disk_free(self):
            return opts.get('disk_free', 400 * 2 ** 30)

        def run_bash(self, script, out, err, timeout):
            name = Path(str(script)).name
            text = Path(str(script)).read_text(encoding='utf-8')
            world.calls.append({'t': world.clock, 'call': 'run_bash', 'script': name, 'timeout': timeout,
                                'script_sha256': sha(text.encode('utf-8'))})
            n = int(re.search(r'(\d+)\.sh$', name).group(1))
            if 'before_bash' in opts:
                opts['before_bash'](world, name, n)
            override = opts.get('bash', {}).get((name.split('%d' % n)[0], n))
            try:
                if override is not None:
                    rc, stdout = override(world, n, text)
                elif name.startswith('stage_and_prepare'):
                    rc, stdout = world.stage(n, text)
                elif name.startswith('launch_verify'):
                    rc, stdout = world.launch(n, text)
                else:
                    raise AssertionError('unexpected script ' + name)
            except Exception as exc:   # any failure of a stand-in script = that script failed (rc 1), text kept
                rc, stdout = 1, 'stand-in script raised: %r\n' % (exc,)
            with open(str(out), 'xb') as o, open(str(err), 'xb') as e:
                o.write(stdout.encode('utf-8'))
                e.write(b'')
            if 'after_bash' in opts:
                opts['after_bash'](world, name, n)
            return rc

    return FakeHost()
