#!/usr/bin/env python3
"""CL107 part C: the prerun job before the formal v3 start.  Data identity of the v3 config, then workers 2 and 4 on one root.
No model, no optimizer, no GPU (CUDA_VISIBLE_DEVICES='' from the start), no ledger call, no reservation.

argv: job_prerun.py JOB_DIR            the job (parent)
      job_prerun.py JOB_DIR identity   the identity step, run by the parent as its own process so the throughput passes are
                                       measured in a process that never held the full dataset
Writes only: JOB_DIR/{rows.jsonl, terminal.json, identity.stdout, identity.stderr}, <write_domain>/prerun.lock.<lock_tag> (r7) and <write_domain>/prerun/{config_v3.json,
frozen_summary.json, identity.json, throughput_w2.json, throughput_w4.json, workers_verdict.json}, each created exclusively.
Deletes nothing, signals nothing.  Takes flock(LOCK_EX|LOCK_NB) on the repack write domain's repack.process.lock for its life.

Everything that decides is the original code, deployed byte for byte and checked by SHA:
* frozen manifest and root record: read_frozen() of remote_formal_start.py with its helpers (definitions taken by ast and run
  here, nothing else of that file runs); the config: run_config() of job_formal.py the same way, over the v3 payload;
* the data read: rev10 entry_config.resolve, train_entry.load_runtime / check_bound_sources / check_read_layout /
  resolve_model_config, entry_determinism seeding and shuffle trace, rt.build_dataset, entry_samples.build_manifest and
  manifest_bytes (the functions train_entry uses for sample_manifest.jsonl), entry_samples.check_membership;
* the identity compare: compare_manifest_identity.main() (CL104, 93cae7ff), the new manifest handed over in memory;
* the throughput pass: job_repack.Job.loader_pass / evict / manifest_keys and resident_fraction (CL106r2, 2b177d61);
* the memory reading: proc_tree / proc_kib of tpack_wk_r2/job_rb.py and meminfo() of tpack_wk_r2/job_wk.py (M rule).
Terminal states: stopped_env, stopped_files, stopped_precondition, stopped_locked, stopped_frozen, stopped_config,
identity_mismatch, loader_order_unverified, stopped_membership, workers4_confirmed, workers4_not_confirmed, inconclusive, error."""
import ast
import base64
import contextlib
import gc
import hashlib
import io
import json
import math
import os
import stat
import subprocess
import sys
import threading
import time
import uuid
from fractions import Fraction

NEW_MARK = '<new manifest in memory>'
FROZEN_SHA_FIELDS = ('frozen_h_manifest', 'frozen_root_record')
EXTRACT = {
    'remote_formal_start.py': ('KIB', 'TEXT_CAP', 'Refused', 'check_components', 'guard', 'bounded_read', 'sha', '_Anything', '_KeysOnly',
                               'file_list_rows', 'canonical_row', 'read_frozen'),
    'job_formal.py': ('run_config',),
    'job_rb.py': ('KIB', 'TEXT_CAP', 'proc_stat_ppid', 'proc_tree', 'proc_kib'),
    'job_wk.py': ('KIB', 'TEXT_CAP', 'Refused', 'check_components', 'guard', 'read_to_end', 'meminfo'),
}


class Stop(Exception):
    def __init__(self, state, **detail):
        Exception.__init__(self, state)
        self.state, self.detail = state, detail


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def json_bytes(obj):
    return (json.dumps(obj, sort_keys=True, indent=1, ensure_ascii=False, default=repr) + '\n').encode('utf-8')


def write_new(path, data):
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o444)
    try:
        done = 0
        while done < len(data):
            done += os.write(fd, data[done:])
        os.fsync(fd)
    finally:
        os.close(fd)
    return sha_bytes(data)


def read_bytes(path):
    with open(path, 'rb') as fh:
        return fh.read()


def extract(path, names, ns):
    """Only the named top-level definitions of a bound file, in file order, run in `ns`; every name must be found once."""
    tree = ast.parse(read_bytes(path).decode('utf-8'))
    nodes, found = [], []
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name in names:
            nodes.append(node)
            found.append(node.name)
        elif isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) and node.targets[0].id in names:
            nodes.append(node)
            found.append(node.targets[0].id)
    if sorted(found) != sorted(names):
        raise RuntimeError('%s: found %s, wanted %s' % (path, sorted(found), sorted(names)))
    exec(compile(ast.Module(nodes, []), path, 'exec'), ns)
    return ns


# ------------------------------------------------------------------------------------------------ pure rules (tested locally)


