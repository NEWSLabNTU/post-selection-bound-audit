nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader
set -eu
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
date -Is
test ! -e $P/log/checks_gpu0s
test ! -e $P/jobs/checks_gpu0s
mkdir -p $P/jobs/checks_gpu0s
cd $P
test ! -e tools/ledger_4090_r4.py
cat > tools/ledger_4090_r4.py <<'EOF_0'
"""MTR nuPlan evaluation on one RTX 4090 of 118: one job = one ledger over a list of registered windows.  No labels are read.

Accepted parts used unchanged: entry_tp.run_window / load_input / readback (r4 throughput tree), editor, formal_model_118.build.
supervise --job JOB.json --job-sha256 H   starts W worker processes (own children only); windows are taken one by one from a shared list,
                                          largest first; each window becomes one shard, written by the same npz layout as entry.write_ledger,
                                          read back on the lab drive and listed with its digest.  A stopped job is continued with the same
                                          command: finished shards are kept after their digest is checked.
kinds: ledger (formal batch 128 | certificate batch 1; order natural | permuted; batch may differ for the batch-change check),
       originals (S0 alone, S0 first in its natural batch, S0 last in a batch of other actions), future (synthetic future fields).
A job with "purpose": "production" needs "release": a JSON file naming this job's content digest (job_core_sha256); checks do not.
r4: the card may be shared; it must have WORKER_MIB per worker plus MARGIN_MIB free, and the other processes are written into the result.
r3: kind noise (N1 | N1b | N2 at one registered amplitude, or zero for the registered zero-amplitude gates), rows from noise_rows.py.
r2: the per-process hash timing is taken out of the model identity before the workers are compared (it differs between processes in real mode).
Exit: 0 complete; 2 refused; 3 a worker failed or a window is missing; 4 the card has too little free memory (nothing started).
"""
import argparse
import hashlib
import importlib
import io
import json
import os
import queue
import shutil
import subprocess
import sys
import threading
import time
import traceback
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
KEYS = ('traj', 'probs', 'kept_ids', 'kept_traj', 'top1')
SIZE = {'formal': 128, 'certificate': 1}


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def jwrite(p, obj):
    tmp = '%s.part%d' % (p, os.getpid())
    with open(tmp, 'w', encoding='utf-8') as f:
        f.write(json.dumps(obj, sort_keys=True, indent=1, ensure_ascii=False) + '\n')
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, p)


def core_sha(job):
    return sha_bytes(json.dumps({k: v for k, v in job.items() if k != 'release'}, sort_keys=True, separators=(',', ':')).encode('utf-8'))


def load_job(path, want):
    data = Path(path).read_bytes()
    if sha_bytes(data) != want:
        raise SystemExit('REFUSED: job digest')
    job = json.loads(data)
    if job['schema'] != 'cl829-mtr-ledger-job-v1' or job['kind'] not in ('ledger', 'originals', 'future', 'noise') or job['purpose'] not in ('check', 'production', 'rehearsal'):
        raise SystemExit('REFUSED: job schema')
    if job['kind'] == 'ledger' and (job['order'] not in ('natural', 'permuted') or (job['purpose'] == 'production' and (job['order'] != 'natural' or job['batch'] != SIZE[job['packing']]))):
        raise SystemExit('REFUSED: a production ledger is natural order with the registered batch')
    if job['kind'] == 'noise' and (job['method'] not in ('N1', 'N1b', 'N2') or job['amplitude_index'] not in range(2 if job['method'] == 'N2' else 4) or job['batch'] != 128 or job['packing'] != 'formal'
                                   or job['order'] != 'natural' or (job['purpose'] == 'production' and (job['zero'] or job['selection'] != 'all'))):
        raise SystemExit('REFUSED: noise job differs from the registration')
    if job['purpose'] == 'production':
        rel = json.loads(Path(job['release']).read_text(encoding='utf-8')) if job.get('release') and Path(job['release']).is_file() else {}
        if rel.get('schema') != 'cl829-mtr-ledger-release-v1' or rel.get('job_core_sha256') != core_sha(job) or rel.get('seed') != job['seed'] \
                or not all(len(str(rel.get(k, ''))) == 64 for k in ('release_doc_sha256',)):
            raise SystemExit('REFUSED: no release file naming this job')
    return job


