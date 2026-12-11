"""CL169: read dev truth ONCE, keep the per-action metrics, and let cl155_posthoc.py / cl158_posthoc2.py use them.

Dispatch (PROMPT_CL169_seed3_posthoc_replication.md, 9fcfe0e0...), section "truth": purpose 'scoring', registration SHA
9bc95cf8..., only center_gt_trajs / center_gt_trajs_mask; the per-action metrics are stored (kept on 241), shared by the
two scripts, truth read once.

  collect  - opens cl131.scoring.H5Truth exactly as the two scripts do (check_split first, then the H5), iterates the
             ledger windows in sorted window-id order (the scripts' order), gets (gt, mask) once per window and calls the
             unchanged ego_scorer.multimodal_metrics(traj[j], probs[j], gt, mask[:30]) for every action j, i.e. the same
             call with the same arguments the two scripts make.  Stored per action: top1_mode, top1_ade, min_ade,
             per_mode_ade (6), the probability-weighted ADE (math.fsum of p_k * per_mode_ade_k, the scripts' formula)
             and a 64-bit fingerprint of the (traj, probs) arguments.  Stored per window: mask[:30].  No gt coordinate
             is stored.
  replay   - StoredTruth (stands in for H5Truth: same constructor signature, calls the real check_split, get(wid)
             returns a window token and the stored mask[:30]) and ReplayES (the real ego_scorer module, except that
             multimodal_metrics returns the stored dict for the next action of the current window after checking the
             argument fingerprint).  Every action must be consumed exactly once, in order.

The two analysis scripts are not changed; the wrappers inject these two objects into the scripts' `SC` name.
"""
import hashlib
import json
import math
import os
import sys
import time
import types

import numpy as np

SCORE_FRAMES_DEFAULT = 30
STORE_FORMAT = 'cl169_action_metrics_v1'


def fingerprint(traj, probs):
    h = hashlib.blake2b(digest_size=8)
    h.update(np.ascontiguousarray(np.asarray(traj, dtype=np.float64)).tobytes())
    h.update(np.ascontiguousarray(np.asarray(probs, dtype=np.float64)).tobytes())
    return int.from_bytes(h.digest(), 'little')


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


# ------------------------------------------------------------------------------------------------ collect (truth read)
def collect(ES, ledger_dir, truth, L, SCORE_FRAMES, log=print):
    """One pass over the ledger; `truth` is an H5Truth (or DictTruth in the synthetic tests)."""
    lrows = L._ledger_rows(ledger_dir)
    wids = sorted(lrows)
    offs, masks = [0], []
    top1, t1, mn, pm, pw, fp = [], [], [], [], [], []
    t0 = time.time()
    for k, wid in enumerate(wids):
        arrays, side = L.load_shard(ledger_dir, lrows[wid])
        if side['window_id'] != wid:
            raise RuntimeError('%s: ledger window id mismatch' % wid)
        gt, mask = truth.get(wid)
        m30 = np.asarray(mask)[:SCORE_FRAMES]
        masks.append(m30.astype(bool))
        probs = np.asarray(arrays['probs'])
        traj = np.asarray(arrays['traj'])[..., :2]
        n = len(probs)
        if int(lrows[wid]['n_actions']) != n:
            raise RuntimeError('%s: ledger index n_actions differs' % wid)
        w_top1, w_t1, w_mn = np.empty(n, dtype=np.int64), np.empty(n), np.empty(n)
        w_pm, w_pw, w_fp = np.empty((n, probs.shape[1])), np.empty(n), np.empty(n, dtype=np.uint64)
        for j in range(n):
            m = ES.multimodal_metrics(traj[j], probs[j], gt, m30)
            p = np.asarray(probs[j], dtype=np.float64)
            w_top1[j] = int(m['top1_mode'])
            w_t1[j] = float(m['top1_ade'])
            w_mn[j] = float(m['min_ade'])
            w_pm[j] = [float(x) for x in m['per_mode_ade']]
            w_pw[j] = math.fsum(float(p[q]) * float(m['per_mode_ade'][q]) for q in range(len(p)))
            w_fp[j] = fingerprint(traj[j], probs[j])
        for lst, arr in ((top1, w_top1), (t1, w_t1), (mn, w_mn), (pm, w_pm), (pw, w_pw), (fp, w_fp)):
            lst.append(arr)
        offs.append(offs[-1] + n)
        if log and (k + 1) % 250 == 0:
            log('[cl169_store] %d windows, %.0f s' % (k + 1, time.time() - t0))
    return {'window_ids': wids, 'offsets': np.array(offs, dtype=np.int64), 'mask30': np.array(masks, dtype=bool),
            'top1_mode': np.concatenate(top1), 'top1_ade': np.concatenate(t1), 'min_ade': np.concatenate(mn),
            'per_mode_ade': np.concatenate(pm), 'pw_ade': np.concatenate(pw), 'fp': np.concatenate(fp)}


