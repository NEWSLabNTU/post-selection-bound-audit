"""The one label opening: release gate, durable start line, single scan through the registered provider classes.

stand-in  womdr.provider.SyntheticProvider (unchanged).
real      womdr.provider.RealProvider.scan / _prepare (unchanged code of the registered read); only its constructor is
          replaced, because the registered VerifiedRelease is bound to the three per-seed reads of 2026-12-06.  This
          gate needs its own signed release (RELEASE_KEYS) and is never called with mode 'real' in the rehearsal.
The scan covers the three seeds at once: one provider, one scan, one ACCESS record (tag SCAN_TAG instead of a seed).
"""
import json
import os

import numpy as np

import wmo_common as U

SCAN_TAG = 20261212
PURPOSE = 'CL1005-WOMD-multi-object-single-read'
RELEASE_KEYS = ('purpose', 'mode', 'run_root', 'config_sha256', 'registered_release', 'owner_ruling', 'shared_log_start_line_sha256')


class Release:
    """What RealProvider reads from its `verified` object."""

    def __init__(self, sha, run_root, locators, annotations):
        self.summary, self.run_root = {'release_sha256': sha}, run_root
        self._locators, self._annotations = locators, annotations


def verify_release(path, want, cfg_sha, root, shared_line):
    """Fail closed, before the start line and before any label path is opened."""
    if not path or not want or not os.path.isfile(path) or U.sha_file(path) != want:
        raise U.Refused('release absent or digest mismatch')
    with open(path, encoding='utf-8') as f:
        rel = json.load(f)
    if sorted(rel) != sorted(RELEASE_KEYS) or rel['purpose'] != PURPOSE or rel['mode'] != 'real':
        raise U.Refused('release fields, purpose or mode')
    if os.path.realpath(rel['run_root']) != os.path.realpath(root):
        raise U.Refused('release names another run root')
    if rel['config_sha256'] != cfg_sha:
        raise U.Refused('release names another config')
    if not shared_line or rel['shared_log_start_line_sha256'] != shared_line:
        raise U.Refused('start line of the shared access log not bound')
    U.bound(rel['owner_ruling'])
    with open(U.bound(rel['registered_release']), encoding='utf-8') as f:
        reg = json.load(f)                                    # locators: paths and digests only, no label content
    return Release(want, os.path.realpath(root), reg['locators'], reg['annotations'])


def open_once(mode, cfg, root, mapping, cache, release, start_record, on_stage):
    """Write the start line, then scan once.  Returns {scenario_id: valid}, {scenario_id: (30, 2) future xy}."""
    from womdr import provider as PV
    run_dir = os.path.join(root, 'run')
    if any(f.startswith('ACCESS_') for f in os.listdir(run_dir)):
        raise U.Refused('this run root already consumed its access')
    if mode == 'real':
        PV.check_source_metadata(release, mapping['prenative'], mapping['stage0'])

        class OnceReal(PV.RealProvider):
            def __init__(self):
                self.verified, self.cfg, self.run_dir = release, cfg, run_dir
                self._scanned = self._scan_done = self._annotated = False
                PV.Boundary.real_constructed += 1
    try:
        U.append_line(cfg['access_log'], start_record)        # before the provider exists, hence before any label
    except OSError as e:
        raise U.Refused('start line not written: %s' % type(e).__name__)
    on_stage('start_line_written')
    prov = OnceReal() if mode == 'real' else PV.SyntheticProvider(cfg['standin_truth'], run_dir)
    on_stage('labels_opening')
    prenative = [dict(r, cached=r['scenario_id'] in cache.pos) for r in mapping['prenative']]
    validity, truth = {}, {}
    for sid, valid, gt in prov.scan(SCAN_TAG, prenative):     # consume_attempt is its first act
        v = np.asarray(valid)
        if v.shape != (30,) or v.dtype != np.bool_:
            raise RuntimeError('validity must be exactly 30 bits')
        ok = bool(v.all())
        validity[sid] = ok
        if sid in cache.pos and ok:
            if gt is None or np.asarray(gt).shape != (30, 2):
                raise RuntimeError('cached eligible scene without native truth')
            truth[sid] = np.array(gt, dtype=np.float64, copy=True)
        elif gt is not None:
            raise RuntimeError('coordinates for an ineligible or uncached scene')
    prov.__dict__.clear()
    on_stage('labels_closed')
    return validity, truth, PV.Boundary.snapshot()