def window_list(job):
    data = Path(job['windows_jsonl']).read_bytes()
    if sha_bytes(data) != job['windows_jsonl_sha256']:
        raise SystemExit('REFUSED: window list digest')
    rows = [json.loads(x) for x in data.decode('utf-8').splitlines()]
    if [r['index'] for r in rows] != list(range(len(rows))) or len(rows) != job['windows_total'] or not all(r['all_equal'] for r in rows):
        raise SystemExit('REFUSED: window list content')
    chosen = rows if job['selection'] == 'all' else [rows[i] for i in job['selection']]
    for r in chosen:
        occ = r['n_slots'] - 1
        r['n_actions'] = 1 + occ + occ * r['n_candidates']
    if job['kind'] == 'noise':
        import noise_rows
        place = noise_rows.ordinals([r['window_id'] for r in rows])          # over all windows, whatever the selection
        for r in chosen:
            r['ordinal'] = place[r['window_id']]
            r['n_actions'] = noise_rows.n_rows(job['method'], r['n_slots'] - 1, r['n_candidates'])
        chosen = [r for r in chosen if r['n_actions']]
    return chosen


# ------------------------------------------------------------------ forward passes --------------------------------------------------------

def run_rows(E, adapter, meta, arrays, actions, idx, bs):
    """The accepted per-batch work (build, identity and tensor checks, forward) for the actions idx in that order."""
    np = E.np
    s0, cand = ({f: arrays[p + f] for f in E.AGENT_FIELDS} for p in ('s0_', 'cand_'))
    preds, post, hashes, sizes = [], [], [], []
    for start in range(0, len(idx), bs):
        chunk = [actions[k] for k in idx[start:start + bs]]
        built = E.editor.build_actions(s0, cand, chunk)
        for j, (kind, o, i) in enumerate(chunk):
            post.append(E.editor.check_identity(meta['slot_ids'], kind, o, meta['cand_ids'], i, meta['target_id']))
            if any(not E.editor.arrays_equal(built[f][j, 0], s0[f][0]) for f in E.AGENT_FIELDS):
                raise ValueError('Target row changed')
            if kind == E.A_S0 and any(not E.editor.arrays_equal(built[f][j], s0[f]) for f in E.AGENT_FIELDS):
                raise ValueError('Native changed')
            if kind == E.A_REP and any(not E.editor.arrays_equal(built[f][j, -1], cand[f][i]) for f in E.AGENT_FIELDS):
                raise ValueError('Named candidate not at tail')
            hashes.append(E.editor.tensor_digest(built, j))
        preds.append(adapter.forward(built, arrays, meta))
        sizes.append(len(chunk))
    return {k: np.concatenate([p[k] for p in preds]) for k in preds[0]}, post, hashes, sizes


def ledger_window(E, adapter, meta, arrays, job):
    if job['order'] == 'natural':
        return E.run_window(adapter, meta, arrays, job['batch'])
    np = E.np
    actions = E.editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
    seed = int(sha_bytes(('cl829-batch-position|%s' % meta['window_id']).encode())[:16], 16)
    perm = np.random.default_rng(seed).permutation(len(actions))
    out, post, hashes, sizes = run_rows(E, adapter, meta, arrays, actions, perm.tolist(), job['batch'])
    back = np.argsort(perm, kind='stable')                                     # stored in the canonical action order
    out = {k: v[back] for k, v in out.items()}
    out.update(a_type=np.asarray([a[0] for a in actions], dtype=np.int8), o_slot=np.asarray([a[1] for a in actions], dtype=np.int16),
               i_index=np.asarray([a[2] for a in actions], dtype=np.int32), run_position=back.astype(np.int32))
    side = dict(meta, n_actions=len(actions), post_ids=[post[k] for k in back], tensor_sha256=[hashes[k] for k in back], batches=sizes, order='permuted', permutation_seed=seed)
    return out, side


def originals_window(E, adapter, meta, arrays):
    """S0 in three packings: alone, first of its natural batch, last after other actions of the same window."""
    actions = E.editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
    n = min(len(actions), 128)
    rows = []
    for idx, at in (([0], 0), (list(range(n)), 0), (list(range(1, n)) + [0], n - 1)):
        out, _, hashes, _ = run_rows(E, adapter, meta, arrays, actions, idx, 128)
        rows.append(({k: v[at:at + 1] for k, v in out.items()}, hashes[at]))
    if len({h for _, h in rows}) != 1:
        raise ValueError('S0 tensors differ between packings')
    out = {k: E.np.concatenate([r[0][k] for r in rows]) for k in KEYS}
    return out, dict(meta, n_actions=3, packings=['alone', 'first of %d' % n, 'last of %d' % n], tensor_sha256=[h for _, h in rows])


