"""Positive real-reader path on synthetic files in the real writer formats (review finding 9).

usage: python -B tests/real_reader_harness.py make WORK        writes synthetic inputs, a CL133-layout H5, a synthetic
                                                              registration file and unlock (no real data)
       python -B tests/real_reader_harness.py read WORK        label-free stage, cl131.scoring.H5Truth via the worker's
                                                              RealTruth, the worker's truth_pass; prints counts only
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def main(a):
    cmd, work = a[1], os.path.abspath(a[2])
    import standin_data as SD
    import pipeline_local as PL
    from cl449 import codefiles
    if cmd == 'make':
        info = SD.make(os.path.join(work, 'data'), seed=5)
        SD.make_h5(info, os.path.join(work, 'writer.h5'))
        reg = os.path.join(work, 'registration.md')
        open(reg, 'w').write('synthetic registration (real-reader harness)\n')
        rsha = SD.sha_file(reg)
        json.dump({'purpose': 'scoring', 'phrase': 'DEV-UNBLIND:scoring:%s' % rsha, 'registration_sha256': rsha,
                   'registration_path': reg}, open(os.path.join(work, 'unlock.json'), 'w'))
        _, table = codefiles.manifest(os.path.dirname(HERE))
        rt = {'threads': 2, 'device': 'cpu', 'device_name': 'cpu', 'cuda_visible_devices': '', 'cublas_workspace_config':
              ':4096:8', 'torch': '', 'cuda': '', 'numpy': ''}
        json.dump(SD.binding(info, 20261006, table, rt), open(os.path.join(work, 'binding.json'), 'w'))
        return 0
    import numpy as np
    from cl449 import fitcore, truth as TR
    import importlib
    W = importlib.import_module('cl449.worker')
    b = json.load(open(os.path.join(work, 'binding.json')))
    lf = PL.label_free(b, 20261006)
    unlock = json.load(open(os.path.join(work, 'unlock.json')))
    tr = TR.RealTruth(PL.SC, os.path.join(work, 'writer.h5'), b['inputs']['cache_dir'], unlock)
    E, J0 = W.truth_pass(tr, lf.dev.window_id, lf.Y0, lf.TS0, lf.PS0, PL.ES, np, fitcore)
    tr.close()
    print(json.dumps({'gets': tr.gets, 'windows': lf.dev.n, 'finite': bool(np.isfinite(E).all() and np.isfinite(J0).all())}))
    return 0 if tr.gets == lf.dev.n else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
