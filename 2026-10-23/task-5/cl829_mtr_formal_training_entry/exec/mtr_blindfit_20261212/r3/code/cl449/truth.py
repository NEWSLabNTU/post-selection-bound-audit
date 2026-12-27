"""CL449 truth handles.

real     : only after the release file has been verified (worker.check_release) - cl131.scoring.H5Truth('dev', h5, cache,
           'scoring', unlock), whose constructor calls check_split before opening the H5; get(wid) reads only
           center_gt_trajs / center_gt_trajs_mask.  The H5 bytes are hashed inside the authorized access.
standin  : synthetic labels y = Y0 - e_syn (no file is opened).  Families: 'A' structured drift (finite thresholds expected),
           'B' isotropic noise, 'C' learnable signed shift along a fixed axis, 'D' near-exact labels.  Seeded by
           SeedSequence([44901, label_seed, system, dev index]).
"""
import math

import numpy as np

STANDIN_TAG = 44901
T = np.arange(1, 31, dtype=np.float64) / 30.0


def synth_error(family, label_seed, system, k, v0, f0row):
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([STANDIN_TAG, int(label_seed), int(system), int(k)])))
    v0 = float(v0)
    if family == 'A':
        a = 0.15 + 0.04 * v0
        th = 0.3 * math.tanh((v0 - 5.0) / 5.0)
        if f0row is not None:
            a += 0.1 * math.tanh(float(f0row[16]) / 10.0)
            th += 0.2 * math.tanh(float(f0row[17]) / 50.0)
        u = np.array([math.cos(th), math.sin(th)]); w = np.array([-math.sin(th), math.cos(th)])
        e = a * T[:, None] * u[None] + 0.3 * rng.standard_normal() * (T ** 2)[:, None] * w[None]
        return e + 0.03 * np.cumsum(rng.standard_normal((30, 2)), axis=0) / math.sqrt(30.0)
    if family == 'B':
        return 0.4 * rng.standard_normal(2)[None] * T[:, None] + 0.05 * rng.standard_normal((30, 2))
    if family == 'C':
        s = 1.0 if (f0row is None or float(f0row[16]) >= float(np.round(v0, 0))) else -1.0
        return s * 0.5 * T[:, None] * np.array([1.0, 0.2])[None] + 0.002 * rng.standard_normal((30, 2))
    if family == 'D':                       # near-exact labels: every action's utility within 1e-6 mm -> abstention rows
        return 1e-9 * rng.standard_normal((30, 2))
    raise ValueError('family')


class StandinTruth:
    def __init__(self, spec, system, window_ids, Y0, v0, F0, r_idx):
        self.gate = {'split': 'standin', 'purpose': 'scoring', 'unlocked': False}
        self.family, self.seed = spec['family'], int(spec['label_seed'])
        self.system = int(system)
        self.pos = {w: k for k, w in enumerate(window_ids)}
        self.Y0, self.v0 = Y0, v0
        self.f0 = {int(k): F0[j] for j, k in enumerate(r_idx)}
        self.gets = 0

    def get(self, wid):
        k = self.pos[wid]
        self.gets += 1
        e = synth_error(self.family, self.seed, self.system, k, self.v0[k], self.f0.get(k))
        return self.Y0[k] - e, np.ones(30, dtype=np.int8)

    def close(self):
        pass


class RealTruth:
    """Read-only labels of the Wayformer-format dev H5 through the registered reader's get(); the window-to-group map is digest-bound and
    must name every evaluation window once.  The split gate runs before the file is opened."""

    def __init__(self, SC, CM, h5_path, groups, window_ids, unlock):
        gate = CM.check_split('dev', 'scoring', unlock)
        if sorted(groups) != sorted(window_ids) or len(set(groups.values())) != len(groups):
            raise ValueError('group map')
        import h5py
        self.t = SC.H5Truth.__new__(SC.H5Truth)
        self.t.gate, self.t.f, self.t.group = gate, h5py.File(CM.guard_path(h5_path), 'r'), dict(groups)
        self.gate = gate
        self.gets = 0

    def get(self, wid):
        self.gets += 1
        return self.t.get(wid)

    def close(self):
        self.t.f.close()
