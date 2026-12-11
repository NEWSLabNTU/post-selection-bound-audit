"""CL429: load each C_TRAIN_<seed>.npz through CL279's analysis_core.CorrectionTable and let it run its own check.

usage: python cl429_ctcheck.py --input RECORDS.npz --tables DIR [--seeds ...]
The table is called on the records' own v0 (this runs CorrectionTable's shape / finiteness / monotone-cut check);
the lookup is compared with values[layer] for v0 >= 0.5 and 0 below (layer counted independently).  Prints booleans
and fixed codes only; writes nothing.  rc 0 = all pass.
"""
import argparse
import hashlib
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
BOUND = {'analysis_core.py': '7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267',
         'cl240_core.py': '00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40',
         'cl243_core.py': '5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8',
         'cl244_core.py': '97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c',
         'cl245_core.py': 'd41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb',
         'cl247_core.py': '4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db',
         'cl248_core.py': '2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de',
         'cl253_core.py': 'e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2'}


def emit(ev, **kv):
    print(json.dumps(dict(ev=ev, **kv), sort_keys=True), flush=True)


def sha(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', required=True)
    ap.add_argument('--tables', required=True)
    ap.add_argument('--seeds', default='20261006,20261007,20261008')
    a = ap.parse_args(argv)
    try:
        if any(sha(os.path.join(HERE, k)) != v for k, v in BOUND.items()):
            emit('stop', code='E601')
            return 3
        from analysis_core import CorrectionTable
        with np.load(a.input, allow_pickle=False) as z:
            v0 = np.array(z['v0'], dtype=np.float64)
        ok_all = True
        for s in [int(x) for x in a.seeds.split(',')]:
            with np.load(os.path.join(a.tables, 'C_TRAIN_%d.npz' % s), allow_pickle=False) as t:
                table = CorrectionTable(**{k: np.array(t[k]) for k in t.files})
            try:
                got = table(v0)
                own_check = True
            except ValueError:
                got, own_check = None, False
            match = False
            if own_check:
                layer = (v0[:, None] >= table.cuts[None, :]).sum(axis=1)
                want = np.where((v0 >= 0.5)[:, None, None], table.values[layer], 0.0)
                match = bool(got.shape == want.shape and got.tobytes() == want.tobytes())
            ok = bool(own_check and match and table.minimum_speed == 0.5)
            ok_all &= ok
            emit('correction_table', seed=s, loaded=True, own_check_passed=own_check, minimum_speed_is_0_5=table.minimum_speed == 0.5,
                 lookup_matches_rule=match, slow_records_uncorrected=bool(own_check and not got[v0 < 0.5].any()), ok=ok)
        emit('correction_table_done', all_ok=bool(ok_all))
        return 0 if ok_all else 5
    except BaseException:  # noqa: BLE001
        emit('stop', code='E699')
        return 4


if __name__ == '__main__':
    sys.exit(main())
