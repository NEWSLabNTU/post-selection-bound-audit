"""In-process pipeline for tests (no supervisor, no POSIX process features): label-free stage -> stand-in truth ->
section 2 -> P_diff -> serialize / read back / verify.  Mirrors cl449/worker.py run() from the imports to the read-back;
used by the unit tests on any platform.  Returns everything (stand-in only)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
for p in (ROOT, os.path.join(ROOT, 'frozen', 'cl259'), os.path.join(ROOT, 'frozen', 'cl162v12'),
          os.path.join(ROOT, 'frozen', 'cl131'), os.path.join(ROOT, 'frozen', 'wfledger')):
    if p not in sys.path:
        sys.path.insert(0, p)

import numpy as np  # noqa: E402

from cl162 import core as PC  # noqa: E402
from cl162 import features_v1 as FV  # noqa: E402
from wfledger import ledger as LG  # noqa: E402
from wfledger import history as HC  # noqa: E402
from cl131 import common as CM  # noqa: E402
from cl131 import scoring as SC  # noqa: E402
from cl449 import fitcore, inputs, pdiff, seal, truth as TR  # noqa: E402

ES = SC.load_ego_scorer(os.path.join(ROOT, 'frozen', 'scorer'))


def label_free(b, system):
    return inputs.LabelFree(PC, FV, LG, HC, b, system)


def labels(b, system, lf):
    dev = lf.dev
    tr = TR.StandinTruth(b['labels'], system, dev.window_id, lf.Y0, dev.v0, lf.F0, lf.r_idx)
    E = np.empty((dev.n, 30, 2)); J0 = np.empty(dev.n)
    for k, w in enumerate(dev.window_id):
        gt, mask = tr.get(w)
        m30 = np.asarray(mask)[:30]
        E[k] = lf.Y0[k] - np.asarray(gt, dtype=np.float64)[:30, :2]
        J0[k] = ES.ade(lf.Y0[k], np.asarray(gt, dtype=np.float64), m30)
    return E, J0


def run(b, system, hooks=None, device='cpu', threads=2, with_pdiff=True):
    lf = label_free(b, system)
    E, J0 = labels(b, system, lf)
    fd = fitcore.FitData(PC, lf.dev, E, lf.F0, lf.YALL, lf.KIND)
    res = fitcore.run_section2(fd, hooks)
    out = {'lf': lf, 'E': E, 'J0': J0, 'fd': fd, 'res': res}
    if with_pdiff:
        X20 = np.ascontiguousarray(lf.F0[:, :20])
        p = pdiff.shares(lf.dev, lf.r_idx)
        pd = pdiff.fit(PC, X20, J0[lf.r_idx], p, system, device, threads, hooks)
        identity = {'system': system, 'test': True}
        arrays = seal.handoff_arrays(res, pd)
        data = seal.serialize(arrays, identity)
        digest = seal.verify(data, arrays, identity, res, pd)
        out.update(pd=pd, arrays=arrays, identity=identity, data=data, digest=digest, X20=X20, p=p)
    return out
