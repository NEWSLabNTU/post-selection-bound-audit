"""CL137 port to Wayformer, seed 20261007: in-place replacement versus the formal ledger's compacted replacement.

New code. The cache and the seed-07 formal ledger are read and never written; wfledger is used unchanged.
In-place R(o,i): copy S0 and overwrite slot o with candidate i's rows for exactly the per-object fields the
Wayformer compaction (wfledger.history.build_action) moves, wfledger.history.AGENT_FIELDS: obj_trajs (all 39
channels), obj_trajs_mask, obj_trajs_pos, obj_trajs_last_pos. Target slot, other slots and the map stay S0's.
Every replacement action of the formal ledger on the 100 bound speed-list windows is forwarded once in the
in-place form (per window, fixed offsets of batch 128, in ledger action order) and compared action by action
with the ledger's stored output. Only model outputs are compared; no label or truth is read.

Modes: plan (CPU only: counts, identities, compacted-input binding; no model) and run (plan again, then forward).
"""
import argparse, json, sys, traceback
from datetime import datetime
from pathlib import Path
import numpy as np
from wfledger.history import AGENT_FIELDS, K, SLOTS, input_sha, load_cache_index, load_window, build_action
from wfledger.ledger import Ledger
from wfledger.storage import array_sha, file_sha, json_new, json_read, json_verified, json_rows_new, npz_new

HERE = Path(__file__).resolve().parent
FRAMES = 30


def now():
    return datetime.now().astimezone().isoformat(timespec='milliseconds')


def event(tag, value):
    print(tag, json.dumps(value, sort_keys=True, allow_nan=False), flush=True)


def write(p, v):
    json_new(p, v)
    return dict(path=str(p), sha256=file_sha(p))


def load_request(path, wanted):
    cfg = json_verified(path, wanted)
    for name, h in cfg['package_files'].items():
        if file_sha(HERE / name) != h:
            raise ValueError('package bytes differ: ' + name)
    return cfg


def build_inplace(window, action):
    """R(o,i) in place: S0 with slot o overwritten by candidate i in every AGENT_FIELDS array."""
    if (action.kind != 'R' or window.occupancy != K or not 1 <= action.slot <= K
            or not 0 <= action.candidate < len(window.candidate_ids)):
        raise ValueError('in-place construction only for R(o,i) on a full window')
    o, i = action.slot, action.candidate
    fields = {}
    for name in AGENT_FIELDS:
        a = window.s0[name].copy()
        a[o] = window.candidates[name][i]
        fields[name] = a
    ids = list(window.slot_ids)
    ids[o] = window.candidate_ids[i]
    return fields, tuple(ids)


def check_inplace(window, action, fields):
    """Every in-place input equals S0 outside slot o and candidate i at slot o, field by field."""
    o, i = action.slot, action.candidate
    keep = [k for k in range(SLOTS) if k != o]
    if set(fields) != set(AGENT_FIELDS):
        raise ValueError('in-place field set differs from the compaction field set')
    for name in AGENT_FIELDS:
        a = fields[name]
        if a.shape != window.s0[name].shape or a.dtype != window.s0[name].dtype:
            raise ValueError('in-place shape or dtype differs: ' + name)
        if a[keep].tobytes() != window.s0[name][keep].tobytes():
            raise ValueError(f'in-place input differs from S0 outside slot {o}: {name}')
        if a[o].tobytes() != window.candidates[name][i].tobytes():
            raise ValueError(f'in-place slot {o} is not candidate {i}: {name}')


def replacement_map(window, row):
    """Ledger position of every R(o,i); the replacement counts of cache and ledger must agree."""
    acts = [a for a in window.actions if a.kind == 'R']
    led = [(j, a) for j, a in enumerate(row['actions']) if a['kind'] == 'R']
    if len(acts) != len(led):
        raise ValueError('%s: %d replacements in the cache, %d in the ledger' % (window.identity, len(acts), len(led)))
    if len(acts) != K * len(window.candidate_ids):
        raise ValueError('%s: replacement count is not K * L_w' % window.identity)
    key = {}
    for j, a in led:
        k = (a['slot'], a['candidate'])
        if k in key:
            raise ValueError('%s: ledger repeats R%r' % (window.identity, k))
        if a['object_id'] != window.slot_ids[a['slot']] or a['candidate_id'] != window.candidate_ids[a['candidate']]:
            raise ValueError('%s: ledger action identity differs from the cache' % window.identity)
        key[k] = j
    for a in acts:
        if (a.slot, a.candidate) not in key:
            raise ValueError('%s: R(%d,%d) not in the ledger' % (window.identity, a.slot, a.candidate))
    return acts, key


