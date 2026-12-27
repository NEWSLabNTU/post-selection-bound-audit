"""The two first-read programs side by side: NativeProvider + bound.annotations of the Wayformer read, unchanged but for the constants named here, and labels41.Converted through seed41.Truth."""
import os, ast, contextlib, copy, io, json, pickle, sys, types
from pathlib import Path
HERE = Path(__file__).resolve().parent
FINAL = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
sys.path[:0] = [str(FINAL / 'code'), str(FINAL / 'rehearsal')]
import numpy as np
import labels_try42 as T
import labels41 as L
import store41, seed41, ledger41
from store41 import Refused, sha, wire
T5 = Path('D:/Codex/2026-10-23/task-5')


def provider(total, kept):
    text = (T5 / 'cl1315_wf_first/native_provider.py').read_text('utf-8')
    assert text.count('5867') == 2 and text.count('5858') == 1
    text = text.replace('5867', str(total)).replace('5858', str(kept)).replace('from .receipts import need, SEEDS', '')

    def need(v):
        if not v:
            raise ValueError('WF hold')
    env = dict(need=need, SEEDS=(20261006, 20261007, 20261008))
    exec(compile(text, 'native_provider', 'exec'), env)
    return env['NativeProvider']


def bound_annotations(entry, total):
    """bound.annotations with the made-up places."""
    text = (HERE / 'bound_copy.py').read_text('utf-8')
    f, = [n for n in ast.parse(text).body if isinstance(n, ast.FunctionDef) and n.name == 'annotations']
    src = ast.get_source_segment(text, f)
    assert src.count('5867') == 1
    src = src.replace('5867', str(total))

    def need(v):
        if not v:
            raise ValueError('WF hold')

    def read(p, h, private=False):
        b = Path(p).read_bytes()
        need(sha(b) == h)
        return b
    import struct
    env = dict(need=need, sha=sha, json=json, Path=Path, sys=sys, types=types, struct=struct, read=read, RELEASE=entry['bindings']['sha256'], ANN=entry['annotations']['path'],
               PROTO=Path(entry['proto']['path']), PROTO_SHA=entry['proto']['sha256'])
    exec(compile(src, 'bound', 'exec'), env)
    return env['annotations']


class Authority:
    def __init__(self, ds, entry, stage, excluded=()):
        self.ds, self.entry, self.stage, self.excluded = ds, entry, stage, set(excluded)
        self.d = json.loads(Path(entry['bindings']['path']).read_bytes())

    def claim_native_truth_once(self, seed, obj, prenative):
        def records():
            for i, (sid, ego) in enumerate(self.stage):
                scene = L.Scene(io.BytesIO(Path(self.d['locators'][sid]['path']).read_bytes())).load()      # 241 had metadrive
                if sid in self.excluded:
                    v = np.asarray(scene['tracks'][ego]['state']['valid'])
                    v = v[:, 0] if v.ndim == 2 else v
                    yield dict(superset_index=i, sid=sid, sdc_id=ego, valid_21_50=np.ones(30, bool))      # native_provider.py:44 asks all thirty of an excluded scene too
                else:
                    yield dict(superset_index=i, sid=sid, sdc_id=ego, scene=scene)
        return self.ds, records()

    def claim_annotations_once(self, seed, obj, ids):
        sys.modules.pop('causal_labels_pb2', None)
        return bound_annotations(self.entry, len(self.stage))(Path(self.entry['bindings']['path']).read_bytes(), ids)


def wayformer(ds, entry, stage, anchor, excluded=()):
    """({sid: y}, {sid: annotation}) or the words of the refusal."""
    from types import SimpleNamespace as NS
    cls = provider(len(stage), len(stage) - len(excluded))
    a = Authority(ds, entry, stage, excluded)
    p = cls(a, 20261006, NS(state='opening', seed=20261006))
    pre = [dict(scenario_id=s, sdc_id=e, cached=s not in a.excluded, anchor_us=anchor[s]) for s, e in stage]
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            y = {sid: (v, t) for sid, v, t in p.scan(20261006, pre)}
        return y, p.annotations(p.final)
    except Exception as e:
        return '%s: %s' % (type(e).__name__, e), None
