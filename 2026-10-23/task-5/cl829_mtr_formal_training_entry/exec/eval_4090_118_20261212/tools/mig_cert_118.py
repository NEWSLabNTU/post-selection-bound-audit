"""CL829 118 measurement c1 (supplement CL1017-19 section 3, 3d9dd5b7): the b1 r3 program (95ddabf5) on the 118 GPU1 RTX 4090;
only change: plan key empty_cache frees the allocator cache in each stage prep, so 17 processes fit in 24 GiB.  Stages of b1 r3
on the 142 MIG 7g.40gb, under a1's conditions (seed-06 epoch-40 weights, FP32 highest, the a1
window, no labels).  Uses the r4 throughput files unchanged (entry_tp, formal_model_tp, mtr_adapter_tp, editor).

supervise: starts W worker processes (own children only), waits until every model is built on the CPU, then starts the
GPU phase (all workers initialise CUDA together), runs the plan's stages one after another and stops the workers.
GPU time is counted from the go signal to the last worker exit; limits from the plan: no new batch after stop_new_s,
SIGTERM to own children after term_s, SIGKILL after kill_s.
worker: builds the model as a1 did (formal_model_tp.build, check_env=False because the GPU binding is the MIG here),
checks the device is the planned MIG instance, warms up, then runs the stages it is named in.
stage kinds: certificate (batch 1, actions split contiguously over the stage's workers) and formal (batch 128, one worker);
"strict": true switches strict determinism on in the stage's workers first (entry_determinism.apply_mode), else a1's defaults.
r3 (supplement CL1017-19 section 1): strict stages are planned before the 16-process stage; every stage has a prep step
(mode switch plus one warm forward) and starts together after all its workers are ready, so the switch is not timed.
r2: device check = one visible device under the planned UUID (name and total memory recorded, not required).
Every stage writes one npz shard per worker (a1 fields plus act_index) and one JSON result; no labels are read.
"""
import argparse
import importlib
import io
import json
import os
import subprocess
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
POLL = 0.02


def jread(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))


def jwrite(p, obj):
    p = Path(p)
    tmp = p.with_name(p.name + '.tmp%d' % os.getpid())
    tmp.write_text(json.dumps(obj, sort_keys=True), encoding='utf-8')
    os.replace(tmp, p)


