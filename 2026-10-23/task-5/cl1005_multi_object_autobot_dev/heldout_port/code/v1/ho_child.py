"""Forward child of the held-out multi-object analysis (dispatch CL1183; from wmo_child.py of the WOMD v4 package): combinations in, predictions out.

Runs inside ho_sandbox.sh (bubblewrap): the label H5, the stand-in labels, the ledgers, the sealed packages and every
run root are not mounted, so this process has no way to read a label.  A Python audit hook refuses the same locations
once more.  It knows only: the decision-time cache, the three checkpoints and their bound sources, the tools package.

Protocol (stdin / stdout, binary): each frame = 8-byte little-endian JSON length, JSON, then `nbytes` raw bytes.
  <- ready   {'ready': true, 'identities': {...}}
  -> request {'id', 'pos': window number in UTF-8 key order, 'seeds': {seed: [key, ...]}}      key = [[deleted slots], [[o, i], ...]]
  <- reply   {'id', 'pos', 'seeds': {seed: m}, 'nbytes'} + per seed float32 traj (m, 6, 60, 5) then float32 probs (m, 6)
  -> {'stop': true}
The model entry is the ledger's own: cl131.model_adapter.load_checkpoint_model, precision 'highest', deterministic; one batch
never mixes windows or seeds.
"""
import json
import os
import struct
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def read_exact(f, n):
    buf = b''
    while len(buf) < n:
        b = f.read(n - len(buf))
        if not b:
            return None
        buf += b
    return buf


def read_frame(f):
    """(doc, raw); (None, None) at end of stream, (doc, None) when the payload is cut off."""
    h = read_exact(f, 8)
    b = None if h is None else read_exact(f, struct.unpack('<Q', h)[0])
    if b is None:
        return None, None
    doc = json.loads(b.decode('utf-8'))
    raw = read_exact(f, int(doc['nbytes'])) if doc.get('nbytes') else b''
    return doc, raw


def write_frame(f, doc, raw=b''):
    b = json.dumps(doc, separators=(',', ':')).encode('utf-8')
    v = memoryview(struct.pack('<Q', len(b)) + b + raw)
    while len(v):                                             # an unbuffered pipe may take part of the bytes
        n = f.write(v)
        v = v[len(v) if n is None else n:]
    f.flush()


def install_guard(deny):
    deny = [os.path.realpath(d) for d in deny] + list(deny)

    def hook(event, args):
        if event == 'open' and args and isinstance(args[0], (str, bytes)):
            p = os.fsdecode(args[0])
            for q in (p, os.path.realpath(p)):
                if any(q == d or q.startswith(d.rstrip('/') + '/') for d in deny):
                    raise PermissionError('label location refused in the forward child')
    sys.addaudithook(hook)