def plan_pass(cfg, ledger):
    """CPU only. Identities, counts, and the ledger's recorded compacted-input digests against this cache."""
    pre = json_verified(cfg['preflight']['path'], cfg['preflight']['sha256'])
    speed = json_verified(cfg['speed']['path'], cfg['speed']['sha256'])
    cache = load_cache_index(cfg['cache']['path'], cfg['cache']['sha256'])
    if pre['checks'] != 'pass' or pre['speed_sha256'] != cfg['speed']['sha256'] or pre['cache_sha256'] != cfg['cache']['sha256']:
        raise ValueError('input binding differs')
    h = ledger.header
    if (h['packing'] != 'formal' or h['batch_size'] != cfg['batch_size'] or h['cache_sha256'] != cfg['cache']['sha256']
            or h['K'] != K or h['slots'] != SLOTS or h['store'] != 'full'):
        raise ValueError('ledger header packing, batch, cache or slots differ')
    byid = {f"{r['key']['recording_id']}|{r['key']['anchor_us']}|{r['key']['center_id']}": r for r in cache['windows']}
    lrows = {r['window_id']: r for r in ledger.windows}
    windows = []
    for sr in speed:
        crow = byid[sr['id']]
        w = load_window(cfg['cache']['path'], crow)
        row = lrows.get(w.identity)
        if row is None:
            raise ValueError(w.identity + ': not in the ledger')
        if (tuple(row['slot_ids']) != w.slot_ids or tuple(row['candidate_ids']) != w.candidate_ids
                or row['key'] != w.key or w.occupancy != K):
            raise ValueError(w.identity + ': ledger identities differ from the cache or the window is not full')
        acts, key = replacement_map(w, row)
        map_digest = array_sha(w.maps)
        identical_last = 0
        for a in acts:
            arrays, ids = build_action(w, a)
            if input_sha(w, arrays, ids, map_digest) != row['input_sha256'][key[(a.slot, a.candidate)]]:
                raise ValueError('%s: compacted input of R(%d,%d) differs from the ledger record' % (w.identity, a.slot, a.candidate))
            if a.slot == K:
                inplace, iids = build_inplace(w, a)
                if iids != ids or any(inplace[f].tobytes() != arrays[f].tobytes() for f in AGENT_FIELDS):
                    raise ValueError('%s: last-slot in-place input differs from its compaction' % w.identity)
                identical_last += 1
        windows.append(dict(window_id=w.identity, L_w=len(w.candidate_ids), replacements=len(acts),
                            ledger_shard_sha256=row['shard_sha256'], last_slot_identical=identical_last))
    total = sum(x['replacements'] for x in windows)
    if len(windows) != cfg['expected_windows'] or total != cfg['expected_replacements']:
        raise ValueError('replacement support differs from step 1: %d windows, %d replacements' % (len(windows), total))
    return dict(windows=windows, total_replacements=total, ledger_index_sha256=ledger.sha256,
                ledger_header_sha256=ledger.index['header_sha256'], speed_sha256=cfg['speed']['sha256'], cache_sha256=cfg['cache']['sha256'])


def compare_action(t, p, top, lt, lp, ltop):
    d = t[..., :2].astype(np.float64) - lt[..., :2].astype(np.float64)
    e = np.hypot(d[..., 0], d[..., 1])
    pd = np.abs(p.astype(np.float64) - lp.astype(np.float64))
    srt = np.sort(lp.astype(np.float64))
    margin = float(srt[-1] - srt[-2])
    flip = bool(int(top) != int(ltop))
    if flip and margin > 2 * float(pd.max()):
        raise ValueError('Top-1 change cannot be reached from the stored probabilities')
    return dict(max_euclid_30=float(e[:, :FRAMES].max()), max_abs_xy_30=float(np.abs(d[:, :FRAMES]).max()),
                max_euclid_60=float(e.max()), max_abs_xy_60=float(np.abs(d).max()),
                max_abs_all_parameters=float(np.abs(t.astype(np.float64) - lt.astype(np.float64)).max()),
                max_abs_prob=float(pd.max()), top1_compact=int(ltop), top1_inplace=int(top), top1_change=flip,
                compact_top1_margin=margin)