def split(n, w):
    return [[k * n // w, (k + 1) * n // w] for k in range(w)]


# ---------------------------------------------------------------- worker ------------------------------------------

def run_actions(E, adapter, meta, arrays, actions, idx, batch_size, deadline_unix, log):
    """entry_tp.run_window's per-batch work for the actions idx (in order); returns arrays for the finished ones."""
    np = E.np
    s0, cand = ({f: arrays[p + f] for f in E.AGENT_FIELDS} for p in ('s0_', 'cand_'))
    preds, post_ids, hashes, done = [], [], [], []
    for start in range(0, len(idx), batch_size):
        if time.time() >= deadline_unix:
            break
        t0 = time.time()
        part = idx[start:start + batch_size]
        chunk = [actions[k] for k in part]
        built = E.editor.build_actions(s0, cand, chunk)
        for j, (kind, o, i) in enumerate(chunk):
            after = E.editor.check_identity(meta['slot_ids'], kind, o, meta['cand_ids'], i, meta['target_id'])
            for f in E.AGENT_FIELDS:
                if not E.editor.arrays_equal(built[f][j, 0], s0[f][0]):
                    raise ValueError('Target row changed')
                if kind == E.A_S0 and not E.editor.arrays_equal(built[f][j], s0[f]):
                    raise ValueError('Native changed')
                if kind == E.A_REP and not E.editor.arrays_equal(built[f][j, -1], cand[f][i]):
                    raise ValueError('Named candidate not at tail')
            if kind == E.A_DEL:
                back = E.editor.writeback({f: built[f][j] for f in E.AGENT_FIELDS}, o, {f: s0[f][o] for f in E.AGENT_FIELDS})
                if not all(E.editor.arrays_equal(back[f], s0[f]) for f in E.AGENT_FIELDS):
                    raise ValueError('Coupled-row writeback failed')
            post_ids.append(after)
            hashes.append(E.editor.tensor_digest(built, j))
        t1 = time.time()
        preds.append(adapter.forward(built, arrays, meta))
        t2 = time.time()
        done.extend(part)
        log.append((len(part), t1 - t0, t2 - t1, t2))
    if not done:
        return None, None
    out = {k: np.concatenate([p[k] for p in preds]) for k in preds[0]}
    sel = [actions[k] for k in done]
    out.update(a_type=np.asarray([a[0] for a in sel], dtype=np.int8), o_slot=np.asarray([a[1] for a in sel], dtype=np.int16),
               i_index=np.asarray([a[2] for a in sel], dtype=np.int32), act_index=np.asarray(done, dtype=np.int32))
    side = dict(window_id=meta['window_id'], target_id=meta['target_id'], n_actions=len(done), post_ids=post_ids,
                tensor_sha256=hashes, batches=[b[0] for b in log])
    return out, side


def write_shard(E, path, out, side):
    buf = io.BytesIO()
    E.np.savez(buf, side_json=E.np.frombuffer(E.canonical_json(side).encode('utf-8'), dtype=E.np.uint8), **out)
    return E.atomic_write_bytes(str(path), buf.getvalue())


def worker(a):
    t_proc = time.time()
    ctl, out = Path(a.ctl), Path(a.out)
    plan = jread(a.plan)
    sys.path.insert(0, a.r4_dir)  # the r4 throughput directory of tree_4, unchanged
    import entry_tp as E
    r4 = Path(a.r4_dir)
    modules = {p.name: E.sha256_file(str(p)) for p in (r4 / 'entry_tp.py', r4 / 'formal_model_tp.py', r4 / 'mtr_adapter_tp.py',
                                                       r4.parent / 'work' / 'editor.py')}
    modules['mig_cert.py'] = E.sha256_file(str(Path(__file__).resolve()))
    manifest, windows = E.load_input(a.input, a.input_sha256)
    if len(windows) != 1:
        raise ValueError('expected the one accepted window')
    meta, arrays, digest = windows[0]
    actions = E.editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
    adapter, built, info = None, None, {}
    if a.mode == 'real':
        sys.path.append(str(HERE))  # a build module other than formal_model_tp lives next to this program
        built = importlib.import_module(a.build_module).build(a.entry_dir, a.formal_config, a.formal_config_sha256, a.lineage, a.epoch,
                                      a.require_epochs, check_env=False, log=lambda s: None)
        built['identity']['float32_matmul_precision'] = 'highest'
        info = {k: built['identity'][k] for k in ('checkpoint_sha256', 'checkpoint_epoch', 'run_id', 'formal_config_sha256',
                                                  'config_sha256', 'lineage_completed_epochs')}
    jwrite(ctl / ('ready_%02d.json' % a.index), {'index': a.index, 'pid': os.getpid(), 'n_actions': len(actions), 'modules': modules,
                                                 'window_id': meta['window_id'], 'input_sha256': digest, 'info': info,
                                                 'build_s': time.time() - t_proc})
    while not (ctl / 'go_init.json').exists():
        if (ctl / 'stop').exists():
            return 0
        time.sleep(POLL)
    t0 = time.time()
    if a.mode == 'real':
        import torch
        device_uuid = plan.get('device_uuid') or plan['mig_uuid']
        if os.environ.get('CUDA_VISIBLE_DEVICES') != device_uuid:
            raise RuntimeError('CUDA_VISIBLE_DEVICES %r is not the planned device' % os.environ.get('CUDA_VISIBLE_DEVICES'))
        name = torch.cuda.get_device_name(0)
        props = torch.cuda.get_device_properties(0)
        if torch.cuda.device_count() != 1:  # CUDA_VISIBLE_DEVICES already equals the MIG UUID checked by nvidia-smi -L
            raise RuntimeError("not one visible device: %d" % torch.cuda.device_count())
        adapter = E.make_adapter_formal(E.ROOT, a.seed, built['model'], built['mtr_module'], built['identity'], 'cuda:0', 'highest')
        sync = torch.cuda.synchronize
        sync()
    else:
        name = 'synthetic CPU stand-in'
        adapter = E.make_adapter(E.ROOT, 'synthetic', a.seed)
        slow = float(plan.get('synthetic_forward_sleep_s', 0))  # rehearsal only: emulate a slow forward
        if slow:
            fwd = adapter.forward
            adapter.forward = lambda b, w, m: (time.sleep(slow), fwd(b, w, m))[1]
        torch = None
        sync = lambda: None
    t1 = time.time()
    s0, cand = ({f: arrays[p + f] for f in E.AGENT_FIELDS} for p in ('s0_', 'cand_'))
    t2 = t1
    if a.index in plan['formal_warmup_workers']:
        adapter.forward(E.editor.build_actions(s0, cand, actions[:128]), arrays, meta)
        sync()
        t2 = time.time()
    adapter.forward(E.editor.build_actions(s0, cand, actions[:1]), arrays, meta)
    sync()
    t3 = time.time()
    flags = {}
    if torch is not None:
        flags = {'deterministic_algorithms': torch.are_deterministic_algorithms_enabled(),
                 'cudnn_deterministic': torch.backends.cudnn.deterministic, 'cudnn_benchmark': torch.backends.cudnn.benchmark,
                 'matmul_precision': torch.get_float32_matmul_precision()}
    device = {'device_name': name}
    if torch is not None:
        device.update(cuda_visible_devices=os.environ.get('CUDA_VISIBLE_DEVICES'), device_count=torch.cuda.device_count(), total_memory=int(props.total_memory))
    jwrite(ctl / ('warm_%02d.json' % a.index), {'index': a.index, **device, 'init_s': t1 - t0,
                                                'formal_warm_s': t2 - t1, 'certificate_warm_s': t3 - t2, 'flags': flags})
    seen = set()
    strict_now, mode_dirty = False, False  # a1 ran with PyTorch's defaults: strict determinism off, cudnn benchmark off

    def set_strict(want):
        nonlocal strict_now, mode_dirty
        if torch is not None and (want != strict_now or mode_dirty):
            mode_dirty = True  # until apply_mode has finished
            built['entry'].entry_determinism.apply_mode(torch, want, False)
        strict_now, mode_dirty = want, False
        return {'deterministic_algorithms': torch.are_deterministic_algorithms_enabled(), 'cudnn_deterministic': torch.backends.cudnn.deterministic,
                'cudnn_benchmark': torch.backends.cudnn.benchmark} if torch is not None else {'deterministic_algorithms': want}

    while True:
        if (ctl / 'stop').exists():
            break
        pend = [p for p in sorted(ctl.glob('stage_*.json')) if p.name not in seen]
        if not pend:
            time.sleep(POLL)
            continue
        for p in pend:
            seen.add(p.name)
            st = jread(p)
            if a.index not in st['workers']:
                continue
            lo, hi = st['splits'][st['workers'].index(a.index)]
            idx = list(range(lo, hi))
            tag, bs = ('formal', 128) if st['kind'] == 'formal' else ('certificate', 1)
            prep = {'stage': st['name'], 'index': a.index, 'strict': bool(st.get('strict')), 'flags': {}, 'error': None}
            res = {'stage': st['name'], 'index': a.index, 'range': [lo, hi], 'strict': bool(st.get('strict')), 'flags': {}, 'error': None, 'parts': []}
            try:  # mode switch and one warm forward outside the timed part; an op without a deterministic kernel stops here
                if st.get('strict') and plan.get('rehearsal_fail_strict'):  # rehearsal only; no production plan has this key
                    raise RuntimeError('rehearsal: an op has no deterministic implementation')
                prep['flags'] = set_strict(bool(st.get('strict')))
                if torch is not None and plan.get('empty_cache'):
                    torch.cuda.empty_cache()
                adapter.forward(E.editor.build_actions(s0, cand, actions[:bs]), arrays, meta)
                sync()
            except Exception as exc:
                prep['error'] = repr(exc)[:400]
                mode_dirty = True
            if torch is not None:
                torch.cuda.reset_peak_memory_stats()
            jwrite(ctl / ('prep_%s_w%02d.json' % (st['name'], a.index)), prep)
            start = ctl / ('start_%s.json' % st['name'])
            while not start.exists() and not (ctl / 'stop').exists():
                time.sleep(POLL)
            if (ctl / 'stop').exists():
                break
            go = jread(start)
            res['flags'] = prep['flags']
            if go.get('skip') or prep['error']:
                res['error'] = prep['error'] or go.get('skip')
                jwrite(ctl / ('done_%s_w%02d.json' % (st['name'], a.index)), res)
                continue
            while time.time() < go['start_unix']:
                time.sleep(0.001)
            log = []
            b0 = time.time()
            dl = min(st['deadline_unix'], b0 + st['time_limit_s']) if st.get('time_limit_s') else st['deadline_unix']
            try:
                o, side = run_actions(E, adapter, meta, arrays, actions, idx, bs, dl, log)
            except Exception as exc:
                o, side, res['error'] = None, None, repr(exc)[:400]
            w0 = time.time()
            sha = None
            if o is not None:
                side.update(stage=st['name'], packing=tag, worker=a.index, batch_size=bs, input_sha256=digest,
                            checkpoint_sha256=info.get('checkpoint_sha256'), strict=bool(st.get('strict')), flags=prep['flags'])
                sha = write_shard(E, out / 'w' / ('%s_%s_w%02d.npz' % (st['name'], tag, a.index)), o, side)
            w1 = time.time()
            E.np.save(str(out / 'w' / ('%s_%s_w%02d_batches.npy' % (st['name'], tag, a.index))),
                      E.np.asarray(log, dtype=E.np.float64).reshape(-1, 4))
            res['parts'].append({'packing': tag, 'batch_size': bs, 'rows_assigned': len(idx), 'rows_done': int(sum(b[0] for b in log)),
                                 't_begin': b0, 't_last_forward': log[-1][3] if log else None, 't_write_end': w1, 'sha256': sha,
                                 'edit_s': sum(b[1] for b in log), 'forward_s': sum(b[2] for b in log), 'write_s': w1 - w0})
            if torch is not None:
                res['gpu_peak'] = {'allocated': int(torch.cuda.max_memory_allocated()), 'reserved': int(torch.cuda.max_memory_reserved())}
            jwrite(ctl / ('done_%s_w%02d.json' % (st['name'], a.index)), res)
    return 0


# ---------------------------------------------------------------- supervisor --------------------------------------

def smi(args):
    try:
        return subprocess.run(['nvidia-smi'] + args, capture_output=True, text=True, timeout=20).stdout.strip()
    except (OSError, subprocess.SubprocessError) as exc:
        return 'unavailable %r' % exc


def stage_rates(np, out, name, packing, n_total, start_unix, results):
    """End-to-end: from the common start (one worker: from its own first batch) to the last write end.
    Overlap rate: rows whose forward ended while every worker of the stage was running (CL722 phase C definition)."""
    parts = [(r, p) for r in results for p in r['parts'] if p['packing'] == packing]
    rows = sum(p['rows_done'] for _, p in parts)
    begins, ends = [p['t_begin'] for _, p in parts], [p['t_last_forward'] for _, p in parts if p['t_last_forward']]
    start = start_unix if len(parts) > 1 else begins[0]
    last_write = max(p['t_write_end'] for _, p in parts)
    res = {'packing': packing, 'rows_done': rows, 'rows_total': n_total, 'complete': rows == n_total,
           'end_to_end_s': last_write - start, 'end_to_end_rows_per_s': rows / (last_write - start) if rows else None}
    if len(ends) == len(parts):
        lo, hi = max(begins), min(ends)
        inside = 0
        for r, p in parts:
            b = np.load(out / 'w' / ('%s_%s_w%02d_batches.npy' % (name, p['packing'], r['index'])))
            inside += int(((b[:, 3] > lo) & (b[:, 3] <= hi)).sum() * p['batch_size'])
        res.update(overlap_s=hi - lo, overlap_rows_per_s=inside / (hi - lo) if hi > lo else None)
    return res


def supervise(a):
    import numpy as np
    t_start = time.time()
    plan = jread(a.plan)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=False)
    (out / 'w').mkdir()
    ctl = out / 'ctl'
    ctl.mkdir()
    events = []

    def ev(kind, **kw):
        row = dict(kind=kind, unix=round(time.time(), 3), **kw)
        events.append(row)
        with open(out / 'EVENTS.jsonl', 'a', encoding='utf-8') as f:
            f.write(json.dumps(row, sort_keys=True) + '\n')
        print(json.dumps(row, sort_keys=True), flush=True)

    n_w = max(max(s['workers']) for s in plan['stages']) + 1
    base = [sys.executable, '-B', '-u', str(Path(__file__).resolve()), 'worker', '--plan', a.plan, '--ctl', str(ctl), '--out', str(out),
            '--input', a.input, '--input-sha256', a.input_sha256, '--mode', a.mode, '--seed', str(a.seed)]
    for k in ('r4_dir', 'build_module', 'entry_dir', 'formal_config', 'formal_config_sha256', 'lineage', 'epoch', 'require_epochs'):
        v = getattr(a, k)
        if v is not None:
            base += ['--' + k.replace('_', '-'), str(v)]
    ev('supervisor_start', argv=sys.argv, workers=n_w, plan_sha=a.plan_sha256)
    procs = []
    for i in range(n_w):
        procs.append(subprocess.Popen(base + ['--index', str(i)], stdout=open(out / ('worker_%02d.out' % i), 'wb'),
                                      stderr=open(out / ('worker_%02d.err' % i), 'wb'), stdin=subprocess.DEVNULL))
    gpu0 = [None]

    def alive():
        return [i for i, p in enumerate(procs) if p.poll() is None]

    def failed():
        return [i for i, p in enumerate(procs) if p.poll() not in (None, 0)]

    def end_children(reason):
        (ctl / 'stop').write_text(reason)
        t = time.time()
        soft = (gpu0[0] + plan['term_s']) if gpu0[0] else t + 60
        hard = (gpu0[0] + plan['kill_s']) if gpu0[0] else t + 75
        sent = None
        while alive():
            now = time.time()
            if now >= hard and sent != 'KILL':
                for i in alive():
                    procs[i].kill()
                sent = 'KILL'
                ev('own_children_sigkill', workers=alive())
            elif now >= soft and sent is None:
                for i in alive():
                    procs[i].terminate()
                sent = 'TERM'
                ev('own_children_sigterm', workers=alive())
            time.sleep(0.05)
        return time.time()

    summary = {'mode': a.mode, 'plan': plan, 'plan_sha256': a.plan_sha256, 'labels_read': False, 'scientific_ledger': False,
               'stages': []}
    rc = 6
    while len(list(ctl.glob('ready_*.json'))) < n_w:
        if failed() or time.time() - t_start > plan['build_timeout_s']:
            ev('abort_before_gpu', failed=failed(), ready=len(list(ctl.glob('ready_*.json'))))
            end_children('abort_before_gpu')
            jwrite(out / 'SUMMARY_MIG.json', dict(summary, aborted='before_gpu', exit_code=5))
            return 5
        time.sleep(0.2)
    ready = [jread(p) for p in sorted(ctl.glob('ready_*.json'))]
    n = ready[0]['n_actions']
    if any(r['n_actions'] != n or r['input_sha256'] != ready[0]['input_sha256'] or r['info'] != ready[0]['info']
           or r['modules'] != ready[0]['modules'] for r in ready):
        ev('abort_before_gpu', reason='workers disagree on actions, input or model')
        end_children('abort_before_gpu')
        return 5
    ev('all_built', build_s_max=max(r['build_s'] for r in ready), n_actions=n, info=ready[0]['info'], modules=ready[0]['modules'])
    if a.build_only:
        end_children('build_only')
        jwrite(out / 'SUMMARY_MIG.json', dict(summary, build_only=True, build_s=[r['build_s'] for r in ready], info=ready[0]['info']))
        return 0
    if a.mode == 'real':
        ev('mig_before_gpu', apps=smi(['-i', plan['gpu_uuid'], '--query-compute-apps=pid,used_memory', '--format=csv,noheader']))
    gpu0[0] = time.time()
    stop_new = gpu0[0] + plan['stop_new_s']
    ev('gpu_phase_start')
    jwrite(ctl / 'go_init.json', {'unix': gpu0[0]})
    ok = True
    while len(list(ctl.glob('warm_*.json'))) < n_w:
        if failed() or time.time() - gpu0[0] > plan['warm_timeout_s']:
            ev('abort_in_warmup', failed=failed(), warm=len(list(ctl.glob('warm_*.json'))))
            ok = False
            break
        time.sleep(0.05)
    if ok:
        ev('all_warm', since_gpu_start_s=time.time() - gpu0[0], warm=[jread(p) for p in sorted(ctl.glob('warm_*.json'))])
        for st in plan['stages']:
            now = time.time()
            need = st.get('need_s')
            if need is None:  # 16 processes: at worst as slow as the first stage
                ref = next((e for e in summary['stages'] if e['name'] == plan.get('need_ref', 'cert8')), {})
                need = plan['need_factor'] * ref.get('end_to_end_s', stop_new) + 20
            if now + need > stop_new:
                ev('stage_skipped_time', stage=st['name'], need_s=need, left_s=stop_new - now)
                summary['stages'].append({'name': st['name'], 'kind': st['kind'], 'strict': bool(st.get('strict')), 'skipped': 'time',
                                          'need_s': need, 'left_s': stop_new - now})
                continue
            splits = split(n, len(st['workers']))
            jwrite(ctl / ('stage_%s.json' % st['name']), dict(st, splits=splits, deadline_unix=stop_new))
            ev('stage_prepare', stage=st['name'], workers=len(st['workers']), strict=bool(st.get('strict')))
            snap = None
            want = len(st['workers'])
            stage_ok = True
            t_prep = time.time()
            while len(list(ctl.glob('prep_%s_w*.json' % st['name']))) < want:
                if failed() or time.time() - t_prep > plan['prep_timeout_s'] or time.time() > stop_new:
                    stage_ok = False
                    break
                time.sleep(0.02)
            preps = [jread(p) for p in sorted(ctl.glob('prep_%s_w*.json' % st['name']))]
            errs = [q['error'] for q in preps if q['error']]
            begin = time.time() + 0.5
            jwrite(ctl / ('start_%s.json' % st['name']), {'start_unix': begin, 'skip': 'a worker could not run in this mode' if errs or not stage_ok else None})
            ev('stage_start', stage=st['name'], workers=want, strict=bool(st.get('strict')), prep_s=time.time() - t_prep, errors=errs)
            while stage_ok and len(list(ctl.glob('done_%s_w*.json' % st['name']))) < want:
                if failed() or time.time() > stop_new + 20:
                    stage_ok = False
                    break
                if snap is None and time.time() > begin + 15 and a.mode == 'real':
                    snap = smi(['-i', plan['gpu_uuid'], '--query-compute-apps=pid,used_memory', '--format=csv,noheader'])
                time.sleep(0.05)
            results = [jread(p) for p in sorted(ctl.glob('done_%s_w*.json' % st['name']))]
            entry = {'name': st['name'], 'kind': st['kind'], 'strict': bool(st.get('strict')), 'workers': want, 'results': results,
                     'smi_mid': snap, 'errors': errs + [r['error'] for r in results if r.get('error')]}
            if len(results) == want and all(r['parts'] for r in results) and not entry['errors']:
                entry.update(stage_rates(np, out, st['name'], 'formal' if st['kind'] == 'formal' else 'certificate', n, begin, results))
            summary['stages'].append(entry)
            ev('stage_end', stage=st['name'], ok=stage_ok, errors=entry['errors'], rows=entry.get('rows_done'),
               end_to_end_rows_per_s=entry.get('end_to_end_rows_per_s'), overlap_rows_per_s=entry.get('overlap_rows_per_s'))
            if not stage_ok:
                ok = ok and bool(st.get('optional'))
                break
    t_exit = end_children('done')
    gpu_s = t_exit - gpu0[0]
    ev('gpu_phase_end', gpu_s=gpu_s, worker_rc=[p.returncode for p in procs])
    byname = {s['name']: s for s in summary['stages']}

    def met(st):  # complete; a timed stage needs rows; a strict stage that cannot run must have recorded its error
        e = byname.get(st['name'], {})
        if st.get('strict') and e.get('errors'):
            return True
        return bool(e.get('rows_done')) if st.get('time_limit_s') else bool(e.get('complete'))
    unmet = [st['name'] for st in plan['stages'] if st.get('required') and not met(st)]
    rc = 0 if ok and not unmet and gpu_s <= plan['gpu_limit_s'] else 6
    ev('required_stages', unmet=unmet, rc=rc)
    summary.update(gpu_phase_start_unix=gpu0[0], gpu_phase_end_unix=t_exit, gpu_s=gpu_s, gpu_limit_s=plan['gpu_limit_s'],
                   build_s=[r['build_s'] for r in ready], model=ready[0]['info'], window_id=ready[0]['window_id'],
                   input_sha256=ready[0]['input_sha256'], n_actions=n, exit_code=rc)
    jwrite(out / 'SUMMARY_MIG.json', summary)
    return rc


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest='command', required=True)
    for name in ('supervise', 'worker'):
        p = sub.add_parser(name)
        for k in ('plan', 'input', 'input-sha256', 'out'):
            p.add_argument('--' + k, required=True)
        p.add_argument('--mode', choices=('real', 'synthetic'), required=True)
        p.add_argument('--seed', type=int, required=True, choices=(20261006,))
        p.add_argument('--r4-dir', required=True)
        p.add_argument('--build-module', default='formal_model_tp')
        for k in ('entry-dir', 'formal-config', 'formal-config-sha256', 'lineage'):
            p.add_argument('--' + k)
        p.add_argument('--epoch', type=int)
        p.add_argument('--require-epochs', type=int)
        if name == 'supervise':
            p.add_argument('--plan-sha256', required=True)
            p.add_argument('--build-only', action='store_true')
        else:
            p.add_argument('--ctl', required=True)
            p.add_argument('--index', type=int, required=True)
    a = ap.parse_args()
    if a.command == 'worker':
        return worker(a)
    import hashlib
    if hashlib.sha256(Path(a.plan).read_bytes()).hexdigest() != a.plan_sha256:
        sys.exit('plan SHA differs')
    return supervise(a)


if __name__ == '__main__':
    sys.exit(main())