class Models:
    def __init__(self, cfg):
        sys.path.insert(0, cfg['tools'])
        sys.path.insert(0, HERE)
        from pathlib import Path
        from cl131 import cache_build as CB, ledger as L
        from cl131.common import AGENT_FIELDS, sha256_file, tools_sha256
        from cl131.model_adapter import load_checkpoint_model
        import cl1005_core as M
        if tools_sha256() != cfg['tools_sha256']:
            raise RuntimeError('tools_sha256')
        self.CB, self.L, self.M, self.F = CB, L, M, tuple(AGENT_FIELDS)
        self.ad, self.ident = {}, {}
        if sha256_file(cfg['bound_json'][0]) != cfg['bound_json'][1]:
            raise RuntimeError('bound source list digest')
        with open(cfg['bound_json'][0], encoding='utf-8') as f:
            bound = json.load(f)
        for rel, sha in bound.items():
            if sha256_file(Path(cfg['unitraj_root']) / rel) != sha:
                raise RuntimeError('UniTraj source digest %s' % rel)
        for s, c in cfg['seeds'].items():
            ad = load_checkpoint_model(cfg['unitraj_root'], bound, c[0], c[1], cfg['device'], 'highest')
            ad.torch.set_num_threads(1)
            if ad.identity['epoch_completed'] != 100:
                raise RuntimeError('epoch %s' % s)
            self.ad[s] = ad
            self.ident[s] = {k: ad.identity[k] for k in ('checkpoint_sha256', 'epoch_completed', 'matmul_precision', 'device',
                                                         'torch', 'cuda', 'deterministic')}
        with open(os.path.join(cfg['cache'], 'WINDOWS.jsonl'), 'rb') as f:
            raw = f.read()
        import hashlib
        if hashlib.sha256(raw).hexdigest() != cfg['cache_index_sha256']:
            raise RuntimeError('cache index digest')
        self.cache = cfg['cache']
        self.rows = sorted((json.loads(x) for x in raw.decode('utf-8').splitlines() if x.strip()), key=lambda r: r['window_id'].encode('utf-8'))
        if hashlib.sha256('\n'.join(r['window_id'] for r in self.rows).encode('utf-8')).hexdigest() != cfg['keys_sha256']:
            raise RuntimeError('window order')
        self.bs = int(cfg['batch_size'])

    def forward(self, pos, seeds):
        meta, arrays = self.CB.load_window(self.cache, self.rows[pos])
        if any('gt' in k or 'future' in k for k in arrays):
            raise RuntimeError('cache window is not history-only')
        s0, cand = self.L.window_batches(meta, arrays)
        if int(np.asarray(arrays['w_track_index_to_predict']).reshape(())) != 0:
            raise RuntimeError('track index')
        mp, mm = arrays['w_map_polylines'], arrays['w_map_polylines_mask']
        out, n = {}, {}
        for s, keys in seeds.items():
            built = []
            for k in keys:
                key = self.M.combo_key(k[0], k[1])
                self.M.combo_ids(meta['slot_ids'], meta['cand_ids'], key)
                built.append(self.M.build_combo(s0, cand, key, self.F))
            tr, pr = [], []
            for c0 in range(0, len(built), self.bs):
                ch = built[c0:c0 + self.bs]
                b = len(ch)
                pred, score = self.ad[s].forward(
                    np.stack([x['obj_trajs'] for x in ch]), np.stack([x['obj_trajs_mask'] for x in ch]),
                    np.broadcast_to(mp, (b,) + mp.shape), np.broadcast_to(mm, (b,) + mm.shape), np.zeros(b, dtype=np.int64))
                if pred.shape[1:] != (6, 60, 5) or not (np.isfinite(pred).all() and np.isfinite(score).all()):
                    raise RuntimeError('forward output')
                tr.append(np.ascontiguousarray(pred, dtype=np.float32)); pr.append(np.ascontiguousarray(score, dtype=np.float32))
            out[s] = (np.concatenate(tr), np.concatenate(pr)) if built else (np.zeros((0, 6, 60, 5), np.float32), np.zeros((0, 6), np.float32))
            n[s] = len(built)
        return n, b''.join(out[s][0].tobytes() + out[s][1].tobytes() for s in seeds)


def main():
    fin, fout = sys.stdin.buffer, sys.stdout.buffer
    sys.stdout = sys.stderr                                   # nothing but frames on the pipe
    with open(sys.argv[1], encoding='utf-8') as f:
        cfg = json.load(f)
    install_guard(cfg['deny'])
    test = cfg.get('test') or {}
    if test and cfg.get('mode') != 'standin':
        raise SystemExit('test switches exist only in stand-in mode')
    if test.get('probe_label'):                               # rehearsal: show that the label really is out of reach
        try:
            open(test['probe_label'], 'rb').read(1)
            res = 'OPENED'
        except (PermissionError, FileNotFoundError) as e:
            res = type(e).__name__
        write_frame(fout, {'probe': res, 'visible': os.path.exists(test['probe_label'])})
    t0 = time.time()
    m = Models(cfg)
    write_frame(fout, {'ready': True, 'identities': m.ident, 'load_seconds': round(time.time() - t0, 1)})
    served = 0
    while True:
        req, _ = read_frame(fin)
        if req is None or req.get('stop'):
            return 0
        if test.get('crash_after') is not None and test.get('crash_device') in (None, cfg['device']):
            once, sticky = test.get('crash_once_marker'), test.get('crash_sticky_marker')
            due = served >= int(test['crash_after'])
            if (sticky and os.path.exists(sticky)) or (due and not (once and os.path.exists(once))):
                for mark in (once, sticky):               # once: later children live; sticky: later children die at once
                    if mark and not os.path.exists(mark):
                        open(mark, 'x').close()
                os._exit(17)
        n, raw = m.forward(int(req['pos']), req['seeds'])
        write_frame(fout, {'id': req['id'], 'pos': req['pos'], 'seeds': n, 'nbytes': len(raw)}, raw)
        served += 1


if __name__ == '__main__':
    sys.exit(main())
