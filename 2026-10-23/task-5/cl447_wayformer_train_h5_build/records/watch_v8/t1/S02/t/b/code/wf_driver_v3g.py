#!/usr/bin/env python3
"""CL447 Wayformer train-H5 driver (243).  Step for step serial_driver.run_train_batch (v4.1, 4ef75682...), without
ledger calls, plus a cross-model check against the AutoBot root of the same batch.

Per batch:  space gate (local budget, below) -> mkdir product -> WRITE shell (run_full_wayformer_h5.py) -> exit proof
-> [exit 1 accepted only by serial_driver.train_write_accept, unchanged] -> EXPECT shell (expected_set.py, unchanged;
S from the frozen trajectory_filter, then checker dee55254 with expectation = S against THIS product) -> exit proof
-> serial_driver.judge_expected (unchanged: membership, fields, order, H == S, D = S xor A) -> VERIFY shell
(verify_full_h5_wf.py) -> exit proof -> d_parent.product_checks + serial_driver.product_acceptance (unchanged)
-> XCHECK shell (wf_xcheck.py, product read-only) -> two tree snapshots + sha256 manifest -> PASS receipt.
Reused unchanged and imported by bound SHA from the AutoBot code dir: d_parent.py, serial_driver.py, v4_rules.py,
expected_set.py, dev_filter_confirm.py, supervisor.py, verify_full_h5.py; cross_stage_ledger.py only for its
read-only _tree_state / _processes_referencing (no ledger RPC is made).
Shell: d_parent.shell_command (systemd-run --user --scope MemoryMax/MemorySwapMax=0/CPUQuota=100% + unshare +
supervisor PID 1 + Landlock + rlimits), unchanged.

Local budget (replaces the ledger; protocol 1.9): before a batch is started,
   free(/mnt/disk1) - sum(reservation - allocated) over in-flight batches - this reservation >= floor (4.00e12 B)
   committed wayformer bytes + in-flight reservations + this reservation + dev reserve <= cap (2.25e12 B)
Each check is appended to space_ledger.jsonl.  A failed check stops the driver (no shrinking, no config change).
Control: <runtime>/<stop_file> (default STOP; exists -> no new batch is started), <runtime>/<lanes_file> (default LANES; 1 to 3).
v3: config keys stop_file / lanes_file / exclude_batches / external_inflight let a new driver run beside an older one finishing
its last batch (no shared control file, the excluded batch is never claimed, its reservation stays in the space gate).
v3e: config auto_retry_external_kill = N retries a batch whose shell was SIGKILLed from outside (e.g. systemd-oomd).
v3f (supplement 09): on each external kill a memory snapshot is written; 1st kill -> retry, 2nd -> lanes file set to 1 and
wait until no other CL447 shell runs, then retry; 3rd -> stop (config prior_kills counts kills before this driver).
v3g (supplement 10): while such a solo retry waits or runs no lane claims another batch, and whichever lane is idle may run it.
v3c: config serialized_roles (e.g. EXPECT, XCHECK) + serial_lock_file: those shells take an exclusive flock so that only one
seek-heavy stage runs on the disk at a time; WRITE / VERIFY shells are not serialized.  A batch whose PASS receipt
exists is skipped (resume); a batch with a failed attempt stops the driver until a new attempt is requested
explicitly (attempt numbers grow; nothing is deleted).
argv: gate|batch|run <config.json> <config-sha256> [<batch-id>]
      launch <config.json> <config-sha256> <mode> [<batch-id>]   (detached: setsid, nice 19, ionice best-effort 7)"""
import collections
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

sys.dont_write_bytecode = True
SCHEMA = 'cl447-wf-config-v1'
SIDECAR_MARGIN = 512 * 1024 * 1024
XCHECK_RECEIPT = 'supervisor_receipt_xcheck.json'
LOCK = threading.RLock()  # re-entrant: space_gate appends to the ledger while holding it


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def now_iso():
    return time.strftime('%Y-%m-%dT%H:%M:%S%z')


def log(**kw):
    with LOCK:
        print(json.dumps({'t': now_iso(), 't_ns': time.time_ns(), **kw}, sort_keys=True, default=str), flush=True)


def load_json(path):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None


def write_new(path, obj):
    data = json.dumps(obj, sort_keys=True, indent=1, default=str).encode('utf-8')
    with open(path, 'xb') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    return hashlib.sha256(data).hexdigest()


def append_line(path, obj):
    with LOCK:
        with open(path, 'a', encoding='utf-8') as handle:
            handle.write(json.dumps(obj, sort_keys=True, default=str) + '\n')
            handle.flush()
            os.fsync(handle.fileno())