def build_adapter(E, job):
    if job['mode'] == 'synthetic':
        if job['purpose'] == 'production':
            raise ValueError('synthetic production')
        adapter = E.make_adapter(E.ROOT, 'synthetic', job['seed'])
        adapter.identity['checkpoint_hash_seconds'] = time.perf_counter() + os.getpid()  # as in real mode: differs per process
        return adapter, {'mode': 'synthetic'}
    import torch
    if os.environ.get('CUDA_VISIBLE_DEVICES') != job['gpu_uuid']:
        raise RuntimeError('CUDA_VISIBLE_DEVICES is not the planned card')
    sys.path.append(job['tools_dir'])
    built = importlib.import_module(job['build_module']).build(job['entry_dir'], job['formal_config'], job['formal_config_sha256'], job['lineage'], 40, 40, check_env=False, log=lambda s: None)
    built['identity']['float32_matmul_precision'] = 'highest'
    if built['identity']['checkpoint_sha256'] != job['checkpoint_sha256']:
        raise ValueError('checkpoint')
    built['entry'].entry_determinism.apply_mode(torch, bool(job['strict']), False)
    name = torch.cuda.get_device_name(0)
    if torch.cuda.device_count() != 1 or name != job['gpu_name']:
        raise RuntimeError('device %s' % name)
    adapter = E.make_adapter_formal(E.ROOT, job['seed'], built['model'], built['mtr_module'], built['identity'], 'cuda:0', 'highest')
    flags = {'deterministic_algorithms': torch.are_deterministic_algorithms_enabled(), 'cudnn_deterministic': torch.backends.cudnn.deterministic,
             'cudnn_benchmark': torch.backends.cudnn.benchmark, 'matmul_precision': torch.get_float32_matmul_precision(), 'device_name': name, 'mode': 'real'}
    if flags['deterministic_algorithms'] != bool(job['strict']) or flags['cudnn_benchmark']:
        raise RuntimeError('determinism flags %r' % flags)
    return adapter, flags


# ------------------------------------------------------------------ worker ----------------------------------------------------------------

class Writer(threading.Thread):
    """Writes shards to the lab drive, reads them back, lists them.  If the lab drive does not take a shard, the shard waits in the local
    spool and the write is repeated; the queue holds one shard, so the forward pass waits too."""

    def __init__(self, job, out, rows_path):
        super().__init__(daemon=True)
        self.job, self.out, self.rows_path, self.q, self.error = job, Path(out), rows_path, queue.Queue(maxsize=1), None
        self.busy = 0.0

    def put_shard(self, name, data, want):
        path = self.out / name
        tmp = path.with_name('.%s.part' % path.name)
        with open(tmp, 'wb') as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
        if sha_file(path) != want:
            raise OSError('readback digest differs')

    def run(self):
        while True:
            item = self.q.get()
            if item is None:
                return
            try:
                name, data, row = item
                t, spool, begun = time.time(), None, time.time()
                while True:
                    try:
                        self.put_shard(name, data, row['sha256'])
                        break
                    except OSError as e:
                        if spool is None:
                            spool = Path(self.job['spool']) / Path(name).name
                            spool.write_bytes(data)
                        print(json.dumps({'event': 'lab_drive_wait', 'file': name, 'error': repr(e), 'unix': time.time()}), flush=True)
                        if time.time() - begun > self.job['lab_drive_wait_s']:
                            raise
                        time.sleep(self.job.get('lab_drive_retry_s', 60))
                with open(self.rows_path, 'a', encoding='utf-8') as f:
                    f.write(json.dumps(row, sort_keys=True) + '\n')
                    f.flush()
                    os.fsync(f.fileno())
                if spool is not None:
                    os.unlink(spool)
                self.busy += time.time() - t
            except Exception as e:
                self.error = repr(e)
                while self.q.get() is not None:
                    pass
                return


