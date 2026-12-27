"""Cause of the coordinate differences found by the slot-order check: rounding, or a real dependence on the order of the objects?
Every order of the registered list is run again in single precision (as B10 did) and in double precision (conversion of the accepted cause program).
usage: python -B b10_float64.py run    --helpers DIR --b10 B10_DIR + the arguments of gate_evidence_mtr.py b10
Label-free.  Rules D1-D4 of ACCEPTANCE_PLAN_B10_CAUSE.md."""
import argparse
import json
import subprocess
import sys
import time
import traceback
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gate_evidence_mtr as G  # noqa: E402

need = G.need


def worker(a):
    P = G.load_program(a.program)
    sys.path[:0] = [a.helpers, str(Path(a.program).parent)]
    import diag_full_s06 as D
    from diag_map_selection_r2 import Selections
    job = P.load_job(a.job, a.job_sha)
    need(job['kind'] == 'ledger' and job['packing'] == 'certificate' and job['batch'] == 1 and job['mode'] == 'real', 'not the one-action check job')
    sys.path.insert(0, job['r4_dir'])
    import entry_tp as E
    import torch
    torch.set_num_threads(1)
    rows = {r['window_id']: r for r in G.lines(job['windows_jsonl'], job['windows_jsonl_sha256'])}
    raw = Path(a.orders).read_bytes()
    need(G.sha(raw) == a.orders_sha, 'order list digest')
    spec = json.loads(raw)['production']
    chosen = sorted(spec['actions'])[:a.limit or None][a.index::a.workers]
    adapter, flags = P.build_adapter(E, job)
    sel = Selections(adapter.model.motion_decoder, torch)
    work = []
    for wid in chosen:
        _, windows = E.load_input(Path(job['inputs_root']) / wid / 'INPUT.json', rows[wid]['input_sha256'])
        (meta, arrays, _), = windows
        s0, cand = ({f: arrays[p + f] for f in G.FIELDS} for p in ('s0_', 'cand_'))
        actions = E.editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
        for q in spec['actions'][wid]:
            built = {f: v[0] for f, v in E.editor.build_actions(s0, cand, [actions[q]]).items()}
            k = int(built['obj_trajs_mask'].any(axis=1).sum()) - 1
            cases = [('base', built)]
            for n, order in enumerate(G.orders_for(k)):
                if order != list(range(1, k + 1)):
                    slots = [0, *order, *range(k + 1, G.SLOTS)]
                    cases.append((n, {f: v[slots] for f, v in built.items()}))
            if q == 0:
                cases.append(('control', dict(built, obj_trajs=built['obj_trajs'][[0, *G.orders_for(k)[0], *range(k + 1, G.SLOTS)]])))
            work.append((wid, q, cases, arrays, meta))
    got = {}
    for precision in (32, 64):
        if precision == 64:
            D.to_double(adapter, torch)
        for i, (wid, q, cases, arrays, meta) in enumerate(work):
            for tag, fields in cases:
                sel.start()
                o = adapter.forward({f: v[None] for f, v in fields.items()}, arrays, meta)
                need(o['traj'].dtype == (np.float32 if precision == 32 else np.float64), 'output precision')
                got[precision, i, tag] = o['traj'], o['probs'], int(o['top1'][0]), np.asarray(o['kept_ids']), [x[0] for x in sel.layers]
    gap = lambda x, y: G.gap(dict(traj=x[0]), dict(traj=y[0]))
    out, controls = [], []
    for i, (wid, q, cases, _, _) in enumerate(work):
        b32, b64 = got[32, i, 'base'], got[64, i, 'base']
        for tag, _ in cases[1:]:
            x32, x64 = got[32, i, tag], got[64, i, tag]
            if tag == 'control':
                controls.append([gap(x32, b32), gap(x64, b64)])
                continue
            changed = [sum(int((x != y).any(dim=-1).sum()) for x, y in zip(m[4], n[4])) for m, n in ((x32, b32), (x64, b64))]
            out.append(dict(window=wid, q=q, order=tag, gap32_m=gap(x32, b32), gap64_m=gap(x64, b64), base_32_64_m=gap(b32, b64), moved_32_64_m=gap(x32, x64), changed32=changed[0], changed64=changed[1],
                            top1_same32=x32[2] == b32[2], top1_same64=x64[2] == b64[2], kept_same64=bool(np.array_equal(x64[3], b64[3])), layers=len(b32[4])))
    G.new_json(Path(a.out) / ('part_%02d.json' % a.index), dict(rows=out, controls=controls, flags=flags, peak_reserved=int(torch.cuda.max_memory_reserved())))
    return 0


