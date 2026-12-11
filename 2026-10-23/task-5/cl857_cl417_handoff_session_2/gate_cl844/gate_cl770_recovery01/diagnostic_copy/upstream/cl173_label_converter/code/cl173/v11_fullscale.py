"""CL173: v1.1 loader tests at full scale on synthetic content (never on real labels).

REAL_TABLE = heavy synthetic slices assembled with kind 'real' (real marker, synthetic content);
SYN_TABLE  = the same slices assembled with kind 'synthetic'.
Checks: v1.1 without switch refuses REAL_TABLE; with the switch (argument and environment variable) accepts it and the
arrays equal SYN_TABLE's (read by frozen v1.0); unlock for another table refuses; a header whose slice SHA is altered
refuses; v1.0 refuses REAL_TABLE; v1.1 reads SYN_TABLE exactly as v1.0.
Usage: python -B -m cl173.v11_fullscale V11_LABELS_PY REAL_TABLE SYN_TABLE FEATURES WORKDIR OUT_JSON
"""
import importlib.util
import json
import os
import shutil
import sys

import numpy as np

from .common import ARRAYS, dump_json, sha256_file


def main(argv=None):
    v11, real, syn, feat, work, out = (argv or sys.argv[1:])[:6]
    from cl162 import labels as LB10
    spec = importlib.util.spec_from_file_location('cl162_v11_labels', v11)
    LB11 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(LB11)
    os.environ.pop(LB11.REAL_UNLOCK_ENV, None)
    os.makedirs(work, exist_ok=False)
    res = {'v11_labels_sha256': sha256_file(v11)}

    def refused(fn):
        try:
            fn()
        except (LB11.LabelRefused, LB10.LabelRefused) as e:
            return 'refused: %s' % e
        return 'ACCEPTED'

    def unlock(table, name, sha=None):
        p = os.path.join(work, name)
        h = json.load(open(os.path.join(table, 'HEADER.json'), encoding='utf-8'))
        dump_json(p, {'format': LB11.REAL_UNLOCK_FORMAT, 'accept_real_labels': True,
                      'label_header_sha256': sha or sha256_file(os.path.join(table, 'HEADER.json')),
                      'slice_header_sha256': [x['header_sha256'] for x in h['slices']]})
        return p

    res['v11_real_without_switch'] = refused(lambda: LB11.open_label_table(real, feat))
    res['v10_real'] = refused(lambda: LB10.open_label_table(real, feat))
    u = unlock(real, 'unlock.json')
    r1 = LB11.open_label_table(real, feat, real_unlock=u)
    os.environ[LB11.REAL_UNLOCK_ENV] = u
    r2 = LB11.open_label_table(real, feat)
    os.environ.pop(LB11.REAL_UNLOCK_ENV)
    s10 = LB10.open_label_table(syn, feat)
    s11 = LB11.open_label_table(syn, feat)
    res['v11_real_with_switch_arg_equals_synthetic'] = all(np.array_equal(r1[n], s10[n]) and r1[n].dtype == s10[n].dtype
                                                          for n in ARRAYS)
    res['v11_real_with_switch_env_equals_synthetic'] = all(np.array_equal(r2[n], s10[n]) for n in ARRAYS)
    res['v11_synthetic_equals_v10'] = all(np.array_equal(s11[n], s10[n]) for n in ARRAYS) and s11['header'] == s10['header']
    res['v11_unlock_other_table'] = refused(lambda: LB11.open_label_table(real, feat,
                                                                          real_unlock=unlock(real, 'u_other.json', '0' * 64)))
    bad = os.path.join(work, 'tampered')
    shutil.copytree(real, bad)
    h = json.load(open(os.path.join(bad, 'HEADER.json'), encoding='utf-8'))
    h['slices'][1]['arrays']['Gdel'] = 'f' * 64
    dump_json(os.path.join(bad, 'HEADER.json'), h)
    res['v11_slice_sha_mismatch'] = refused(lambda: LB11.open_label_table(bad, feat,
                                                                          real_unlock=unlock(bad, 'u_bad.json')))
    ok = (res['v11_real_without_switch'].startswith('refused') and res['v10_real'].startswith('refused')
          and res['v11_real_with_switch_arg_equals_synthetic'] and res['v11_real_with_switch_env_equals_synthetic']
          and res['v11_synthetic_equals_v10'] and res['v11_unlock_other_table'].startswith('refused')
          and res['v11_slice_sha_mismatch'].startswith('refused'))
    res['all_pass'] = bool(ok)
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(res, f, indent=1, sort_keys=True)
    print(json.dumps(res, sort_keys=True))
    return 0 if ok else 5


if __name__ == '__main__':
    sys.exit(main())