def summarize(rows, tol):
    def agg(sel):
        if not sel:
            return None
        return dict(actions=len(sel), max_euclid_30=max(r['max_euclid_30'] for r in sel), max_abs_xy_30=max(r['max_abs_xy_30'] for r in sel),
                    max_euclid_60=max(r['max_euclid_60'] for r in sel), max_abs_xy_60=max(r['max_abs_xy_60'] for r in sel),
                    max_abs_prob=max(r['max_abs_prob'] for r in sel), top1_changes=sum(r['top1_change'] for r in sel),
                    over_tolerance=sum(r['over_tolerance'] for r in sel))
    worst = max(rows, key=lambda r: r['max_euclid_30'])
    return dict(all=agg(rows), by_slot={str(o): agg([r for r in rows if r['o_slot'] == o]) for o in range(1, K + 1)},
                worst_action={k: worst[k] for k in ('window_id', 'o_slot', 'i_index', 'L_w', 'max_euclid_30', 'max_abs_xy_30')},
                tolerance_m=tol, frames=FRAMES)


def run(cfg, cfgsha):
    import torch
    from model import production_adapter
    from wfledger.adapter import WayformerAdapter
    out = Path(cfg['work']) / 'run'
    out.mkdir()
    try:
        ledger = Ledger(cfg['ledger']['path'], cfg['ledger']['index_sha256'])
        if ledger.index['header_sha256'] != cfg['ledger']['header_sha256']:
            raise ValueError('ledger header differs')
        plan = plan_pass(cfg, ledger)
        saved = json_verified(Path(cfg['work']) / 'plan/PLAN.json', cfg['plan_sha256'])
        if saved['config_sha256'] != cfg['plan_request_sha256']:
            raise ValueError('saved plan was made under another request')
        if {k: v for k, v in saved.items() if k not in ('at', 'config_sha256')} != plan:
            raise ValueError('plan pass differs from the saved CPU plan')
        original = json_verified(cfg['original_control']['path'], cfg['original_control']['sha256'])
        adapter, source = production_adapter(json_verified(cfg['model_bindings']['path'], cfg['model_bindings']['sha256']), 20261007, 'cuda:0')
        if adapter.identity != original['model'] or adapter.identity != ledger.header['model']:
            raise ValueError('actual model identity differs from the formal seed07 ledger or model check')
        write(out / 'LOADED.json', dict(at=now(), config_sha256=cfgsha, model=adapter.identity, source=source,
                                        adapter_sha256=file_sha(HERE / 'wfledger/adapter.py'), package_files=cfg['package_files']))
        torch.cuda.reset_peak_memory_stats()
        compare_all(cfg, cfgsha, ledger, adapter, plan, out)
    except Exception as exc:
        write(out / 'ERROR.json', dict(at=now(), error_type=type(exc).__name__, error=str(exc), traceback=traceback.format_exc()))
        raise
    finally:
        if torch.cuda.is_available():
            write(out / 'GPU_MEMORY.json', dict(at=now(), max_allocated=torch.cuda.max_memory_allocated(), max_reserved=torch.cuda.max_memory_reserved()))