def worker(a):
    t0 = time.time()
    job = load_job(a.job, a.job_sha256)
    ctl = Path(job['ctl'])
    sys.path.insert(0, job['r4_dir'])
    import entry_tp as E
    import torch
    torch.set_num_threads(1)
    chosen = window_list(job)
    adapter, flags = build_adapter(E, job)
    hash_s = adapter.identity.pop('checkpoint_hash_seconds', None)
    jwrite(ctl / ('ready_%02d.json' % a.index), {'index': a.index, 'pid': os.getpid(), 'flags': flags, 'identity': adapter.identity, 'checkpoint_hash_s': hash_s, 'build_s': round(time.time() - t0, 2)})
    while not (ctl / 'GO').exists():
        if (ctl / 'STOP').exists():
            return 0
        time.sleep(0.05)
    writer = Writer(job, job['out'], ctl / ('rows_%02d.jsonl' % a.index))
    writer.start()
    done = json.loads((ctl / 'DONE_BEFORE.json').read_text(encoding='utf-8'))
    order = sorted((r for r in chosen if r['window_id'] not in done), key=lambda r: (-r['n_actions'], r['index']))
    n = rows_done = 0
    t_load = t_run = t_queue = 0.0
    for r in order:
        if (ctl / 'STOP').exists() or writer.error:
            break
        try:
            os.close(os.open(ctl / 'claims' / r['window_id'], os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        t = time.time()
        _, windows = E.load_input(Path(job['inputs_root']) / r['window_id'] / 'INPUT.json', r['input_sha256'])
        (meta, arrays, digest), = windows
        if meta['window_id'] != r['window_id'] or digest != r['history_sha256']:
            raise ValueError('input identity')
        t1 = time.time()
        if job['kind'] == 'ledger':
            out, side = ledger_window(E, adapter, meta, arrays, job)
            if len(out['a_type']) != r['n_actions']:
                raise ValueError('action count')
        elif job['kind'] == 'noise':
            import noise_rows
            out, side = noise_rows.noise_window(E, adapter, meta, arrays, job['method'], job['amplitude_index'], r['ordinal'], job['zero'], job['batch'])
            if len(out['a_type']) != r['n_actions']:
                raise ValueError('draw count')
        elif job['kind'] == 'originals':
            out, side = originals_window(E, adapter, meta, arrays)
        else:
            side = dict(meta, **E.future_independence_check(adapter, meta, arrays, job['batch']))
            out = {'pass': E.np.asarray(side['pass'])}
        side.update(input_sha256=digest, seed=job['seed'], packing=job.get('packing'), batch_size=job.get('batch'), strict=bool(job['strict']), checkpoint_sha256=adapter.identity['checkpoint_sha256'])
        t2 = time.time()
        buf = io.BytesIO()
        E.np.savez(buf, side_json=E.np.frombuffer(E.canonical_json(side).encode('utf-8'), dtype=E.np.uint8), **out)
        data = buf.getvalue()
        name = 'w/' + E.shard_key(r['window_id']) + '.npz'
        row = {'window_id': r['window_id'], 'file': name, 'sha256': sha_bytes(data), 'n_actions': int(side['n_actions']) if 'n_actions' in side else int(side['rows']),
               'bytes': len(data), 'index': r['index'], 'worker': a.index, 'run_s': round(t2 - t1, 4)}
        if job['kind'] == 'future':
            row['pass'] = bool(side['pass'])
        writer.q.put((name, data, row))
        t3 = time.time()
        t_load, t_run, t_queue = t_load + t1 - t, t_run + t2 - t1, t_queue + t3 - t2
        n, rows_done = n + 1, rows_done + row['n_actions']
    writer.q.put(None)
    writer.join()
    peak = torch.cuda.max_memory_reserved() if flags.get('mode') == 'real' else 0
    jwrite(ctl / ('end_%02d.json' % a.index), {'index': a.index, 'windows': n, 'actions': rows_done, 'load_s': t_load, 'run_s': t_run, 'queue_s': t_queue, 'write_s': writer.busy,
                                             'error': writer.error, 'peak_reserved': int(peak), 'ended': time.time()})
    return 3 if writer.error else 0


# ------------------------------------------------------------------ supervisor ------------------------------------------------------------

WORKER_MIB = ((1, 870), (64, 3600), (128, 6300))        # measured on 118: 6949/8 at batch 1, 10793/3 at batch 64, 18943/3 at batch 128
MARGIN_MIB = 2500                                       # left to the other processes on the card


def card_free(job):
    q = ['nvidia-smi', '-i', job['gpu_uuid']]
    apps = subprocess.run(q + ['--query-compute-apps=pid,used_memory', '--format=csv,noheader'], capture_output=True, text=True, timeout=30)
    mem = subprocess.run(q + ['--query-gpu=memory.free', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=30)
    if apps.returncode or mem.returncode:
        return False, 'nvidia-smi failed'
    need = job['workers'] * next(m for b, m in WORKER_MIB if job.get('batch', 128) <= b) + MARGIN_MIB
    return int(mem.stdout) >= need, 'other processes [%s] free %s MiB needed %d MiB' % (apps.stdout.strip().replace('\n', '; '), mem.stdout.strip(), need)


def finished(job, rows_dir, chosen):
    """Rows of earlier runs of this job whose shard is on the lab drive with the listed digest."""
    want = {r['window_id'] for r in chosen}
    good = {}
    for p in sorted(rows_dir.glob('rows_*.jsonl')):
        for line in p.read_text(encoding='utf-8').splitlines():
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if r['window_id'] in want and r['window_id'] not in good:
                f = Path(job['out']) / r['file']
                if f.is_file() and f.stat().st_size == r['bytes'] and sha_file(f) == r['sha256']:
                    good[r['window_id']] = r
    return good


def supervise(a):
    job = load_job(a.job, a.job_sha256)
    chosen = window_list(job)
    out, ctl, spool = Path(job['out']), Path(job['ctl']), Path(job['spool'])
    note = None
    if job['mode'] == 'real':
        free, note = card_free(job)
        print(json.dumps({'event': 'card', 'free': free, 'note': note}), flush=True)
        if not free:
            return 4
    if shutil.disk_usage(spool.parent).free < job['local_free_min'] or shutil.disk_usage(out.parent).free < job['out_free_min']:
        print('REFUSED: free space', shutil.disk_usage(spool.parent).free, shutil.disk_usage(out.parent).free)
        return 2
    if out.exists():
        if not (out / 'JOB.json').is_file() or sha_file(out / 'JOB.json') != a.job_sha256 or (out / 'LEDGER.jsonl').exists():
            print('REFUSED: output belongs to another job or is complete')
            return 2
    else:
        (out / 'w').mkdir(parents=True)
        (out / 'JOB.json').write_bytes(Path(a.job).read_bytes())
    done = {}
    if ctl.exists():                                                            # an earlier run of this job: keep its records aside
        if not (ctl / 'JOB_SHA256').is_file() or (ctl / 'JOB_SHA256').read_text() != a.job_sha256:
            print('REFUSED: control folder belongs to another job')
            return 2
        old = [p for p in ctl.parent.glob(ctl.name + '.run*')]
        ctl.rename(ctl.with_name('%s.run%02d' % (ctl.name, len(old) + 1)))
    for p in sorted(ctl.parent.glob(ctl.name + '.run*')):
        for k, v in finished(job, p, chosen).items():
            done.setdefault(k, v)
    ctl.mkdir(parents=True)
    (ctl / 'claims').mkdir()
    spool.mkdir(parents=True, exist_ok=True)
    (ctl / 'JOB_SHA256').write_text(a.job_sha256)
    jwrite(ctl / 'DONE_BEFORE.json', done)
    t0 = time.time()
    print(json.dumps({'event': 'start', 'unix': t0, 'job': job['name'], 'windows': len(chosen), 'kept': len(done), 'actions': sum(r['n_actions'] for r in chosen)}), flush=True)
    W = min(job['workers'], max(1, len(chosen) - len(done)))
    procs = [subprocess.Popen([sys.executable, '-B', '-u', str(Path(__file__).resolve()), 'worker', '--job', a.job, '--job-sha256', a.job_sha256, '--index', str(i)],
                              stdin=subprocess.DEVNULL, stdout=open(ctl / ('worker_%02d.out' % i), 'wb'), stderr=open(ctl / ('worker_%02d.err' % i), 'wb')) for i in range(W)]
    failed, gone, last = False, False, t0
    while any(p.poll() is None for p in procs):
        if not failed and any(p.poll() not in (None, 0) for p in procs):
            failed = True
            (ctl / 'STOP').write_text('a worker failed')
        if not gone and not failed and len(list(ctl.glob('ready_*.json'))) == W:
            ids = [json.loads(p.read_text(encoding='utf-8')) for p in sorted(ctl.glob('ready_*.json'))]
            if any(i['identity'] != ids[0]['identity'] or i['flags'] != ids[0]['flags'] for i in ids):
                failed = True
                (ctl / 'STOP').write_text('workers loaded different models')
            else:
                (ctl / 'GO').write_text('go')
                gone, t_go = True, time.time()
                print(json.dumps({'event': 'go', 'build_s': max(i['build_s'] for i in ids), 'flags': ids[0]['flags']}), flush=True)
        if time.time() - last >= job.get('status_s', 300):
            last = time.time()
            rows = [json.loads(x) for p in ctl.glob('rows_*.jsonl') for x in p.read_text(encoding='utf-8').splitlines()]
            print(json.dumps({'event': 'progress', 'unix': last, 'windows': len(rows) + len(done), 'of': len(chosen), 'actions': sum(r['n_actions'] for r in rows), 'since_go_s': round(last - t_go) if gone else None}), flush=True)
        time.sleep(0.2)
    rows = dict(done)
    for p in sorted(ctl.glob('rows_*.jsonl')):
        for x in p.read_text(encoding='utf-8').splitlines():
            r = json.loads(x)
            rows[r['window_id']] = r
    missing = [r['window_id'] for r in chosen if r['window_id'] not in rows]
    ends = [json.loads(p.read_text(encoding='utf-8')) for p in sorted(ctl.glob('end_*.json'))]
    ok = not failed and not missing and all(p.returncode == 0 for p in procs) and not any(e['error'] for e in ends)
    result = dict(job=job['name'], job_sha256=a.job_sha256, complete=ok, windows=len(chosen), written=len(rows), missing=len(missing), kept_from_before=len(done),
                  actions=sum(r['n_actions'] for r in rows.values()), bytes=sum(r['bytes'] for r in rows.values()), seconds=round(time.time() - t0, 1),
                  since_go_s=round(time.time() - t_go, 1) if gone else None, workers=ends, worker_rc=[p.returncode for p in procs], program_sha256=sha_file(__file__), labels_read=False, card_before=note,
                  card_after=card_free(job)[1] if job['mode'] == 'real' else None)
    if ok:
        identity = json.loads((ctl / 'ready_00.json').read_text(encoding='utf-8'))
        ordered = [rows[r['window_id']] for r in chosen]
        lines = ''.join(json.dumps({k: r[k] for k in ('window_id', 'file', 'sha256', 'n_actions')}, sort_keys=True, separators=(',', ':')) + '\n' for r in ordered).encode('utf-8')
        sys.path.insert(0, job['r4_dir'])
        import entry_tp as E
        r4 = Path(job['r4_dir'])
        header = {'version': 'mtr-query-ledger-1', 'kind': job['kind'], 'packing': job.get('packing'), 'batch_size': job.get('batch'), 'order': job.get('order'), 'strict_determinism': bool(job['strict']),
                  'cache_header_sha256': job['windows_jsonl_sha256'], 'model': identity['identity'], 'flags': identity['flags'], 'frame': E.FRAME, 'window_order': [r['window_id'] for r in chosen],
                  'code': dict({p.name: sha_file(p) for p in sorted(r4.glob('*.py'))}, **{'editor.py': sha_file(r4.parent / 'work/editor.py'), Path(__file__).name: sha_file(__file__)}),
                  'input_producer': job['input_producer'], 'job_sha256': a.job_sha256, 'ledger_jsonl_sha256': sha_bytes(lines), 'scientific_ledger': job['purpose'] == 'production'}
        if job['kind'] == 'noise':
            import noise_rows
            header['noise'] = {'method': job['method'], 'amplitude_index': job['amplitude_index'], 'zero': job['zero'], 'windows_numbered': job['windows_total'],
                               'noise_rows_sha256': sha_file(noise_rows.__file__), 'cl286_forward_sha256': noise_rows.FROZEN_SHA}
        jwrite(out / 'HEADER.json', header)
        (out / 'LEDGER.jsonl').write_bytes(lines)
        result.update(ledger_jsonl_sha256=sha_file(out / 'LEDGER.jsonl'), header_sha256=sha_file(out / 'HEADER.json'))
        if job['kind'] == 'future':
            result['future_pass'] = sum(bool(r['pass']) for r in ordered)
    jwrite(ctl / 'RESULT.json', result)
    if ok:
        jwrite(out / 'RESULT.json', result)
    print('RESULT ' + json.dumps(result, sort_keys=True), flush=True)
    return 0 if ok else 3


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('what', choices=('supervise', 'worker'))
    p.add_argument('--job', required=True)
    p.add_argument('--job-sha256', required=True)
    p.add_argument('--index', type=int, default=0)
    a = p.parse_args()
    if a.what == 'supervise':
        return supervise(a)
    try:
        return worker(a)
    except Exception:
        traceback.print_exc()
        return 3


if __name__ == '__main__':
    sys.exit(main())
EOF_0
echo '8b057cb9ddfce75e8a7fc51105dd4052fdccc26523cdc9b4900b2fa4b1be51fa  tools/ledger_4090_r4.py' | sha256sum -c
test ! -e tools/chain_checks_r2.sh
cat > tools/chain_checks_r2.sh <<'EOF_1'
# usage: bash chain_checks_r2.sh SET   (SET = checks_gpu1 | checks_gpu0s).  Runs the jobs of jobs/SET/ORDER.txt one after another on that card,
# and each comparison of PAIRS.txt as soon as both ledgers exist.  Shared card: the ledger program checks the free memory.  Supersedes chain_checks.sh.
set -u
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
E=/home/thsxw/mtr_eval_118_20261212
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
SET=$1
L=$P/log/$SET
case $SET in
 checks_gpu1) CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8;;
 checks_gpu0s) CARD=GPU-24d17003-cd42-7adc-fa80-2da689e6f151;;
 *) echo "unknown set"; exit 2;;