def save(path, data, header):
    hdr = dict(header, format=STORE_FORMAT, n_windows=len(data['window_ids']), n_actions=int(data['offsets'][-1]))
    np.savez(path, header_json=np.frombuffer(json.dumps(hdr, sort_keys=True).encode('utf-8'), dtype=np.uint8),
             window_ids_json=np.frombuffer(json.dumps(data['window_ids']).encode('utf-8'), dtype=np.uint8),
             **{k: v for k, v in data.items() if k != 'window_ids'})
    return hdr


def load(path):
    z = np.load(path, allow_pickle=False)
    hdr = json.loads(bytes(z['header_json']).decode('utf-8'))
    if hdr.get('format') != STORE_FORMAT:
        raise RuntimeError('store format %r' % hdr.get('format'))
    data = {k: z[k] for k in z.files if k not in ('header_json', 'window_ids_json')}
    data['window_ids'] = json.loads(bytes(z['window_ids_json']).decode('utf-8'))
    if len(data['window_ids']) != hdr['n_windows'] or int(data['offsets'][-1]) != hdr['n_actions']:
        raise RuntimeError('store header and arrays disagree')
    return hdr, data


# ------------------------------------------------------------------------------------------------ replay
class _Token:
    __slots__ = ('wid',)

    def __init__(self, wid):
        self.wid = wid


class ReplayState:
    def __init__(self, data):
        self.d = data
        self.pos = {w: k for k, w in enumerate(data['window_ids'])}
        self.cur = None            # window index
        self.ptr = 0               # next action within the current window
        self.visited = set()
        self.consumed = 0
        self.problems = []

    def _close(self):
        if self.cur is not None:
            n = int(self.d['offsets'][self.cur + 1] - self.d['offsets'][self.cur])
            if self.ptr != n:
                self.problems.append('%s: %d of %d actions consumed' % (self.d['window_ids'][self.cur], self.ptr, n))

    def open(self, wid):
        self._close()
        if wid not in self.pos:
            raise RuntimeError('replay: window %s not in the store' % wid)
        k = self.pos[wid]
        if k in self.visited:
            raise RuntimeError('replay: window %s requested twice' % wid)
        self.visited.add(k)
        self.cur, self.ptr = k, 0
        return _Token(wid), self.d['mask30'][k].copy()

    def next_metrics(self, traj, probs, gt):
        if not isinstance(gt, _Token) or self.cur is None or gt.wid != self.d['window_ids'][self.cur]:
            raise RuntimeError('replay: metrics requested outside the current window')
        k = int(self.d['offsets'][self.cur]) + self.ptr
        if k >= int(self.d['offsets'][self.cur + 1]):
            raise RuntimeError('replay: %s: more actions than stored' % gt.wid)
        if fingerprint(traj, probs) != int(self.d['fp'][k]):
            raise RuntimeError('replay: %s action %d: (traj, probs) fingerprint differs from the store' % (gt.wid, self.ptr))
        self.ptr += 1
        self.consumed += 1
        return {'top1_mode': int(self.d['top1_mode'][k]), 'top1_ade': float(self.d['top1_ade'][k]),
                'min_ade': float(self.d['min_ade'][k]), 'per_mode_ade': [float(x) for x in self.d['per_mode_ade'][k]]}

    def finish(self):
        self._close()
        self.cur = None
        missing = len(self.d['window_ids']) - len(self.visited)
        if missing:
            self.problems.append('%d stored windows never requested' % missing)
        if self.consumed != int(self.d['offsets'][-1]):
            self.problems.append('%d of %d stored actions consumed' % (self.consumed, int(self.d['offsets'][-1])))
        return {'windows_requested': len(self.visited), 'actions_consumed': self.consumed,
                'actions_stored': int(self.d['offsets'][-1]), 'problems': list(self.problems)}


