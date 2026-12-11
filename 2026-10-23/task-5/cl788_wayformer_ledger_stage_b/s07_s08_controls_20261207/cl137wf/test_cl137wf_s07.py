"""CPU-only fixtures for cl137wf_s07.py on a synthetic cache and a real wfledger formal ledger; no model, no 142 data.

Usage: test_cl137wf_s07.py <package_dir>   (package_dir holds cl137wf_s07.py and wfledger/)
"""
import copy, hashlib, io, json, sys, tempfile, types
from pathlib import Path
sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
import numpy as np
import cl137wf_s07 as c
from wfledger.history import Action, AGENT_FIELDS, MAP_FIELDS, K, SLOTS, Window, save_cache, build_action
from wfledger.ledger import write_ledger, Ledger
from wfledger.storage import file_sha, canonical, digest

HEX = lambda s: hashlib.sha256(s.encode()).hexdigest()
IDENTITY = dict(model='Wayformer', epoch=150, precision='float32/highest', deterministic=True,
                checkpoint_sha256=HEX('ck'), config_sha256=HEX('cfg'), source_sha256=HEX('src'), device='cpu', torch='fake')


class Fake:
    """Deterministic stand-in for adapter.forward; positional=False is invariant to slot order."""
    def __init__(self, positional=False):
        self.positional, self.identity, self.calls = positional, dict(IDENTITY), 0

    def forward(self, f):
        self.calls += 1
        o = f['obj_trajs'].astype(np.float64) * f['obj_trajs_mask'][..., None]
        n = len(o)
        if self.positional:
            o = o * np.arange(1, SLOTS + 1, dtype=np.float64)[None, :, None, None]
        s = o.sum(axis=(1, 2, 3))
        t = (s[:, None, None, None] * 1e-6 + np.arange(6)[None, :, None, None] + np.zeros((n, 6, 60, 5))).astype(np.float32)
        z = np.stack([np.sin(s * (k + 1) * 1e-3) for k in range(6)], 1)
        p = np.exp(z - z.max(axis=1, keepdims=True)); p = (p / p.sum(axis=1, keepdims=True)).astype(np.float32)
        return t, p, np.argmax(p, axis=1).astype(np.int16)


def window(seed, occupied, L):
    rng = np.random.default_rng(seed)
    ids = ['tgt%d' % seed] + ['o%d_%02d' % (seed, k) for k in range(1, occupied + 1)] + [None] * (SLOTS - 1 - occupied)
    cand = tuple(sorted(('c%d_%02d' % (seed, k) for k in range(L)), key=lambda x: x.encode()))
    def rows(n):
        return dict(obj_trajs=rng.normal(size=(n, 21, 39)).astype(np.float32), obj_trajs_mask=np.ones((n, 21), bool),
                    obj_trajs_pos=rng.normal(size=(n, 21, 3)).astype(np.float32), obj_trajs_last_pos=rng.normal(size=(n, 3)).astype(np.float32))
    s0 = rows(SLOTS)
    for k in range(occupied + 1, SLOTS):
        for name in AGENT_FIELDS:
            s0[name][k] = 0
    maps = dict(map_polylines=rng.normal(size=(384, 30, 29)).astype(np.float32), map_polylines_mask=np.ones((384, 30), bool),
                track_index_to_predict=np.asarray(0, np.int64))
    key = dict(recording_id='rec%d' % seed, anchor_us=1000 + seed, center_id=ids[0])
    return Window(key, 'day', 'original', tuple(ids), cand, s0, rows(L) if L else {k: v[:0].copy() for k, v in s0.items()}, maps)


def fixture(d):
    ws = [window(1, K, 2), window(2, K, 3), window(3, 10, 0), window(4, K, 5)]
    cache_sha = save_cache(d / 'cache', ws, {k: HEX(k) for k in ('h5_sha256', 'window_manifest_sha256', 'projection_sha256', 'source_sha256')})
    speed = [dict(id='%s|%d|%s' % (w.key['recording_id'], w.key['anchor_us'], w.key['center_id'])) for w in (ws[1], ws[0], ws[3])]
    (d / 'speed.json').write_bytes(canonical(speed))
    pre = dict(checks='pass', speed_sha256=file_sha(d / 'speed.json'), cache_sha256=cache_sha)
    (d / 'pre.json').write_bytes(canonical(pre))
    index_sha = write_ledger(d / 'cache', d / 'formal', Fake(), 'formal', expected_cache_sha256=cache_sha)
    ledger = Ledger(d / 'formal', index_sha)
    cfg = dict(cache=dict(path=str(d / 'cache'), sha256=cache_sha), speed=dict(path=str(d / 'speed.json'), sha256=file_sha(d / 'speed.json')),
               preflight=dict(path=str(d / 'pre.json'), sha256=file_sha(d / 'pre.json')), batch_size=128, expected_windows=3,
               expected_replacements=31 * (3 + 2 + 5), tolerance_m=1e-3, plan_sha256=HEX('plan'),
               ledger=dict(path=str(d / 'formal'), index_sha256=index_sha, header_sha256=ledger.index['header_sha256']))
    return ws, cfg, ledger