esac
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
cd "$P"
mkdir -p "$L/cmp" "$P/ctl" "$P/spool" "$O"
compare() {
  while read -r NAME KIND A B; do
    test -e "$L/cmp/$NAME.rc" && continue
    test -f "$O/$A/LEDGER.jsonl" || continue
    if [ "$KIND" = pair ]; then
      test -f "$O/$B/LEDGER.jsonl" || continue
      env $ENVV CUDA_VISIBLE_DEVICES= $PY -B tools/compare_ledgers.py pair "$O/$A" "$O/$B" "$L/cmp/$NAME.json" "$NAME" > "$L/cmp/$NAME.out" 2> "$L/cmp/$NAME.err"
    else
      env $ENVV CUDA_VISIBLE_DEVICES= $PY -B tools/compare_ledgers.py originals "$O/$A" "$L/cmp/$NAME.json" "$NAME" > "$L/cmp/$NAME.out" 2> "$L/cmp/$NAME.err"
    fi
    echo $? > "$L/cmp/$NAME.rc"
    echo "$(date -Is) compare $NAME rc $(cat "$L/cmp/$NAME.rc")"
  done < "$P/jobs/$SET/PAIRS.txt"
}
while read -r JOB SHA; do
  RC=4
  for TRY in 1 2 3 4 5 6; do
    echo "$(date -Is) start $JOB try $TRY"
    env $ENVV CUDA_VISIBLE_DEVICES=$CARD $PY -B -u tools/ledger_4090_r4.py supervise --job "jobs/$SET/$JOB.json" --job-sha256 "$SHA" >> "$L/$JOB.out" 2>> "$L/$JOB.err" < /dev/null
    RC=$?
    test $RC -eq 4 || break
    sleep 10
  done
  echo "$RC" > "$L/$JOB.rc"
  echo "$(date -Is) end $JOB rc $RC"
  if [ $RC -eq 4 ]; then echo "too little free memory, chain ends"; break; fi
  compare