def run(a):
    t0, out = time.time(), Path(a.out)
    out.mkdir()
    cmd = [sys.executable, '-B', str(Path(__file__).resolve()), 'worker'] + sum((['--' + k.replace('_', '-'), str(getattr(a, k))] for k in
          ('program', 'job', 'job_sha', 'orders', 'orders_sha', 'helpers', 'workers', 'out', 'limit')), [])
    ps = [subprocess.Popen(cmd + ['--index', str(i)], stdin=subprocess.DEVNULL, stdout=open(out / ('worker_%02d.out' % i), 'wb'), stderr=open(out / ('worker_%02d.err' % i), 'wb')) for i in range(a.workers)]
    rc = [p.wait() for p in ps]
    parts = [json.loads(p.read_text(encoding='utf-8')) for p in sorted(out.glob('part_*.json'))]
    doc = judge([r for p in parts for r in p['rows']], [c for p in parts for c in p['controls']], json.loads((Path(a.b10) / 'DETAIL.json').read_text(encoding='utf-8')))
    doc.update(worker_rc=rc, parts=len(parts), workers=a.workers, orders_sha256=a.orders_sha, job_sha256=a.job_sha, b10_detail_sha256=G.sha((Path(a.b10) / 'DETAIL.json').read_bytes()),
               program_sha256=G.sha(Path(__file__).read_bytes()), seconds=round(time.time() - t0, 1), peak_reserved=[p['peak_reserved'] for p in parts], labels_read=False)
    doc['status'] = doc['status'] if all(c == 0 for c in rc) and len(parts) == a.workers else 'fail'
    G.new_json(out / 'ROWS.json', [r for p in parts for r in p['rows']])
    G.new_json(out / 'SUMMARY.json', doc)
    print('B10_CAUSE', json.dumps(doc, sort_keys=True), flush=True)
    return 0 if doc['status'] == 'pass' else 3


def judge(rows, controls, b10):
    """D1-D4 on plain rows, so that the rule itself can be tested with false inputs."""
    key = lambda r: (r['window'], r['q'], r['order'])
    before = {key(r): r for r in b10['rows'] if r['informative']}
    now = {key(r): r for r in rows}
    d1 = len(rows) == len(now) and set(now) == set(before) and all(now[k]['gap32_m'] == before[k]['max_xy_m'] and now[k]['top1_same32'] == before[k]['top1_same'] for k in now)
    top = lambda f: 1000 * max([r[f] for r in rows], default=float('nan'))
    med = lambda f: 1000 * float(np.median([r[f] for r in rows])) if rows else float('nan')
    d2 = top('gap64_m') <= 1e-3 and all(r['top1_same64'] and r['kept_same64'] for r in rows) and bool(controls) and max(c[1] for c in controls) > 1e-3
    d3 = all(r['changed64'] == 0 for r in rows)
    d4 = med('base_32_64_m') <= 0.1 and med('moved_32_64_m') <= 0.1
    over = [r for r in rows if r['gap32_m'] > 1e-3]
    facts = dict(orders=len(rows), over_0_1mm_32=sum(r['gap32_m'] > 1e-4 for r in rows), over_1mm_32=len(over), max_gap32_mm=top('gap32_m'), max_gap64_mm=top('gap64_m'), changed32=sum(r['changed32'] > 0 for r in rows),
                 changed32_among_over_1mm=sum(r['changed32'] > 0 for r in over), changed64=sum(r['changed64'] > 0 for r in rows), top1_changes32=sum(not r['top1_same32'] for r in rows), top1_changes64=sum(not r['top1_same64'] for r in rows),
                 kept_changes64=sum(not r['kept_same64'] for r in rows), median_base_32_64_mm=med('base_32_64_m'), median_moved_32_64_mm=med('moved_32_64_m'), controls=len(controls),
                 control_max64_mm=1000 * max([c[1] for c in controls], default=0.0), control_min64_mm=1000 * min([c[1] for c in controls], default=0.0), control_over_1mm=sum(c[1] > 1e-3 for c in controls))
    rules = dict(D1=bool(d1), D2=bool(d2), D3=bool(d3), D4=bool(d4))
    return dict(gate='B10_CAUSE', rules=rules, status='pass' if rows and all(rules.values()) else 'fail', facts=facts)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('what', choices=('run', 'worker'))
    for k in ('program', 'job', 'job-sha', 'orders', 'orders-sha', 'helpers', 'b10', 'out'):
        p.add_argument('--' + k)
    for k in ('workers', 'limit', 'index'):
        p.add_argument('--' + k, type=int, default=0)
    a = p.parse_args()
    if a.what == 'run':
        return run(a)
    try:
        return worker(a)
    except Exception:
        traceback.print_exc()
        return 3


if __name__ == '__main__':
    sys.exit(main())