class ReplayES:
    """The real ego_scorer module with multimodal_metrics answered from the store."""

    def __init__(self, real, state):
        object.__setattr__(self, '_real', real)
        object.__setattr__(self, '_state', state)

    def multimodal_metrics(self, trajectories, probabilities, gt, mask, label='window'):
        return self._state.next_metrics(trajectories, probabilities, gt)

    def __getattr__(self, name):
        return getattr(self._real, name)


def proxy_scoring(real_SC, state, store_header, expect):
    """A copy of the cl131.scoring namespace whose H5Truth and load_ego_scorer use the store."""
    proxy = types.ModuleType(real_SC.__name__ + '__cl169_replay')
    proxy.__dict__.update({k: v for k, v in real_SC.__dict__.items() if not k.startswith('__')})

    class StoredTruth:
        def __init__(self, split, h5_path, cache_dir, purpose='scoring', unlock=None):
            self.gate = real_SC.check_split(split, purpose, unlock)          # same gate as H5Truth; no truth access
            for k, want in (('split', split), ('purpose', purpose), ('h5', os.path.abspath(h5_path)),
                            ('cache', os.path.abspath(cache_dir))):
                if store_header.get(k) != want:
                    raise RuntimeError('store %s %r != run %r' % (k, store_header.get(k), want))
            for k, want in expect.items():
                if store_header.get(k) != want:
                    raise RuntimeError('store %s %r != run %r' % (k, store_header.get(k), want))

        def get(self, wid):
            return state.open(wid)

    def load_ego_scorer(directory):
        return ReplayES(real_SC.load_ego_scorer(directory), state)

    proxy.H5Truth = StoredTruth
    proxy.load_ego_scorer = load_ego_scorer
    return proxy


def install(mod, store_path, ledger_dir, scorer_dir_check=None):
    """Inject the replay into an already-loaded analysis module; returns (state, store header, store sha)."""
    hdr, data = load(store_path)
    state = ReplayState(data)
    expect = {'ledger_header_sha256': sha256_file(os.path.join(ledger_dir, 'HEADER.json'))}
    mod.SC = proxy_scoring(mod.SC, state, hdr, expect)
    return state, hdr, sha256_file(store_path)


# ------------------------------------------------------------------------------------------------ CLI: collect
def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description='CL169: read dev truth once and store the per-action metrics')
    for k in ('ledger', 'cache', 'h5', 'scorer-dir', 'dev-unlock-json', 'out'):
        ap.add_argument('--' + k, required=True)
    a = ap.parse_args(argv)
    from cl131 import ledger as L
    from cl131 import scoring as SC
    from cl131.common import SCORE_FRAMES, load_json, tools_sha256
    started = time.strftime('%Y-%m-%d %H:%M:%S %z')
    if os.path.exists(a.out):
        raise SystemExit('%s exists' % a.out)
    ES = SC.load_ego_scorer(a.scorer_dir)
    header = load_json(os.path.join(a.ledger, 'HEADER.json'))
    truth = SC.H5Truth(header['split'], a.h5, a.cache, 'scoring', load_json(a.dev_unlock_json))
    data = collect(ES, a.ledger, truth, L, SCORE_FRAMES, log=lambda s: print(s, file=sys.stderr))
    hdr = save(a.out, data, {'split': header['split'], 'purpose': 'scoring', 'h5': os.path.abspath(a.h5),
                             'cache': os.path.abspath(a.cache), 'ledger': os.path.abspath(a.ledger),
                             'ledger_header_sha256': sha256_file(os.path.join(a.ledger, 'HEADER.json')),
                             'truth_gate': truth.gate, 'tools_sha256': tools_sha256(),
                             'store_script_sha256': sha256_file(os.path.abspath(__file__)),
                             'started': started, 'finished': time.strftime('%Y-%m-%d %H:%M:%S %z'),
                             'numpy_version': np.__version__})
    print(json.dumps({'header': hdr, 'all_mask30_valid': bool(data['mask30'].all())}, sort_keys=True))
    return 0


if __name__ == '__main__':
    sys.exit(main())