def identity_compare(cmi, old_path, old_sha, new_bytes):
    """compare_manifest_identity.main() on the old manifest file and the new manifest bytes.  Its load() reads a file; the new
    manifest is handed over in memory instead, under the same checks load() makes (SHA, one JSON object per line, the four keys)."""
    original = cmi.load

    def load(path, want):
        if path != NEW_MARK:
            return original(path, want)
        if sha_bytes(new_bytes) != want:
            raise SystemExit('new manifest: SHA-256 differs from %s' % want)
        rows = [json.loads(line) for line in new_bytes.decode('utf-8').splitlines()]
        for n, row in enumerate(rows, 1):
            if set(row) != set(cmi.ROW_KEYS):
                raise SystemExit('new manifest line %d: fields %s' % (n, sorted(row)))
        return rows

    out = io.StringIO()
    cmi.load = load
    try:
        with contextlib.redirect_stdout(out):
            rc = cmi.main([old_path, old_sha, NEW_MARK, sha_bytes(new_bytes)])
        error = None
    except SystemExit as exc:
        rc, error = None, str(exc)
    finally:
        cmi.load = original
    lines = out.getvalue().strip().splitlines()
    result = json.loads(lines[-1]) if lines else None
    state = 'identity_passed' if rc == 0 and result and result.get('passed') is True else 'identity_mismatch'
    return {'state': state, 'returncode': rc, 'error': error, 'result': result, 'old_sha256': old_sha, 'new_sha256': sha_bytes(new_bytes),
            'new_rows': new_bytes.count(b'\n')}


IN_ORDER_SINCE = (2, 6)  # torch.utils.data.DataLoader gained `in_order` in torch 2.6.0 (PyTorch 2.6 release; not checkable offline here).
# Local torch 2.8.0 has it (dataloader.py:261, default True).  Before it existed, DataLoader always delivered batches in sampler order.
LOADER_SAMPLER, LOADER_BATCH_SAMPLER = 'SequentialSampler', 'BatchSampler'


def torch_version_tuple(version):
    """'2.11.0+cu128' -> (2, 11); None when the major/minor numbers cannot be read."""
    parts = str(version or '').split('+')[0].split('.')
    try:
        return int(parts[0]), int(parts[1])
    except (IndexError, ValueError):
        return None


def loader_order_problems(rec):
    """r6 (review v7 R3): the read-order settings are judged, not only recorded.  Every one must hold: train_shuffle is False;
    the sampler class is SequentialSampler and the batch_sampler class BatchSampler; in_order is True, or None (no such attribute)
    on a torch older than IN_ORDER_SINCE; worker_init_fn is recorded and None.  Returns the reasons it fails, [] when it holds."""
    if not isinstance(rec, dict):
        return ['no loader record']
    problems = []
    if rec.get('train_shuffle') is not False:
        problems.append('train_shuffle %r, needed False' % (rec.get('train_shuffle'),))
    if str(rec.get('sampler', '')).rsplit('.', 1)[-1] != LOADER_SAMPLER:
        problems.append('sampler %r, needed %s' % (rec.get('sampler'), LOADER_SAMPLER))
    if str(rec.get('batch_sampler', '')).rsplit('.', 1)[-1] != LOADER_BATCH_SAMPLER:
        problems.append('batch_sampler %r, needed %s' % (rec.get('batch_sampler'), LOADER_BATCH_SAMPLER))
    in_order, version = rec.get('in_order'), torch_version_tuple(rec.get('torch_version'))
    if in_order is not True and not (in_order is None and version is not None and version < IN_ORDER_SINCE):
        problems.append('in_order %r with torch %r: FIFO delivery not established' % (in_order, rec.get('torch_version')))
    if 'worker_init_fn' not in rec or rec.get('worker_init_fn') is not None:
        problems.append('worker_init_fn %r, needed recorded and None' % (rec.get('worker_init_fn', '<not recorded>'),))
    return problems


def final_identity_state(compare_state, loader_record):
    """identity_passed only when the sequence compare passed and the loader order settings hold; otherwise
    loader_order_unverified (a failed compare keeps its own state)."""
    if compare_state != 'identity_passed':
        return compare_state, []
    problems = loader_order_problems(loader_record)
    return ('loader_order_unverified', problems) if problems else ('identity_passed', [])