def expect_fail(label, f, text):
    try:
        f()
    except ValueError as e:
        if text not in str(e):
            raise AssertionError((label, 'failed for another reason', str(e)))
        print('PASS must-fail', label, '->', str(e)[:110])
    else:
        raise AssertionError(label + ': did not fail')


with tempfile.TemporaryDirectory() as td:
    d = Path(td)
    ws, cfg, ledger = fixture(d)
    plan = c.plan_pass(cfg, ledger)
    assert plan['total_replacements'] == 310 and [x['L_w'] for x in plan['windows']] == [3, 2, 5]
    assert sum(x['last_slot_identical'] for x in plan['windows']) == 10
    print('PASS plan_pass support 3 windows, 310 replacements, 10 last-slot inputs identical to compaction')
    # in-place construction
    w = ws[3]
    for a in [x for x in w.actions if x.kind == 'R']:
        f, ids = c.build_inplace(w, a)
        c.check_inplace(w, a, f)
        comp, cids = build_action(w, a)
        assert sorted(x for x in ids if x) == sorted(x for x in cids if x)
        assert all(f[n][a.slot].tobytes() == comp[n][K].tobytes() for n in AGENT_FIELDS)
    print('PASS in-place equals S0 outside o, candidate at o, same identity set and candidate rows as the compaction')
    a = Action('R', 5, 1)
    f, _ = c.build_inplace(w, a)
    bad = copy.deepcopy(f); bad['obj_trajs'][6, 3, 0] += 1
    expect_fail('in-place differs from S0 outside the replaced slot (obj_trajs slot 6)', lambda: c.check_inplace(w, a, bad), 'outside slot 5')
    bad = copy.deepcopy(f); bad['obj_trajs_last_pos'][0, 1] += 1
    expect_fail('in-place differs from S0 at the target slot (obj_trajs_last_pos slot 0)', lambda: c.check_inplace(w, a, bad), 'outside slot 5')
    bad = copy.deepcopy(f); bad['obj_trajs_mask'][5, 0] = False
    expect_fail('in-place slot o is not candidate i (mask)', lambda: c.check_inplace(w, a, bad), 'is not candidate')
    expect_fail('in-place for a deletion action', lambda: c.build_inplace(w, Action('D', 3)), 'only for R(o,i)')
    # replacement count versus the ledger
    row = next(r for r in ledger.windows if r['window_id'] == w.identity)
    short = dict(row, actions=[x for k, x in enumerate(row['actions']) if not (x['kind'] == 'R' and x['slot'] == 7 and x['candidate'] == 2)])
    expect_fail('window whose replacement count differs from the ledger', lambda: c.replacement_map(w, short), 'replacements in the cache')
    swapped = copy.deepcopy(row); r = [x for x in swapped['actions'] if x['kind'] == 'R']; r[0]['candidate_id'] = 'other'
    expect_fail('ledger action identity differs from the cache', lambda: c.replacement_map(w, swapped), 'identity differs')
    expect_fail('step-1 replacement total differs', lambda: c.plan_pass(dict(cfg, expected_replacements=309), ledger), 'differs from step 1')
    fake_ledger = types.SimpleNamespace(header=ledger.header, sha256=ledger.sha256, index=ledger.index,
                                        windows=[dict(r, input_sha256=[HEX('x')] * len(r['input_sha256'])) if r['window_id'] == w.identity else r for r in ledger.windows])
    expect_fail('ledger compacted-input record differs from this cache', lambda: c.plan_pass(cfg, fake_ledger), 'compacted input')
    expect_fail('ledger made with another batch size', lambda: c.plan_pass(dict(cfg, batch_size=1), ledger), 'ledger header')
    # comparison: order-invariant stand-in -> within tolerance; positional stand-in -> recorded outside tolerance
    for name, adapter, status in [('invariant', Fake(False), 'within_tolerance'), ('positional', Fake(True), 'outside_tolerance')]:
        out = d / ('run_' + name); out.mkdir()
        sys.stdout, saved = io.StringIO(), sys.stdout
        try:
            result = c.compare_all(cfg, 'cfgsha', ledger, adapter, plan, out)
        finally:
            sys.stdout = saved
        assert result['status'] == status and result['actions'] == 310, (name, result['status'])
        rows = [json.loads(x) for x in (out / 'ACTIONS.jsonl').read_text().splitlines()]
        assert len(rows) == 310 and len({(r['window_id'], r['o_slot'], r['i_index']) for r in rows}) == 310
        assert adapter.calls == 4  # 93, 62 and 155 replacements at fixed offsets of 128 -> 1 + 1 + 2 forwards
    print('PASS compare_all invariant stand-in within tolerance; positional stand-in recorded outside tolerance, not raised')
print('RESULT: PASS')