def compare_all(cfg, cfgsha, ledger, adapter, plan, out):
    """Forward every in-place R(o,i) once and compare with the ledger output of the same action."""
    tol, bs = cfg['tolerance_m'], cfg['batch_size']
    speed = json_verified(cfg['speed']['path'], cfg['speed']['sha256'])
    cache = load_cache_index(cfg['cache']['path'], cfg['cache']['sha256'])
    byid = {f"{r['key']['recording_id']}|{r['key']['anchor_us']}|{r['key']['center_id']}": r for r in cache['windows']}
    lrows = {r['window_id']: r for r in ledger.windows}
    (out / 'outputs').mkdir()
    rows, per_window = [], []
    with (out / 'FORWARD_EVENTS.jsonl').open('x', encoding='utf-8') as log, json_rows_new(out / 'ACTIONS.jsonl') as emit:
        for n, sr in enumerate(speed):
            w = load_window(cfg['cache']['path'], byid[sr['id']])
            row = lrows[w.identity]
            acts, key = replacement_map(w, row)
            lt, lp, ltop = ledger.read_predictions(row)
            T = np.empty((len(acts), 6, 60, 5), np.float32)
            P = np.empty((len(acts), 6), np.float32)
            I = np.empty(len(acts), np.int16)
            for start in range(0, len(acts), bs):
                chunk = acts[start:start + bs]
                group = [build_inplace(w, a) for a in chunk]
                for a, (fields, _) in zip(chunk, group):
                    check_inplace(w, a, fields)
                batch = {k: np.stack([g[0][k] for g in group]) for k in AGENT_FIELDS}
                for k, a in w.maps.items():
                    batch[k] = np.broadcast_to(a, (len(group),) + a.shape).copy()
                log.write(json.dumps(dict(at=now(), event='before_forward', window=n, window_id=w.identity, start=start, size=len(chunk))) + '\n')
                log.flush()
                t, p, top = adapter.forward(batch)
                T[start:start + len(chunk)], P[start:start + len(chunk)], I[start:start + len(chunk)] = t, p, top
            for b, a in enumerate(acts):
                j = key[(a.slot, a.candidate)]
                r = dict(window_id=w.identity, L_w=len(w.candidate_ids), o_slot=a.slot, i_index=a.candidate, ledger_position=j,
                         **compare_action(T[b], P[b], I[b], lt[j], lp[j], ltop[j]))
                r['over_tolerance'] = bool(r['max_euclid_30'] > tol or r['top1_change'])
                emit(r)
                rows.append(r)
            path = out / 'outputs' / (w.identity + '.npz')
            npz_new(path, dict(trajectory=T, probability=P, top1=I, slot=np.array([a.slot for a in acts], np.int16),
                               candidate=np.array([a.candidate for a in acts], np.int32)))
            per_window.append(dict(window_id=w.identity, L_w=len(w.candidate_ids), replacements=len(acts), outputs_sha256=file_sha(path)))
            if (n + 1) % 10 == 0:
                event('CL137WF_PROGRESS', dict(at=now(), windows=n + 1, total=len(speed), actions=len(rows)))
    if len(rows) != plan['total_replacements']:
        raise ValueError('compared actions differ from the plan')
    write(out / 'WINDOWS.json', per_window)
    s = summarize(rows, tol)
    result = dict(at=now(), status='within_tolerance' if s['all']['over_tolerance'] == 0 else 'outside_tolerance',
                  summary=s, windows=len(per_window), actions=len(rows), model=adapter.identity, config_sha256=cfgsha,
                  ledger_index_sha256=cfg['ledger']['index_sha256'], plan_sha256=cfg['plan_sha256'],
                  actions_sha256=file_sha(out / 'ACTIONS.jsonl'), windows_sha256=file_sha(out / 'WINDOWS.json'),
                  last_slot_identical_inputs=sum(x['last_slot_identical'] for x in plan['windows']),
                  interpretation='Recorded whatever it is; the registered main line stays compaction')
    write(out / 'CL137WF_RECEIPT.json', result)
    event('CL137WF_COMPLETE', {k: v for k, v in result.items() if k != 'summary'} | dict(all=s['all'], worst=s['worst_action']))
    return result


def plan_only(cfg, cfgsha):
    out = Path(cfg['work']) / 'plan'
    out.mkdir()
    ledger = Ledger(cfg['ledger']['path'], cfg['ledger']['index_sha256'])
    if ledger.index['header_sha256'] != cfg['ledger']['header_sha256']:
        raise ValueError('ledger header differs')
    plan = plan_pass(cfg, ledger)
    ref = write(out / 'PLAN.json', dict(at=now(), config_sha256=cfgsha, **plan))
    event('CL137WF_PLANNED', dict(plan=ref, windows=len(plan['windows']), total_replacements=plan['total_replacements'],
                                  last_slot_identical=sum(x['last_slot_identical'] for x in plan['windows'])))


def main():
    p = argparse.ArgumentParser()
    p.add_argument('mode', choices=('plan', 'run'))
    p.add_argument('--config', required=True)
    p.add_argument('--config-sha', required=True)
    a = p.parse_args()
    cfg = load_request(a.config, a.config_sha)
    if a.mode == 'plan':
        plan_only(cfg, a.config_sha)
    else:
        run(cfg, a.config_sha)


if __name__ == '__main__':
    main()
