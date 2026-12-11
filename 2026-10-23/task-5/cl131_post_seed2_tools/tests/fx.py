"""One synthetic dev-like fixture per test process: 4 scenes, real native writer, cache built by the tool."""
import os
import shutil
import tempfile

import harness as H

_STATE = {}

SCENES = [  # sid, kwargs, vehicle_day, recording, anchor
    ('aaaa', dict(seed=1, n_hist=20, n_cur_invalid=3, n_ped=2), 'd1', 'r1', 1000000),
    ('bbbb', dict(seed=2, n_hist=5, n_cur_invalid=1, n_ped=0, n_future_only=1), 'd1', 'r2', 2000000),
    ('cccc', dict(seed=3, n_hist=16, ego_v=0.1), 'd2', 'r3', 3000000),               # slow ego: no H5 record
    ('dddd', dict(seed=4, n_hist=8, n_cur_invalid=9, n_ped=1), 'd2', 'r3', 4000000),  # anchor-invalid objects inside S0
]


def build(tmp=None, scenes_override=None):
    from cl131 import cache_build as CB
    tmp = tmp or tempfile.mkdtemp(prefix='cl131_')
    scenes = [(sid, H.make_scene(sid=sid, **kw), d, r, ts) for sid, kw, d, r, ts in SCENES]
    if scenes_override:
        scenes = scenes_override(scenes)
    recs, prov = H.build_fixture(tmp, scenes)
    src = CB.DictInputSource(recs)
    cache = os.path.join(tmp, 'cache')
    stats = CB.build_cache(cache, CB.read_window_list(os.path.join(tmp, 'windows.csv')),
                           CB.read_manifest(os.path.join(tmp, 'manifest.json')), prov, src, H.native_class(), H.read_config(),
                           {'split': 'synthetic'}, log=lambda *a: None)
    return {'tmp': tmp, 'cache': cache, 'recs': recs, 'prov': prov, 'src': src, 'stats': stats, 'scenes': scenes}


def get():
    if 'f' not in _STATE:
        _STATE['f'] = build()
    return _STATE['f']


def wid(sid):
    for s, _, d, r, ts in SCENES:
        if s == sid:
            return '%s|%d|ego' % (r, ts)