def load_module(path, digest, name):
    if sha_file(path) != digest:
        raise SystemExit('code SHA mismatch: %s' % path)
    spec = importlib.util.spec_from_file_location(name, str(path))
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def reservation(targets, unit):
    """d_parent.batch_reservation's formula with the Wayformer per-target unit: ceil4K(targets x unit x 1.25) + 512 MiB."""
    if type(targets) is not int or targets <= 0 or type(unit) is not int or unit <= 0:
        raise ValueError('targets and unit must be positive ints')
    logical = (targets * unit * 5 + 3) // 4
    return ((logical + 4095) // 4096) * 4096 + SIDECAR_MARGIN


class Env:
    def __init__(self, cfg_path, cfg_sha):
        raw = Path(cfg_path).read_bytes()
        if hashlib.sha256(raw).hexdigest() != cfg_sha:
            raise SystemExit('config SHA mismatch')
        cfg = json.loads(raw)
        if cfg.get('schema') != SCHEMA:
            raise SystemExit('config schema mismatch')
        self.cfg, self.cfg_sha = cfg, cfg_sha
        for name, b in cfg['wf_code'].items():
            if sha_file(b['path']) != b['sha256']:
                raise SystemExit('CL447 code SHA mismatch: ' + name)
        ab = Path(cfg['autobot_code_dir'])
        sys.path[:0] = [str(ab), cfg['c_dir']]
        self.D = load_module(ab / 'd_parent.py', cfg['autobot_code_sha256']['d_parent.py'], 'd_parent')
        self.R = load_module(ab / 'v4_rules.py', cfg['autobot_code_sha256']['v4_rules.py'], 'v4_rules')
        self.SD = load_module(ab / 'serial_driver.py', cfg['autobot_code_sha256']['serial_driver.py'], 'serial_driver')
        self.C = load_module(Path(cfg['c_dir']) / 'cross_stage_ledger.py', cfg['cross_stage_ledger_sha256'], 'cross_stage_ledger')
        for name in ('supervisor.py', 'expected_set.py', 'dev_filter_confirm.py', 'verify_full_h5.py'):
            if sha_file(ab / name) != cfg['autobot_code_sha256'][name]:
                raise SystemExit('AutoBot code SHA mismatch: ' + name)
        self.runtime = Path(cfg['runtime_dir'])
        self.progress = self.runtime / 'progress.jsonl'
        self.space = self.runtime / 'space_ledger.jsonl'
        self.inflight = {}

    def free_bytes(self):
        st = os.statvfs(self.cfg['project_root'])
        return st.f_bavail * st.f_frsize

    def committed_bytes(self):
        total = 0
        for rx in sorted(self.runtime.glob('*/attempt-*/BATCH_RECEIPT.json')):
            r = load_json(rx) or {}
            if r.get('status') == 'PASS':
                total += int(r['tree_state']['actual_allocated_bytes'])
        return total

    def space_gate(self, batch_id, res, root):
        with LOCK:
            infl = {}
            for b, (broot, r) in self.inflight.items():
                alloc = self.C._tree_state(Path(broot))['actual_allocated_bytes'] if Path(broot).exists() else 0
                infl[b] = {'reservation': r, 'allocated': alloc}
            # v3: batches being finished by another (older) driver process count at their full reservation until
            # their PASS receipt exists; their already-written bytes are subtracted like any in-flight batch.
            for e in self.cfg['batches']:
                b = e['batch_id']
                if b in self.cfg.get('external_inflight', []) and not passed(self, b):
                    broot = Path(self.cfg['h5_dir']) / ('%s-wayformer-full' % b)
                    alloc = self.C._tree_state(broot)['actual_allocated_bytes'] if broot.exists() else 0
                    infl['external:' + b] = {'reservation': reservation(e['targets'], self.cfg['wf_unit_per_target']),
                                             'allocated': alloc}
            free = self.free_bytes()
            unwritten = sum(max(0, v['reservation'] - v['allocated']) for v in infl.values())
            committed = self.committed_bytes()
            row = {'t': now_iso(), 'event': 'space_gate', 'batch_id': batch_id, 'free_bytes': free,
                   'floor_bytes': self.cfg['floor_bytes'], 'inflight': infl, 'inflight_unwritten': unwritten,
                   'this_reservation': res, 'free_after_worst_case': free - unwritten - res,
                   'wayformer_committed_bytes': committed, 'dev_reserve_bytes': self.cfg['dev_reserve_bytes'],
                   'cap_bytes': self.cfg['cap_bytes'],
                   'wayformer_after_worst_case': committed + sum(v['reservation'] for v in infl.values()) + res
                                                  + self.cfg['dev_reserve_bytes']}
            row['floor_ok'] = row['free_after_worst_case'] >= self.cfg['floor_bytes']
            row['cap_ok'] = row['wayformer_after_worst_case'] <= self.cfg['cap_bytes']
            row['ok'] = row['floor_ok'] and row['cap_ok']
            append_line(self.space, row)
            if row['ok']:
                self.inflight[batch_id] = (str(root), res)
            return row

    def space_reading(self, label):
        row = {'t': now_iso(), 'event': 'reading', 'label': label, 'free_bytes': self.free_bytes(),
               'wayformer_committed_bytes': self.committed_bytes(), 'floor_bytes': self.cfg['floor_bytes'],
               'cap_bytes': self.cfg['cap_bytes']}
        append_line(self.space, row)
        return row


def batch_cfg(env, entry, unit):
    cfg = env.cfg
    b = {k: cfg[k] for k in ('python', 'e_dir', 'e_sha256', 'unitraj_root', 'unitraj_source_sha256', 'provenance_base_dataset',
                             'read_config', 'tmpfs_bytes', 'rlimit_as_bytes', 'wall_seconds', 'memory_max_bytes',
                             'checker_timeout_seconds', 'metadrive_sha256', 'a_ego_exclusions', 'project_root')}
    b.update({k: entry[k] for k in ('batch_id', 'a_targets', 'scene_manifest', 'conversion_binding', 'start_tokens',
                                    'dataset_mapping', 'scenario_root', 'targets', 'autobot_root',
                                    'autobot_trainorder_root')})
    b['expected_scene_count'] = entry['anchors']
    b['identity_binding'] = entry.get('conversion_binding') or entry.get('start_tokens')
    b['code_dir'] = cfg['autobot_code_dir']  # expected_set.py / dev_filter_confirm.py / v4_rules.py live there
    b['code_sha256'] = cfg['autobot_code_sha256']
    b['reservation_targets'] = entry['targets']
    b['unit'] = unit
    return b


def shell(env, bcfg, fsize, write_dir, receipt_name):
    s = env.SD.shell_section(bcfg, fsize, write_dir, 'WRITE')
    s['receipt_name'] = receipt_name
    return s


class Batch:
    def __init__(self, env, entry, gate=False, attempt=None):
        self.env, self.entry, self.gate = env, entry, gate
        cfg = env.cfg
        unit = cfg['gate_unit_per_target'] if gate else cfg['wf_unit_per_target']
        self.bcfg = batch_cfg(env, entry, unit)
        bid = entry['batch_id']
        self.name = ('gate-' + bid) if gate else bid
        if attempt is None:
            attempt = 1
            while (env.runtime / self.name / ('attempt-%d' % attempt)).exists():
                attempt += 1
        self.attempt = attempt
        self.bdir = env.runtime / self.name / ('attempt-%d' % attempt)
        suffix = '' if attempt == 1 else '-a%d' % attempt
        prod = ('gate-%s-wayformer-sample' % bid) if gate else ('%s-wayformer-full' % bid)
        self.output = Path(cfg['h5_dir']) / (prod + suffix)
        self.bcfg['output_root'] = str(self.output)
        targets = cfg['gate_targets'] if gate else entry['targets']
        self.res = reservation(targets, unit)
        self.runs, self.plan_sha, self.units = {}, {}, []
        self.receipt = {'schema': 'cl447-batch-receipt-v1', 'batch_id': bid, 'gate': gate, 'attempt': attempt,
                        'output_root': str(self.output), 'reservation_bytes': self.res, 'unit_per_target': unit,
                        'config_sha256': env.cfg_sha, 'steps': []}

    def step(self, name, **kw):
        self.receipt['steps'].append({'step': name, 't': now_iso(), 't_ns': time.time_ns(), **kw})
        log(event='step', batch=self.name, attempt=self.attempt, step=name,
            **{k: v for k, v in kw.items() if k in ('returncode', 'ok', 'status', 'statuses')})

    def launch(self, role):
        env, b, cfg = self.env, self.bcfg, self.env.cfg
        common = {'batch_id': b['batch_id'], 'output_root': b['output_root'], 'e_dir': b['e_dir'],
                  'unitraj_root': b['unitraj_root']}
        if role == 'WRITE':
            plan = {'schema': 'cl61-batch-plan-v1', 'batch_id': b['batch_id'], 'role': role,
                    'shell': shell(env, b, self.res, self.output, 'supervisor_receipt.json'),
                    'writer': {**common, 'python': b['python'], 'e_sha256': b['e_sha256'],
                               'unitraj_source_sha256': b['unitraj_source_sha256'],
                               'provenance_base_dataset': b['provenance_base_dataset'], 'read_config': b['read_config'],
                               'wf_native': cfg['wf_code']['wf_native.py'],
                               'a_targets': b['a_targets'], 'scene_manifest': b['scene_manifest'],
                               'conversion_binding': b.get('conversion_binding'), 'start_tokens': b.get('start_tokens'),
                               'dataset_mapping': b['dataset_mapping'], 'scenario_root': b['scenario_root'],
                               'expected_scene_count': b['expected_scene_count'], 'reservation_bytes': self.res,
                               'checker_mode': 'READ_ONLY_PRODUCTION', 'checker_timeout_seconds': b['checker_timeout_seconds']}}
            if self.gate:
                plan['writer']['gate_sample'] = cfg['gate_sample']
            worker = [b['python'], '-B', '-I', cfg['wf_code']['run_full_wayformer_h5.py']['path']]
        elif role == 'EXPECT':
            plan, worker = env.SD.expect_plan(b, 'EXPECT', self.output, self.res)
        elif role == 'VERIFY':
            gate_out = Path(cfg['gate_product'])
            sample = {'h5': {'path': str(gate_out / '0.h5'), 'sha256': cfg['gate_h5_sha256']},
                      'file_list': {'path': str(gate_out / 'file_list.pkl'), 'sha256': cfg['gate_file_list_sha256']},
                      'compare': b['batch_id'] == cfg['gate_batch_id']}
            plan = {'schema': 'cl61-batch-plan-v1', 'batch_id': b['batch_id'], 'role': role,
                    'shell': shell(env, b, self.res, self.output, 'supervisor_receipt_verify.json'),
                    'verify': {**common, 'writer_sha256': b['e_sha256']['run_dynamic_autobot_sample.py'], 'sample': sample,
                               'wf_native': cfg['wf_code']['wf_native.py'],
                               'verify_v22': {'path': str(Path(cfg['autobot_code_dir']) / 'verify_full_h5.py'),
                                              'sha256': cfg['autobot_code_sha256']['verify_full_h5.py']}}}
            worker = [b['python'], '-B', '-I', cfg['wf_code']['verify_full_h5_wf.py']['path']]
        elif role == 'XCHECK':
            xdir = self.bdir / 'xcheck'
            xdir.mkdir()
            plan = {'schema': 'cl447-xcheck-plan-v1', 'batch_id': b['batch_id'], 'role': role,
                    'shell': shell(env, b, 256 * 1024 * 1024, xdir, XCHECK_RECEIPT),
                    'xcheck': {'batch_id': b['batch_id'], 'wayformer_root': str(self.output),
                               'autobot_root': b['autobot_root'],
                               'autobot_trainorder_file_list': str(Path(b['autobot_trainorder_root']) / 'file_list.pkl'),
                               'verify_v22': {'path': str(Path(cfg['autobot_code_dir']) / 'verify_full_h5.py'),
                                              'sha256': cfg['autobot_code_sha256']['verify_full_h5.py']},
                               'output': str(xdir / 'xcheck.json')}}
            worker = [b['python'], '-B', '-I', cfg['wf_code']['wf_xcheck.py']['path']]
        else:
            raise ValueError(role)
        plan_path = self.bdir / ('plan_%s.json' % role.lower())
        plan['shell']['worker_argv'] = worker + [str(plan_path)]
        data = json.dumps(plan, sort_keys=True, indent=1).encode('utf-8')
        with open(plan_path, 'xb') as handle:
            handle.write(data)
        self.plan_sha[role] = hashlib.sha256(data).hexdigest()
        unit = env.D.unit_name(self.name)
        self.units.append(unit)
        log(event='shell_start', batch=self.name, role=role, unit=unit, plan_sha256=self.plan_sha[role])
        seen = collections.Counter()

        def on_line(row):
            seen['n'] += 1
            if row.get('kind') != 'heartbeat' or seen['n'] % 60 == 1:
                log(event='supervisor_line', batch=self.name, role=role, row=row)
        run = env.D.launch_shell(unit, env.D.shell_command(unit, b['memory_max_bytes'], b['python'],
                                                          str(Path(cfg['autobot_code_dir']) / 'supervisor.py'), str(plan_path)),
                                 b['wall_seconds'] + 600, str(self.bdir / ('shell_%s.stderr' % role.lower())), on_line=on_line)
        run.update(role=role, plan_sha256=self.plan_sha[role], wall_seconds=b['wall_seconds'],
                   receipt_path=str(Path(plan['shell']['product_dir']) / plan['shell']['receipt_name']),
                   report_dir=str(plan['shell']['product_dir']))
        self.runs[role] = env.SD.compact_run(run)
        log(event='shell_end', batch=self.name, role=role, returncode=run['returncode'], killed_by_parent=run['killed_by_parent'])
        return run

    def proof(self, run):
        env = self.env
        root = self.output if run['role'] != 'XCHECK' else Path(run['report_dir'])
        p = env.D.exit_proof(run['unit'], run['outer'], str(root), env.C._processes_referencing)
        rx = load_json(run['receipt_path'])
        p['receipt_plan_sha256_matches'] = bool(rx) and rx.get('plan_sha256') == run['plan_sha256']
        p['swap_peak_zero'] = bool(rx) and str((rx.get('cgroup_final') or {}).get('memory.swap.peak')) == '0'
        p['receipt_clean'] = env.SD.receipt_clean(rx)
        p['memory_peak'] = (rx or {}).get('cgroup_final', {}).get('memory.peak') if rx else None
        p['ok'] = p['ok'] and p['receipt_plan_sha256_matches'] and p['swap_peak_zero']
        return p

    def shell_step(self, role):
        # v3c: seek-heavy roles (config serialized_roles) run one at a time across lanes and driver processes
        # (exclusive flock on <runtime>/<serial_lock_file>); the wait is recorded, the shell itself is unchanged.
        lock_handle, waited = None, 0.0
        if role in self.env.cfg.get('serialized_roles', []):
            import fcntl
            t_wait = time.time()
            lock_handle = open(self.env.runtime / self.env.cfg.get('serial_lock_file', 'DISKHEAVY.lock'), 'a')
            fcntl.flock(lock_handle.fileno(), fcntl.LOCK_EX)
            waited = round(time.time() - t_wait, 1)
            self.step('serial_lock_acquired', role=role, waited_seconds=waited)
        try:
            run = self.launch(role)
        finally:
            if lock_handle is not None:
                lock_handle.close()
        self.step('shell_' + role, returncode=run['returncode'], killed_by_parent=run['killed_by_parent'], lock_wait_seconds=waited,
                  seconds=round((run['ended_unix_ns'] - run['started_unix_ns']) / 1e9, 1),
                  last_line=run['lines'][-1] if run['lines'] else None, stderr_tail=run['stderr'][-2000:])
        p = self.proof(run)
        self.step('exit_proof_' + role, result=p, ok=p['ok'])
        if not p['ok']:
            raise RuntimeError('exit proof failed after ' + role)
        return run

    def execute(self):
        env, D, SD = self.env, self.env.D, self.env.SD
        self.bdir.mkdir(parents=True)
        t0 = time.time()
        try:
            if self.output.exists() or self.output.is_symlink():
                raise RuntimeError('product dir already exists; no overwrite')
            gate_row = env.space_gate(self.name, self.res, self.output)
            self.step('space_gate', result=gate_row, ok=gate_row['ok'])
            if not gate_row['ok']:
                self.receipt['stop_class'] = 'SPACE'
                raise RuntimeError('space gate failed (floor %s, cap %s)' % (gate_row['floor_ok'], gate_row['cap_ok']))
            self.output.mkdir(mode=0o755)
            self.step('mkdir', path=str(self.output))
            run = self.shell_step('WRITE')
            write_accepted = False
            if run['returncode'] != 0:
                if self.gate:
                    raise RuntimeError('gate WRITE shell returned %d' % run['returncode'])
                accept = SD.train_write_accept(self.output, run, self.bcfg)
                self.step('write_accept', result=accept, ok=accept['ok'])
                if not accept['ok']:
                    raise RuntimeError('WRITE shell returned %d' % run['returncode'])
                write_accepted = True
            gate_report = load_json(self.output / 'gate_report.json') or {}
            self.receipt['writer'] = {k: gate_report.get(k) for k in ('status', 'error', 'expected', 'checker', 'provenance',
                                                                      'scene_reads_verified', 'config_diff_vs_autobot', 'h5')}
            if self.gate:
                self.receipt['h5_bytes'] = (self.output / '0.h5').stat().st_size
                self.finish(t0)
                return self.receipt
            erun = self.shell_step('EXPECT')
            if erun['returncode'] != 0:
                self.receipt['verification_status'] = 'EXPECT_INVALID'
                raise RuntimeError('EXPECT shell returned %d' % erun['returncode'])
            judgement = SD.judge_expected(self.bcfg, self.output / 'expected_set.json', erun['plan_sha256'], env.R)
            self.receipt['verification_status'] = judgement['verification_status']
            self.receipt['verification'] = judgement['report']
            self.step('expected_set_judgement', status=judgement['verification_status'], statuses=judgement['statuses'],
                      problems=judgement['report']['problems'])
            if judgement['verification_status'] != 'PASS':
                raise RuntimeError('verification %s' % judgement['verification_status'])
            vrun = self.shell_step('VERIFY')
            if vrun['returncode'] != 0:
                self.receipt['verification_status'] = 'VERIFY_FAILED'
                raise RuntimeError('VERIFY shell returned %d' % vrun['returncode'])
            checks = D.product_checks(self.output, self.res, self.bcfg)
            acceptance = SD.product_acceptance(checks, write_accepted, load_json(self.output / 'supervisor_receipt_expect.json') or {})
            self.step('product_checks', result=checks, v4_acceptance=acceptance, ok=acceptance['ok'])
            if not acceptance['ok']:
                self.receipt['verification_status'] = 'PRODUCT_CHECKS_FAILED'
                raise RuntimeError('product checks failed')
            v = load_json(self.output / 'verification.json') or {}
            self.receipt['verify'] = {'status': v.get('status'), 'census': v.get('census'),
                                      'sample_comparison': v.get('sample_comparison'),
                                      'reference_wf_shapes': v.get('reference_wf_shapes')}
            xrun = self.shell_step('XCHECK')
            x = load_json(self.bdir / 'xcheck' / 'xcheck.json') or {}
            self.receipt['xcheck'] = {k: x.get(k) for k in ('ok', 'keys', 'provenance', 'records')}
            self.step('xcheck', ok=bool(x.get('ok')) and xrun['returncode'] == 0)
            if xrun['returncode'] != 0 or not x.get('ok'):
                self.receipt['verification_status'] = 'XCHECK_FAILED'
                self.receipt['stop_class'] = 'SCIENTIFIC_STOP_AND_REPORT'
                raise RuntimeError('cross-model check failed')
            first = env.C._tree_state(self.output)
            time.sleep(2.0)
            second = env.C._tree_state(self.output)
            self.step('two_snapshots', first=first, second=second, ok=first == second)
            if first != second:
                raise RuntimeError('product tree changed between snapshots')
            self.receipt['manifest_sha256'] = D.sha256_manifest(self.output)
            self.receipt['tree_state'] = second
            if second['actual_allocated_bytes'] > self.res:
                raise RuntimeError('allocated bytes exceed reservation')
            self.receipt['file_sha256'] = {n: sha_file(self.output / n) for n in ('file_list.pkl', 'provenance.jsonl',
                                                                                    'expected_set.json', 'verification.json')}
            self.receipt['h5_bytes'] = (self.output / '0.h5').stat().st_size
            self.finish(t0)
            return self.receipt
        except BaseException as exc:
            self.receipt['status'] = 'FAILED'
            self.receipt['failure'] = '%s: %s' % (type(exc).__name__, exc)
            self.receipt.setdefault('verification_status', 'FAILED_BEFORE_JUDGEMENT')
            self.receipt['seconds'] = round(time.time() - t0, 1)
            self.receipt['runs'] = self.runs
            write_new(self.bdir / 'BATCH_RECEIPT.json', self.receipt)
            append_line(env.progress, {'t': now_iso(), 'batch': self.name, 'attempt': self.attempt, 'status': 'FAILED',
                                       'failure': self.receipt['failure']})
            return self.receipt
        finally:
            with LOCK:
                env.inflight.pop(self.name, None)

    def finish(self, t0):
        self.receipt['status'] = 'PASS'
        if not self.gate:
            self.receipt.setdefault('verification_status', 'PASS')
        self.receipt['seconds'] = round(time.time() - t0, 1)
        self.receipt['runs'] = self.runs
        if self.gate:
            self.receipt['tree_state'] = self.env.C._tree_state(self.output)
            self.receipt['manifest_sha256'] = self.env.D.sha256_manifest(self.output)
        digest = write_new(self.bdir / 'BATCH_RECEIPT.json', self.receipt)
        append_line(self.env.progress, {'t': now_iso(), 'batch': self.name, 'attempt': self.attempt, 'status': 'PASS',
                                        'seconds': self.receipt['seconds'], 'h5_bytes': self.receipt.get('h5_bytes'),
                                        'receipt_sha256': digest})


def passed(env, name):
    for rx in sorted(env.runtime.glob('%s/attempt-*/BATCH_RECEIPT.json' % name)):
        if (load_json(rx) or {}).get('status') == 'PASS':
            return True
    return False


def failed_unresolved(env, name):
    rows = [load_json(p) or {} for p in sorted(env.runtime.glob('%s/attempt-*/BATCH_RECEIPT.json' % name))]
    return bool(rows) and not any(r.get('status') == 'PASS' for r in rows)


def other_shells(env):
    """CL447 shells (systemd user scopes h5-*) currently alive under our user service."""
    uid = os.getuid()
    base = Path('/sys/fs/cgroup/user.slice/user-%d.slice/user@%d.service/app.slice' % (uid, uid))
    return sorted(p.name for p in base.glob('h5-*.scope')) if base.is_dir() else []


def kill_snapshot(env, rx):
    """Memory state right after an external kill is detected: our processes' RSS, swap, every CL447 scope's memory."""
    uid = os.getuid()
    procs = []
    for entry in Path('/proc').iterdir():
        if not entry.name.isdigit():
            continue
        try:
            status = (entry / 'status').read_text()
            if int(next(l.split()[1] for l in status.splitlines() if l.startswith('Uid:'))) != uid:
                continue
            rss = next((int(l.split()[1]) for l in status.splitlines() if l.startswith('VmRSS:')), 0)
            cmd = (entry / 'cmdline').read_bytes().replace(b'\0', b' ').decode('utf-8', 'replace')[:160]
            procs.append({'pid': int(entry.name), 'rss_kib': rss, 'cmd': cmd})
        except (OSError, StopIteration, ValueError):
            pass
    procs.sort(key=lambda p: -p['rss_kib'])
    mem = {l.split(':')[0]: int(l.split()[1]) for l in open('/proc/meminfo') if l.split(':')[0] in
           ('MemTotal', 'MemAvailable', 'SwapTotal', 'SwapFree')}
    base = Path('/sys/fs/cgroup/user.slice/user-%d.slice/user@%d.service' % (uid, uid))
    scopes = {}
    for sc in (base / 'app.slice').glob('h5-*.scope'):
        try:
            scopes[sc.name] = {'memory.current': int((sc / 'memory.current').read_text())}
        except OSError:
            pass
    try:
        pressure = (base / 'memory.pressure').read_text()
    except OSError:
        pressure = None
    snap = {'t': now_iso(), 'meminfo_kib': mem, 'our_processes_top': procs[:25],
            'our_rss_total_kib': sum(p['rss_kib'] for p in procs), 'scopes': scopes, 'user_service_memory_pressure': pressure}
    try:
        name = 'kill_snapshot_%s_attempt%s.json' % (rx.get('batch_id'), rx.get('attempt'))
        with open(env.runtime / rx.get('batch_id') / ('attempt-%s' % rx.get('attempt')) / name, 'x') as handle:
            json.dump(snap, handle, indent=1)
    except OSError:
        pass
    return {'swap_used_kib': mem.get('SwapTotal', 0) - mem.get('SwapFree', 0), 'mem_available_kib': mem.get('MemAvailable'),
            'our_rss_total_kib': snap['our_rss_total_kib'], 'scopes': len(scopes)}


def external_kill(rx):
    """True when a shell of this receipt ended by SIGKILL that our parent did not send and left no supervisor receipt."""
    for s in rx.get('steps', []):
        if s['step'].startswith('shell_') and s.get('returncode') == -9 and s.get('killed_by_parent') is None:
            proof = next((p for p in rx['steps'] if p['step'] == 'exit_proof_' + s['step'][6:]), {})
            res = proof.get('result') or {}
            return res.get('receipt_plan_sha256_matches') is False and not res.get('scope_members')
    return False


def lanes(env):
    try:
        return max(1, min(3, int((env.runtime / env.cfg.get('lanes_file', 'LANES')).read_text().strip())))
    except (OSError, ValueError):
        return 1


def mem_available():
    for line in open('/proc/meminfo'):
        if line.startswith('MemAvailable:'):
            return int(line.split()[1]) * 1024
    return 0


def run_all(env, ids):
    queue = [e for e in env.cfg['batches'] if e['batch_id'] in ids]
    queue = [e for e in queue if not passed(env, e['batch_id']) and e['batch_id'] not in env.cfg.get('exclude_batches', [])]
    blocked = [e['batch_id'] for e in queue if failed_unresolved(env, e['batch_id']) and e['batch_id'] not in env.cfg.get('retry', [])]
    if blocked:
        log(event='refuse', reason='batches with unresolved failed attempts', batches=blocked)
        return 1
    stop = {'flag': False}
    active = collections.Counter()
    retries = collections.Counter()
    solo = set()  # v3g: batches whose retry must run with no other CL447 shell

    def worker(lane):
        while True:
            with LOCK:
                if stop['flag'] or (env.runtime / env.cfg.get('stop_file', 'STOP')).exists() or not queue:
                    return
                if solo:  # v3g: only the solo retry may start, only with nothing else running; any lane may take it
                    first = next((e for e in queue if e['batch_id'] in solo), None)
                    if first is None or active['n'] >= 1 or other_shells(env):
                        entry = None
                    else:
                        queue.remove(first)
                        entry = first
                        active['n'] += 1
                elif lane >= lanes(env) or (active['n'] >= 1 and mem_available() < env.cfg['second_lane_min_mem_available']):
                    entry = None
                else:
                    entry = queue.pop(0)
                    active['n'] += 1
            if entry is None:
                time.sleep(60)
                continue
            try:
                rx = Batch(env, entry).execute()
            finally:
                with LOCK:
                    active['n'] -= 1
                    solo.discard(entry['batch_id'])
            if rx.get('status') != 'PASS':
                # v3e: a shell SIGKILLed from outside (returncode -9, not by our parent, no supervisor receipt; e.g.
                # systemd-oomd on the user service) is an engineering failure: retry the batch as a new attempt,
                # at most auto_retry_external_kill times per batch; anything else still stops the driver.
                bid = entry['batch_id']
                if external_kill(rx):
                    # v3f (supplement 09): snapshot memory at detection; 1st kill -> retry; 2nd -> one lane, wait until
                    # no other CL447 shell runs, retry; 3rd -> stop.  prior_kills counts kills recorded before this driver.
                    snap = kill_snapshot(env, rx)
                    kills = retries[bid] + 1 + env.cfg.get('prior_kills', {}).get(bid, 0)
                    log(event='external_kill', batch=bid, attempt=rx.get('attempt'), kill_number=kills, snapshot=snap)
                    if kills <= 2 and retries[bid] < env.cfg.get('auto_retry_external_kill', 0):
                        retries[bid] += 1
                        if kills == 2:
                            (env.runtime / env.cfg.get('lanes_file', 'LANES')).write_text('1\n')
                            log(event='lanes_reduced_to_1', batch=bid)
                            with LOCK:
                                solo.add(bid)
                        log(event='auto_retry', batch=bid, failed_attempt=rx.get('attempt'), retry_number=retries[bid],
                            kill_number=kills, failure=rx.get('failure'))
                        with LOCK:
                            queue.insert(0, entry)
                        continue
                stop['flag'] = True
                return
            done = sum(1 for e in env.cfg['batches'] if passed(env, e['batch_id']))
            if done % 5 == 0:
                env.space_reading('after %d batches' % done)
    threads = [threading.Thread(target=worker, args=(i,), daemon=False) for i in range(3)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    env.space_reading('driver end')
    left = [e['batch_id'] for e in env.cfg['batches'] if e['batch_id'] in ids and not passed(env, e['batch_id'])]
    log(event='driver_end', stopped=stop['flag'], remaining=left)
    return 0 if not left else 1


def main(argv):
    mode, cfg_path, cfg_sha = argv[1], argv[2], argv[3]
    if mode == 'launch':
        inner = argv[4:]
        env = Env(cfg_path, cfg_sha)
        tag = '%s-%d' % (inner[0], time.time_ns())
        out = env.runtime / ('driver-%s.stdout.log' % tag)
        err = env.runtime / ('driver-%s.stderr.log' % tag)
        cmd = ['setsid', 'nice', '-n', '19', 'ionice', '-c2', '-n7', sys.executable, '-B', '-I', str(Path(__file__).resolve()),
               inner[0], cfg_path, cfg_sha] + inner[1:]
        with open(out, 'xb') as o, open(err, 'xb') as e:
            proc = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=o, stderr=e, start_new_session=True, close_fds=True)
        print(json.dumps({'launched': cmd, 'pid': proc.pid, 'stdout': str(out), 'stderr': str(err)}), flush=True)
        return 0
    env = Env(cfg_path, cfg_sha)
    env.space_reading('driver start mode=%s' % mode)
    log(event='driver_start', mode=mode, pid=os.getpid(), config_sha256=cfg_sha)
    if mode == 'gate':
        entry = next(e for e in env.cfg['batches'] if e['batch_id'] == env.cfg['gate_batch_id'])
        if passed(env, 'gate-' + entry['batch_id']):
            log(event='skip', reason='gate already PASS')
            return 0
        rx = Batch(env, entry, gate=True).execute()
        log(event='driver_end', status=rx.get('status'))
        return 0 if rx.get('status') == 'PASS' else 1
    if not passed(env, 'gate-' + env.cfg['gate_batch_id']):
        log(event='refuse', reason='fixed sample gate has not passed')
        return 1
    if mode == 'batch':
        return run_all(env, {argv[4]})
    if mode == 'run':
        return run_all(env, {e['batch_id'] for e in env.cfg['batches']})
    raise SystemExit('unknown mode')


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