done < "$P/jobs/$SET/ORDER.txt"
compare
nvidia-smi -i $CARD --query-gpu=memory.used --format=csv,noheader
date -Is > "$L/CHAIN_DONE"
EOF_1
echo 'e596568280b888f69255e652a0cd14724aabbf78405a07f18931196d10d6b93b  tools/chain_checks_r2.sh' | sha256sum -c
test ! -e jobs/checks_gpu0s/gpu0_cert_off_s06.json
cat > jobs/checks_gpu0s/gpu0_cert_off_s06.json <<'EOF_2'
{
 "batch": 1,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "d9e2072724b38cfa60d8e09f66b83d848a566330365f6f08d28764d5880338bb",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/gpu0_cert_off_s06",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_FORMAL_118_GPU0.json",
 "formal_config_sha256": "964a017f9737de8812fb816b3c836ef46120124d11ea55ab40c1ea4e5b84e45f",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-24d17003-cd42-7adc-fa80-2da689e6f151",
 "input_producer": "build_dev_inputs.py 5287d048, 241 all_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/windows",
 "kind": "ledger",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_06_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "gpu0_cert_off_s06",
 "order": "natural",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu0_cert_off_s06",
 "out_free_min": 500000000000,
 "packing": "certificate",
 "purpose": "check",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261006,
 "selection": [
  0,
  91,
  182,
  273,
  364,
  455,
  546,
  637,
  728,
  819,
  910,
  1002,
  1093,
  1184,
  1275,
  1366,
  1457,
  1548,
  1639,
  1730,
  1821,
  1912,
  2004,
  2095,
  2186,
  2277,
  2368,
  2459,
  2550,
  2641,
  2732,
  2823
 ],
 "spool": "/home/thsxw/mtr_eval_118_20261212/prod_r1/spool/gpu0_cert_off_s06",
 "status_s": 60,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl",
 "windows_jsonl_sha256": "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931",
 "windows_total": 2915,
 "workers": 8
}
EOF_2
echo 'd432509f9b7cff55192999a55c54b794d0c7d2e18d872c8ea91b1a8db18fbbdc  jobs/checks_gpu0s/gpu0_cert_off_s06.json' | sha256sum -c
test ! -e jobs/checks_gpu0s/gpu0_formal_off_w1_s06.json
cat > jobs/checks_gpu0s/gpu0_formal_off_w1_s06.json <<'EOF_3'
{
 "batch": 128,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "d9e2072724b38cfa60d8e09f66b83d848a566330365f6f08d28764d5880338bb",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/gpu0_formal_off_w1_s06",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_FORMAL_118_GPU0.json",
 "formal_config_sha256": "964a017f9737de8812fb816b3c836ef46120124d11ea55ab40c1ea4e5b84e45f",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-24d17003-cd42-7adc-fa80-2da689e6f151",
 "input_producer": "build_dev_inputs.py 5287d048, 241 all_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/windows",
 "kind": "ledger",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_06_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "gpu0_formal_off_w1_s06",
 "order": "natural",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu0_formal_off_w1_s06",
 "out_free_min": 500000000000,
 "packing": "formal",
 "purpose": "check",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261006,
 "selection": [
  0,
  91,
  182,
  273,
  364,
  455,
  546,
  637,
  728,
  819,
  910,
  1002,
  1093,
  1184,
  1275,
  1366,
  1457,
  1548,
  1639,
  1730,
  1821,
  1912,
  2004,
  2095,
  2186,
  2277,
  2368,
  2459,
  2550,
  2641,
  2732,
  2823
 ],
 "spool": "/home/thsxw/mtr_eval_118_20261212/prod_r1/spool/gpu0_formal_off_w1_s06",
 "status_s": 60,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl",
 "windows_jsonl_sha256": "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931",
 "windows_total": 2915,
 "workers": 1
}
EOF_3
echo '618d05c7702a198adddd8c93b290568a0bc6bbb5ba03366b369ddf8b19f5b06b  jobs/checks_gpu0s/gpu0_formal_off_w1_s06.json' | sha256sum -c
test ! -e jobs/checks_gpu0s/ORDER.txt
cat > jobs/checks_gpu0s/ORDER.txt <<'EOF_4'
gpu0_formal_off_w1_s06 618d05c7702a198adddd8c93b290568a0bc6bbb5ba03366b369ddf8b19f5b06b
gpu0_cert_off_s06 d432509f9b7cff55192999a55c54b794d0c7d2e18d872c8ea91b1a8db18fbbdc
EOF_4
echo 'ce3a9ffdc0828e428a2b43aec2ea480ab93695dc0e373e470e4d9057835eb0fa  jobs/checks_gpu0s/ORDER.txt' | sha256sum -c
test ! -e jobs/checks_gpu0s/PAIRS.txt
cat > jobs/checks_gpu0s/PAIRS.txt <<'EOF_5'
K4f pair gpu1_formal_off_s06 gpu0_formal_off_w1_s06
K4c pair gpu1_cert_off_s06 gpu0_cert_off_s06
EOF_5
echo '737a3694748d2b807a6c6729acfc50cccb6f92380c147efdd218b183796f2313  jobs/checks_gpu0s/PAIRS.txt' | sha256sum -c
sha256sum -c --quiet SUMS.sha256 && echo PACKAGE_OK
mkdir -p log/checks_gpu0s
setsid nohup bash tools/chain_checks_r2.sh checks_gpu0s > log/checks_gpu0s/chain.log 2>&1 < /dev/null &
echo "CHAIN_PID $!"
sleep 45
cat log/checks_gpu0s/chain.log
tail -n 4 log/checks_gpu0s/*.out | cut -c1-500
tail -c 600 log/checks_gpu0s/*.err
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
echo START_DONE