def workers_verdict(p2, p4, resident_limit):
    """The CL107 C.3 rule, with the PSS validity gate (r5 review P3, r6 review v7 R2).  Either pass not valid (resident at the
    timing start >= the limit, or not the exact count in request order) -> inconclusive.  Either pass's PSS record not valid
    (pss['valid'] is not True; the conditions are in _PssSampler.record: no exception, alive at stop, incomplete == 0, at least
    MIN_SAMPLES = 3 complete samples ending inside the timed interval [t0, t1] (r7), first within t0 + 2 x interval, last after t1 - 2 x interval,
    no gap over 3 x interval, sampler started by t0) -> inconclusive, with the reason.  Only with both passes and both PSS records valid:
    samples/s(4) >= samples/s(2) and the workers-4 peak tree PSS <= M -> workers4_confirmed;
    otherwise workers4_not_confirmed (no fall back to 2: the user rules).  M = min(MemTotal, MemAvailable before the pass) / 2,
    compared as WK r2 does: over M is 2 x peak > min(...), in whole KiB.  A peak not read whole is not <= M."""
    reasons = []
    for label, p in (('2', p2), ('4', p4)):
        frac = (p.get('resident_at_start') or {}).get('fraction')
        if frac is None or frac >= resident_limit:
            reasons.append('workers %s: %r of the file resident when the timing started (limit %s)' % (label, frac, resident_limit))
        if p.get('samples') != p.get('requested') or p.get('in_request_order') is not True:
            reasons.append('workers %s: %r of %r samples, in request order %r' % (label, p.get('samples'), p.get('requested'), p.get('in_request_order')))
        pss = p.get('pss') or {}
        if pss.get('valid') is not True:
            reasons.append('workers %s: PSS sampling not valid (%s)' % (label, '; '.join(pss.get('invalid_reasons') or ['no valid PSS record'])))
    base = {'resident_limit': resident_limit, 'order': 'workers 2 first, then 4: cache and order effects are not separated (WK r2 saw them strong)',
            'samples_per_s': {'2': p2.get('samples_per_s'), '4': p4.get('samples_per_s')},
            'peak_pss_kib': {'2': (p2.get('pss') or {}).get('peak_pss_kib'), '4': (p4.get('pss') or {}).get('peak_pss_kib')},
            'm_twice_kib': {'2': (p2.get('meminfo') or {}).get('m_twice_kib'), '4': (p4.get('meminfo') or {}).get('m_twice_kib')}}
    if reasons:
        return dict(base, state='inconclusive', reasons=reasons)
    s2, s4 = p2.get('samples_per_s'), p4.get('samples_per_s')
    peak, m_twice = base['peak_pss_kib']['4'], base['m_twice_kib']['4']
    faster = s2 is not None and s4 is not None and s4 >= s2
    fits = peak is not None and m_twice is not None and 2 * peak <= m_twice
    why = [] if faster else ['samples/s with 4 workers %r is below 2 workers %r' % (s4, s2)]
    why += [] if fits else ['workers 4 peak PSS %r KiB is over M (or not read whole); min(MemTotal, MemAvailable) %r KiB' % (peak, m_twice)]
    return dict(base, state='workers4_confirmed' if faster and fits else 'workers4_not_confirmed', faster=faster, peak_within_m=fits, reasons=why,
                m_kib={'4': None if m_twice is None else str(Fraction(m_twice, 2))})


# ------------------------------------------------------------------------------------------------ the job


class Job:
    def __init__(self, cfg, run_id=None):
        self.cfg, self.jd, self.t0 = cfg, cfg['job_dir'], time.monotonic()
        self.run_id = run_id
        self.out = os.path.join(cfg['write_domain'], 'prerun')
        self.lock_fd = None

    def log(self, kind, **row):
        row = dict(row, kind=kind, t_unix=time.time(), elapsed_s=round(time.monotonic() - self.t0, 3), pid=os.getpid())
        with open(os.path.join(self.jd, 'rows.jsonl'), 'ab') as fh:
            fh.write((json.dumps(row, sort_keys=True, default=repr) + '\n').encode('utf-8'))
            fh.flush()
            os.fsync(fh.fileno())
        return row

    def path(self, name):
        return os.path.join(self.cfg['deploy_dir'], name)

    def end(self, state, **detail):
        record = {'state': state, 'detail': detail, 't_unix': time.time(), 'elapsed_s': round(time.monotonic() - self.t0, 3),
                  'note': 'a prerun result; it starts nothing, reserves nothing and accepts no data'}
        write_new(os.path.join(self.jd, 'terminal.json'), json_bytes(record))
        try:
            self.log('terminal', state=state)
        except Exception:
            pass

    # --- checks before anything is read ----------------------------------------------------------------------
    def check_env(self):
        want = self.cfg['env']
        got = {k: os.environ.get(k) for k in want}
        if got != want:
            raise Stop('stopped_env', want=want, got=got)
        return got

    def check_files(self):
        bad = {}
        for name, want in sorted(self.cfg['files'].items()):
            got = sha_bytes(read_bytes(self.path(name)))
            if got != want:
                bad[name] = got
        if bad:
            raise Stop('stopped_files', differ=bad)
        return dict(self.cfg['files'])

    def precondition(self):
        c = self.cfg['precondition']
        try:
            data = read_bytes(c['rest_terminal'])
            state = json.loads(data.decode('utf-8')).get('state')
        except (OSError, ValueError) as exc:
            raise Stop('stopped_precondition', reason='rest terminal unreadable: %r' % exc, path=c['rest_terminal'])
        if state != c['rest_state']:
            raise Stop('stopped_precondition', reason='rest terminal state %r, needed %r' % (state, c['rest_state']), path=c['rest_terminal'])
        return {'rest_terminal': c['rest_terminal'], 'sha256': sha_bytes(data), 'state': state}

    def take_lock(self):
        import fcntl
        path = self.cfg['precondition']['process_lock']
        try:
            fd = os.open(path, os.O_RDWR)  # never created here: the repack job made it
        except OSError as exc:
            raise Stop('stopped_locked', reason='cannot open %s: %r' % (path, exc))
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            os.close(fd)
            raise Stop('stopped_locked', reason='held by another process: %r' % exc, lock=path)
        self.lock_fd = fd
        return {'lock': path, 'pid': os.getpid()}

    def provenance(self):
        """r6 (review v7 R4): what ties every result file to this one prerun: job.json, this code file, this run."""
        return {'job_sha256': sha_bytes(read_bytes(os.path.join(self.jd, 'job.json'))),
                'prerun_code_sha256': sha_bytes(read_bytes(self.path('job_prerun.py'))), 'run_id': self.run_id}

    def take_start_lock(self):
        """r7: one exclusive lock file per prerun start, <write_domain>/prerun.lock.<lock_tag>, created with O_EXCL and never removed;
        it already existing stops the job (stopped_locked).  The shared flock on the repack process lock is taken as well."""
        name = 'prerun.lock.' + self.cfg['lock_tag']
        path = os.path.join(self.cfg['write_domain'], name)
        record = {'lock': name, 'job_dir': self.jd, 'deploy_dir': self.cfg['deploy_dir'], 'pid': os.getpid(), 'run_id': self.run_id, 't_unix': time.time()}
        try:
            write_new(path, json_bytes(record))
        except FileExistsError:
            raise Stop('stopped_locked', lock=path, reason='this start lock already exists')
        return record

    # --- parent ----------------------------------------------------------------------------------------------
    def run(self):
        self.run_id = self.run_id or uuid.uuid4().hex
        try:
            self.log('run_id', **self.provenance())
            self.log('env', **self.check_env())
            self.log('files', files=self.check_files())
            self.log('precondition', **self.precondition())
            self.log('process_lock', **self.take_lock())
            self.log('start_lock', **self.take_start_lock())
            os.mkdir(self.out, 0o755)
            identity = self.identity_child()
            if identity.get('state') != 'identity_passed':
                raise Stop(identity.get('state') or 'error', identity=identity)
            verdict = self.throughput(identity)
            self.end(verdict['state'], verdict=verdict)
            return 0
        except Stop as stop:
            self.end(stop.state, **stop.detail)
            return 0
        except Exception as exc:
            self.end('error', error='%s: %s' % (type(exc).__name__, exc))
            raise
        finally:
            if self.lock_fd is not None:
                os.close(self.lock_fd)

    def identity_child(self):
        argv = [sys.executable, '-B', '-I', self.path('job_prerun.py'), self.jd, 'identity', self.run_id]
        out_fd = os.open(os.path.join(self.jd, 'identity.stdout'), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
        err_fd = os.open(os.path.join(self.jd, 'identity.stderr'), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
        try:
            rc = subprocess.run(argv, stdin=subprocess.DEVNULL, stdout=out_fd, stderr=err_fd, close_fds=True).returncode
        finally:
            os.close(out_fd)
            os.close(err_fd)
        path = os.path.join(self.out, 'identity.json')
        if not os.path.isfile(path):
            raise Stop('error', reason='the identity step ended with %r and wrote no identity.json' % rc)
        doc = json.loads(read_bytes(path).decode('utf-8'))
        self.log('identity_child', returncode=rc, state=doc.get('state'), identity_sha256=sha_bytes(read_bytes(path)))
        mine = self.provenance()
        if {k: doc.get(k) for k in mine} != mine:
            raise Stop('error', reason='identity.json carries %r, this prerun is %r' % ({k: doc.get(k) for k in mine}, mine))
        return doc

    # --- child: frozen files, config, identity ---------------------------------------------------------------------
    def identity_step(self):
        c = self.cfg
        rows_emitted = []
        frozen_ns = {'os': os, 'stat': stat, 're': __import__('re'), 'io': io, 'pickle': __import__('pickle'), 'json': json, 'hashlib': hashlib,
                     'PAYLOAD': {'samples': c['samples']}, 'ROOTS': c['roots'], 'CAPS': c['caps'], 'EXTRA_READ': set(),
                     'emit': lambda section, row=None, **kw: rows_emitted.append(dict(kw, section=section))}
        extract(self.path('remote_formal_start.py'), EXTRACT['remote_formal_start.py'], frozen_ns)
        problems, manifest, record = frozen_ns['read_frozen']()
        summary = {'problems': problems, 'frozen_h_manifest_sha256': sha_bytes(manifest), 'frozen_h_manifest_bytes': len(manifest),
                   'frozen_roots_sha256': sha_bytes(record), 'frozen_roots': json.loads(record.decode('utf-8')), 'rows': rows_emitted,
                   'note': 'made by read_frozen of the formal start over the v3 roots; kept in memory; the formal start makes its own'}
        write_new(os.path.join(self.out, 'frozen_summary.json'), json_bytes(summary))
        self.log('frozen', problems=problems, manifest_sha256=summary['frozen_h_manifest_sha256'], record_sha256=summary['frozen_roots_sha256'])
        if problems:
            return self.identity_out({'state': 'stopped_frozen', 'problems': problems})
        app = base64.b64decode(c['application']['b64'])
        if sha_bytes(app) != c['application']['sha256']:
            return self.identity_out({'state': 'stopped_config', 'reason': 'formal_application.json bytes differ from their SHA'})
        rule_ns = {'PAYLOAD': c['rule_payload'], 'DDIR': c['formal_ddir'], 'WD': c['formal_wd'], 'ROOTS': c['roots'], 'json': json}
        extract(self.path('job_formal.py'), EXTRACT['job_formal.py'], rule_ns)
        frozen_sha = {'formal_application.json': sha_bytes(app), 'frozen_h_manifest.jsonl': summary['frozen_h_manifest_sha256'],
                      'frozen_roots.json': summary['frozen_roots_sha256']}
        doc = rule_ns['run_config'](dict(c['run']), {'frozen_sha': frozen_sha})
        compare = json.loads(json.dumps(doc))
        for name in FROZEN_SHA_FIELDS:
            compare['fields'][name]['value']['sha256'] = c['frozen_mark']
        if compare != c['expected_doc']:
            differ = sorted(k for k in set(compare['fields']) | set(c['expected_doc']['fields']) if compare['fields'].get(k) != c['expected_doc']['fields'].get(k))
            return self.identity_out({'state': 'stopped_config', 'reason': 'the config made here differs from the local v3 draft', 'fields': differ})
        doc_bytes = json_bytes(doc)
        config_path = os.path.join(self.out, 'config_v3.json')
        config_sha = write_new(config_path, doc_bytes)
        self.log('config', path=config_path, sha256=config_sha, frozen_sha=frozen_sha)
        new_manifest, build = self.build_manifest(config_path, config_sha, manifest)
        self.log('dataset_built', **{k: v for k, v in build.items() if k != 'membership_problems'})
        if build['membership_problems']:
            return self.identity_out(dict(build, state='stopped_membership', config_path=config_path, config_sha256=config_sha))
        sys.path.insert(0, c['deploy_dir'])
        import compare_manifest_identity as cmi
        result = identity_compare(cmi, c['manifest'], c['manifest_sha256'], new_manifest)
        state, order_problems = final_identity_state(result['state'], build.get('loader_record'))  # r6 (review v7 R3)
        return self.identity_out(dict(result, state=state, compare_state=result['state'], loader_order_problems=order_problems, build=build,
                                      config_path=config_path, config_sha256=config_sha, frozen_sha=frozen_sha))

    def identity_out(self, doc):
        doc = dict(doc, **self.provenance())  # r6 (review v7 R4): job, code and run this result belongs to
        doc.setdefault('config_sha256', None)
        write_new(os.path.join(self.out, 'identity.json'), json_bytes(doc))
        return 0

    def build_manifest(self, config_path, config_sha, frozen_manifest):
        """As train_entry.py:663-677 and build_data (530-541), without the model: resolve, code check, runtime, bound sources,
        layout, strict determinism, seed, model config, shuffle trace around build_dataset, build_manifest, manifest_bytes,
        then check_membership against the frozen manifest read_frozen made."""
        src = self.cfg['entry_src']
        if src not in sys.path:
            sys.path.insert(0, src)
        import entry_config
        import entry_determinism
        import entry_launcher
        import entry_samples
        import train_entry
        if train_entry.sha256_file(config_path) != config_sha:
            raise RuntimeError('config changed after it was written')
        values = entry_config.resolve(json.loads(read_bytes(config_path).decode('utf-8')), 'train')
        entry_launcher.check_code(src, values['entry_code_sha256'])
        os.environ.update(values['required_process_env'])
        os.environ.update({'CUDA_VISIBLE_DEVICES': ''})  # no GPU is read
        rt = train_entry.load_runtime(values)
        train_entry.check_bound_sources(values)
        train_entry.check_read_layout(values)
        entry_determinism.enable_strict_determinism(rt.torch)
        rt.torch.set_float32_matmul_precision(values['float32_matmul_precision'])
        seeded = entry_determinism.seed_all(values['seed'], rt.torch, rt.np, rt.pl)
        cfg = train_entry.resolve_model_config(rt, values)
        numpy_before = entry_determinism.numpy_state_sha(rt.np)
        t0 = time.perf_counter()
        with entry_determinism.ShuffleTrace(rt.np) as trace:
            dataset = rt.build_dataset(cfg, val=False)
        build_s = time.perf_counter() - t0
        shuffle_problems = entry_determinism.verify_shuffle_trace(trace.calls, [r['h_count'] for r in values['train_roots']])
        rows = entry_samples.build_manifest(dataset, values['train_roots'])
        manifest = entry_samples.manifest_bytes(rows)
        membership = entry_samples.check_membership(rows, entry_samples.parse_manifest(frozen_manifest), values['train_roots'])
        loader_record = self.loader_record(rt, values, dataset, entry_samples, train_entry)
        getattr(dataset, 'close_files', lambda: None)()
        build = {'samples': len(rows), 'manifest_sha256': sha_bytes(manifest), 'build_dataset_s': build_s, 'seeded': seeded,
                 'numpy_state_before_build': numpy_before, 'shuffle_calls': len(trace.calls), 'shuffle_problems': shuffle_problems,
                 'membership_problems': (list(membership) + list(shuffle_problems))[:50], 'load_num_workers_in_config': values['load_num_workers'],
                 'loader_record': loader_record,
                 'note': ('no model was built; train_entry builds one before build_data (train_entry.py:673-674). No NumPy-random call was found '
                          'in the reviewed application constructors (AutoBotEgo, BaseModel); third-party constructor internals (Lightning, '
                          'torch.nn) were not fully audited; this prerun omits model construction (SOURCE_AUDIT_C1_P1.md (i))')}
        return manifest, build

    @staticmethod
    def loader_record(rt, values, dataset, entry_samples, train_entry):
        """r5 (review C1, P1(1)): what the formal loader would be; r6: judged by loader_order_problems.  Built as train_entry.py:687-693
        builds it for a train run (seeded generator, IdentityTrackingDataset, build_loader with sample_indices None); never iterated,
        so no worker starts and no record is read."""
        def qual(cls):
            return '%s.%s' % (cls.__module__, cls.__qualname__)
        generator = rt.torch.Generator()
        generator.manual_seed(values['seed'])
        tracking = entry_samples.IdentityTrackingDataset(dataset)
        loader = train_entry.build_loader(rt, values, tracking, None, generator)
        cf = loader.collate_fn
        collate = (qual(type(cf.__self__)) + '.' + cf.__name__) if hasattr(cf, '__self__') else getattr(cf, '__qualname__', repr(cf))
        wif = getattr(loader, 'worker_init_fn', None)
        record = {'train_shuffle': values['train_shuffle'], 'sampler': qual(type(loader.sampler)), 'batch_sampler': qual(type(loader.batch_sampler)),
                  'worker_init_fn': None if wif is None else getattr(wif, '__qualname__', repr(wif)),
                  'in_order': getattr(loader, 'in_order', None), 'torch_version': rt.torch.__version__, 'num_workers': loader.num_workers,
                  'batch_size': loader.batch_size, 'dataset_mro': [qual(c) for c in type(dataset).__mro__],
                  'tracking_mro': [qual(c) for c in type(tracking).__mro__], 'collate_fn': collate,
                  'note': 'judged by loader_order_problems before identity_passed is written (r6, review v7 R3)'}
        del loader
        return record

    # --- parent: the two passes ------------------------------------------------------------------------------------
    def throughput(self, identity):
        c, p = self.cfg, self.cfg['pilot']
        sys.path.insert(0, c['deploy_dir'])
        import job_repack
        rb_ns = extract(self.path('job_rb.py'), EXTRACT['job_rb.py'], {'os': os, 'PAYLOAD': {'host_proc': '/proc'}})
        wk_ns = extract(self.path('job_wk.py'), EXTRACT['job_wk.py'], {'os': os, 'stat': stat, 'Fraction': Fraction, 'EXTRA_READ': set(),
                                                                      'PAYLOAD': {'meminfo_path': '/proc/meminfo'}})
        rid = p['root']
        root = next(r for r in c['roots'] if r['root_id'] == rid)
        h5 = os.path.join(root['h5_dir'], '0.h5')
        others = [r for r in c['roots'] if r['root_id'] != rid]
        passes = {}
        for workers in p['workers_order']:
            stub = _Stub({'manifest': c['manifest'], 'pilot': dict(p, workers=workers, config=identity['config_path'], config_sha256=identity['config_sha256'])})
            keys = job_repack.Job.manifest_keys(stub, rid, p['samples'])
            evicted = self.log('evict', workers=workers, **job_repack.Job.evict(stub, others))
            after = self.log('resident', workers=workers, **job_repack.resident_fraction(h5))
            sampler = _PssSampler(rb_ns['proc_tree'], rb_ns['proc_kib'], p['pss_interval_s'])
            got = {}

            def just_before(path=h5, sampler=sampler, got=got):
                got['meminfo'] = wk_ns['meminfo']()
                resident = job_repack.resident_fraction(path)
                sampler.start()
                got['t0'] = time.monotonic()  # loader_pass starts its own timer on the next statement (job_repack.py: start = perf_counter())
                return resident

            try:
                run = job_repack.Job.loader_pass(stub, rid, {}, h5, keys, just_before)
            finally:
                sampler.stop()
            t0 = got.get('t0')
            t1 = None if t0 is None or run.get('wall_s') is None else t0 + run['wall_s']  # the timed interval in time.monotonic()
            result = dict(run, workers=workers, pss=sampler.record(t0, t1), meminfo=got.get('meminfo'), evict=evicted, resident_after_evict=after,
                          requested=len(keys))
            write_new(os.path.join(self.out, 'throughput_w%d.json' % workers), json_bytes(result))
            self.log('loader_pass', **{k: result[k] for k in ('workers', 'samples', 'samples_per_s', 'wall_s', 'getitem_p50_s', 'getitem_p90_s', 'pss', 'meminfo')})
            passes[workers] = result
            gc.collect()
        verdict = workers_verdict(passes[2], passes[4], p['resident_limit'])
        verdict['mapping'] = (identity.get('result') or {}).get('mapping')
        verdict.update(self.provenance(), config_sha256=identity.get('config_sha256'),
                       identity_sha256=sha_bytes(read_bytes(os.path.join(self.out, 'identity.json'))))  # r6 (review v7 R4)
        write_new(os.path.join(self.out, 'workers_verdict.json'), json_bytes(verdict))
        return verdict


class _Stub:
    """What job_repack.Job.loader_pass / evict / manifest_keys read: self.cfg only."""

    def __init__(self, cfg):
        self.cfg = cfg


MIN_SAMPLES = 3  # r7: fixed floor on complete samples inside the timed interval


class _PssSampler:
    """Peak PSS of this process tree (the job and its loader workers) every interval during the timed loop, by WK r2's
    proc_tree / proc_kib; a sample with any member unreadable is counted as incomplete and not used for the peak.
    r5 (review P3): any exception in the loop is recorded and ends the sampling (the thread never dies silently).
    r6 (review v7 R2): every sample keeps its time.monotonic() begin and end; record(t0, t1) takes the timed interval of
    loader_pass in the same clock and states validity.  valid needs all of:
      no exception; the thread alive when stop() is called; incomplete == 0;
      in_interval >= min_samples = 3, counting only complete samples that end at or before t1 (a sample that completes during
        join() is not counted; samples ending after t1 are counted as late);
      r7 (after prerun s01): the length-derived count floor max(3, floor((t1 - t0) / interval) - 1) is removed; the loop period is
        interval + sample time, so that floor rejected long intervals systematically.  Coverage rests on the conditions below;
      the first counted sample begins by t0 + 2 x interval; the last counted sample ends after t1 - 2 x interval;
      the largest begin-to-begin gap between consecutive counted samples is at most 3 x interval;
      the sampler was started at or before t0 (t_start_sampler is recorded).
    The peak is taken over every complete sample (the higher value is the safe side for the memory rule)."""

    def __init__(self, proc_tree, proc_kib, interval, clock=time.monotonic):
        self.proc_tree, self.proc_kib, self.interval, self.clock = proc_tree, proc_kib, interval, clock
        self.samples, self.incomplete, self.peak, self.peak_tree = 0, 0, None, None
        self.halt, self.thread = threading.Event(), None
        self.error, self.alive_at_stop, self.t_start_sampler = None, None, None
        self.times = []  # (begin, end, whole) of every finished sample

    def sample(self):
        begin = self.clock()
        tree = self.proc_tree(os.getpid())
        total, whole = 0, True
        for pid in tree:
            try:
                got = self.proc_kib(pid, 'smaps_rollup', 'Pss')
            except (OSError, ValueError):
                got = None
            if got is None:
                whole = False
            else:
                total += got
        self.samples += 1
        if whole:
            if self.peak is None or total > self.peak:
                self.peak, self.peak_tree = total, len(tree)
        else:
            self.incomplete += 1
        self.times.append((begin, self.clock(), whole))

    def loop(self):
        try:
            while not self.halt.is_set():
                self.sample()
                self.halt.wait(self.interval)
        except BaseException as exc:  # recorded and the sampling ends; never a silent death
            self.error = '%s: %s' % (type(exc).__name__, exc)

    def start(self):
        self.t_start_sampler = self.clock()
        self.thread = threading.Thread(target=self.loop, daemon=True)
        self.thread.start()

    def stop(self):
        self.alive_at_stop = self.thread is not None and self.thread.is_alive()
        self.halt.set()
        if self.thread is not None:
            self.thread.join()

    def record(self, t0=None, t1=None):
        i = self.interval
        counted = [(b, e) for b, e, whole in self.times if whole and t1 is not None and e <= t1]
        late = sum(1 for _b, e, _w in self.times if t1 is None or e > t1)
        timed = None not in (t0, t1)
        gaps = [counted[k + 1][0] - counted[k][0] for k in range(len(counted) - 1)]
        why = []
        if self.error is not None:
            why.append('sampler exception %s' % self.error)
        if self.alive_at_stop is not True:
            why.append('sampler not alive at stop (%r)' % (self.alive_at_stop,))
        if self.incomplete != 0:
            why.append('%d incomplete samples' % self.incomplete)
        if not timed:
            why.append('no timed interval given')
        else:
            if len(counted) < MIN_SAMPLES:
                why.append('%d complete samples inside the timed interval, at least %d needed (%d late)' % (len(counted), MIN_SAMPLES, late))
            if not counted or counted[0][0] > t0 + 2 * i:
                why.append('first counted sample begins %s after t0 (limit %s)' % (None if not counted else round(counted[0][0] - t0, 3), 2 * i))
            if not counted or counted[-1][1] <= t1 - 2 * i:
                why.append('last counted sample ends %s before t1 (limit %s)' % (None if not counted else round(t1 - counted[-1][1], 3), 2 * i))
            if gaps and max(gaps) > 3 * i:
                why.append('largest gap between counted samples %s s (limit %s)' % (round(max(gaps), 3), 3 * i))
            if self.t_start_sampler is None or self.t_start_sampler > t0:
                why.append('sampler started at %r, after t0 %r' % (self.t_start_sampler, t0))
        return {'peak_pss_kib': self.peak, 'peak_tree_size': self.peak_tree, 'samples': self.samples, 'incomplete': self.incomplete,
                'interval_s': i, 'error': self.error, 'alive_at_stop': self.alive_at_stop, 't0': t0, 't1': t1,
                'interval_s_timed': None if None in (t0, t1) else t1 - t0, 't_start_sampler': self.t_start_sampler,
                'in_interval': len(counted), 'late': late, 'min_samples': MIN_SAMPLES, 'max_gap_s': max(gaps) if gaps else None,
                'first_begin_after_t0_s': None if not counted or t0 is None else counted[0][0] - t0,
                'last_end_before_t1_s': None if not counted or t1 is None else t1 - counted[-1][1],
                'valid': not why, 'invalid_reasons': why, 'clock': 'time.monotonic',
                'scope': 'process tree of the job during the timed loop, at the samples only; not a continuous peak'}


def main(argv=None):
    argv = sys.argv if argv is None else argv
    job_dir = argv[1]
    cfg = json.loads(read_bytes(os.path.join(job_dir, 'job.json')).decode('utf-8'))
    if os.path.realpath(cfg['job_dir']) != os.path.realpath(job_dir):
        raise SystemExit('job.json names job_dir %s, argv %s' % (cfg['job_dir'], job_dir))
    job = Job(cfg, argv[3] if len(argv) > 3 else None)
    if argv[2:3] == ['identity']:
        return job.identity_step()
    return job.run()


if __name__ == '__main__':
    sys.exit(main())
