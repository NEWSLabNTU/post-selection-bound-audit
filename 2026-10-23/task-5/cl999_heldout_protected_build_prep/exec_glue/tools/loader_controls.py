"""CL999A supplement 01 ruling 1: positive and negative controls of load_heldout.HeldoutInputs on the dev inputs.

Positive (per system): the bound dev loader cl449.inputs.LabelFree (with the dev feature table x_o / x_oi loaded as
the driver's dev path does) and the new HeldoutInputs (cache and ledger only, no feature table, no folds file) are
built in this process from the same staged code; every field the apply path reads is compared by dtype, shape and
bytes (lists and dicts by value).  Required by the ruling: the decision-time features (x_o, x_oi, the index columns,
H_cv geometry) and F0 columns 0-19 byte-identical; no fold-dependent field on the new structure.  The other fields
(F0 columns 20-35, Y0, S0 summaries, swap predictions, grouping) are compared and reported as well.
Negative (each a single-field change; each must be refused): a folds key in the spec; a folds file given as the
per-window rows; a fold column added to the rows; recording_id and vehicle_day values swapped; the city column renamed;
a split name the run did not authorize; two F0 columns swapped in the expected order.
Prints only; writes nothing.  usage: python -I -B RUN/tools/loader_controls.py RUN
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

RUN = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(RUN / 'code'))
import cl240_core as C  # noqa: E402
import cl244_core as Q  # noqa: E402
import load_heldout as LH  # noqa: E402
from cl131 import cache_build as CB, common, ledger as L, semantics as SEM  # noqa: E402
from cl162 import core as PC, features_v1 as FV  # noqa: E402
from cl449 import inputs as LF  # noqa: E402

SYSTEMS = ('20261006', '20261007', '20261008')
FOLDS = Path('/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/inputs/folds.csv')
DEV_ARRAYS = ('day', 'rec', 'rec_day', 'L', 'repl', 'widx', 'v0', 'alpha', 'win_share', 'repl_eval', 'row_off',
              'n_rows', 'cand_off', 'row_window', 'row_o', 'row_i', 'm_o', 'm_i', 'hcv_s', 'hcv_row', 'prox')
DEV_VALUES = ('window_id', 'n', 'day_names', 'rec_names', 'rec_members', 'day_recs', 'n_repl', 'n_oi', 'n_o')
DECISION_TIME = ('x_o', 'x_oi', 'row_o', 'row_i', 'row_window', 'row_off', 'n_rows', 'cand_off', 'm_o', 'm_i',
                 'hcv_s', 'hcv_row', 'prox')
MODEL_ARRAYS = ('Y0', 'S0S', 'TS0', 'PS0', 'r_idx')
FOLD_FIELDS = ('fold', 'day_fold', 'fold_days', 'fold_counts', 'expected_fold_counts', 'feat_dir', 'manifest')


def same_array(a, b):
    a, b = np.asarray(a), np.asarray(b)
    return a.dtype == b.dtype and a.shape == b.shape and a.tobytes() == b.tobytes()


def digest(a):
    return common.sha256_bytes(np.ascontiguousarray(a).tobytes())[:16]


def refused(fn):
    try:
        fn()
    except LH.HeldoutRefused as exc:
        return 'REFUSED: %s' % exc
    except Exception as exc:  # anything else is not a clean refusal
        return 'ERROR %s: %s' % (type(exc).__name__, exc)
    return 'ACCEPTED'


def main():
    sys.stdout.reconfigure(errors='backslashreplace')
    cfg = json.loads((RUN / 'input/config_loader.json').read_bytes())
    attributes_raw = Path(cfg['window_attributes']['path']).read_bytes()
    all_ok = True
    for s in SYSTEMS:
        t0 = time.time()
        binding = json.loads(Path(cfg['systems'][s]['binding']['path']).read_bytes())
        old = LF.LabelFree(PC, FV, L, CB, common, binding, int(s))
        fd = Path(binding['inputs']['features_dir'])
        old_x_o = np.load(fd / 'x_o.npy', mmap_mode='r', allow_pickle=False)
        old_x_oi = np.load(fd / 'x_oi.npy', mmap_mode='r', allow_pickle=False)
        t1 = time.time()
        spec = cfg['systems'][s]['heldout_inputs']
        new = LH.HeldoutInputs(PC, FV, L, CB, SEM, C, Q, common, spec, attributes_raw, ('dev',))
        t2 = time.time()
        rows = {}
        for name in DEV_ARRAYS:
            rows['dev.' + name] = same_array(getattr(old.dev, name), getattr(new.dev, name))
        for name in DEV_VALUES:
            rows['dev.' + name] = getattr(old.dev, name) == getattr(new.dev, name)
        rows['dev.x_o'] = same_array(old_x_o, new.dev.x_o)
        rows['dev.x_oi'] = same_array(old_x_oi, new.dev.x_oi)
        rows['F0[:, 0:20]'] = same_array(np.ascontiguousarray(old.F0[:, :20]), np.ascontiguousarray(new.F0[:, :20]))
        rows['F0[:, 20:36]'] = same_array(np.ascontiguousarray(old.F0[:, 20:]), np.ascontiguousarray(new.F0[:, 20:]))
        rows['F0 (whole)'] = same_array(old.F0, new.F0)
        rows['f0_names'] = old.f0_names == new.f0_names
        for name in MODEL_ARRAYS:
            rows[name] = same_array(getattr(old, name), getattr(new, name))
        rows['YALL'] = sorted(old.YALL) == sorted(new.YALL) and all(same_array(old.YALL[k], new.YALL[k]) for k in old.YALL)
        rows['KIND'] = sorted(old.KIND) == sorted(new.KIND) and all(same_array(old.KIND[k], new.KIND[k]) for k in old.KIND)
        rows['n_actions_kept'] = old.n_actions_kept == new.n_actions_kept
        rows['ledger_header'] = old.ledger_header == new.ledger_header
        rows['cache_header'] = old.cache_header == new.cache_header
        with open(fd / 'eval_windows.csv', encoding='utf-8', newline='') as f:
            import csv
            ev = list(csv.DictReader(f))
        rows['grouping (recording, vehicle_day, city) vs dev table'] = [
            (r['recording_id'], r['vehicle_day'], r['city']) for r in new.rows] == [
            (r['recording_id'], r['vehicle_day'], r['city_stratum']) for r in ev]
        absent = {name: not hasattr(new.dev, name) and not hasattr(new, name) for name in FOLD_FIELDS}
        old_has = {name: hasattr(old.dev, name) or hasattr(old, name) for name in FOLD_FIELDS}
        required = [k for k in rows if k.startswith('dev.') and k[4:] in DECISION_TIME] + ['F0[:, 0:20]']
        ok = all(rows.values()) and all(absent.values())
        all_ok &= ok
        print(json.dumps({'system': s, 'positive': 'PASS' if ok else 'FAIL',
                          'required_by_ruling_all_identical': all(rows[k] for k in required),
                          'fields_compared': len(rows), 'unequal': sorted(k for k, v in rows.items() if not v),
                          'fold_fields_absent_on_new': absent, 'fold_fields_present_on_LabelFree': old_has,
                          'shapes': {'x_o': list(new.dev.x_o.shape), 'x_oi': list(new.dev.x_oi.shape),
                                     'F0': list(new.F0.shape), 'windows': new.dev.n, 'replaceable': new.dev.n_repl},
                          'digests16': {'x_o': digest(new.dev.x_o), 'x_oi': digest(new.dev.x_oi), 'F0': digest(new.F0)},
                          'seconds': {'LabelFree': round(t1 - t0, 1), 'HeldoutInputs': round(t2 - t1, 1)}},
                         sort_keys=True))
        if s == SYSTEMS[0]:
            model_for_names = new
        del old, new, old_x_o, old_x_oi
    # ---- negative controls (single-field changes); each must be refused
    base = cfg['systems'][SYSTEMS[1]]['heldout_inputs']
    folds_raw = FOLDS.read_bytes()

    def build(spec, raw, splits=('dev',)):
        return LH.HeldoutInputs(PC, FV, L, CB, SEM, C, Q, common, spec, raw, splits)

    def with_attrs(raw):
        return dict(base, window_attributes_sha256=common.sha256_bytes(raw)), raw

    text = attributes_raw.decode('utf-8').splitlines()
    head = text[0].split(',')
    fold_col = '\n'.join([text[0] + ',fold'] + [line + ',0' for line in text[1:]]) + '\n'
    swapped = []
    for line in text[1:]:
        w, r, d, c = line.split(',')
        swapped.append(','.join([w, d, r, c]))
    swapped = '\n'.join([text[0]] + swapped) + '\n'
    renamed = '\n'.join([','.join(head[:3] + ['city_stratum'])] + text[1:]) + '\n'
    names = list(model_for_names.f0_names)
    names[0], names[1] = names[1], names[0]
    negatives = {
        'spec_with_folds_csv_key': refused(lambda: build(dict(base, folds_csv=str(FOLDS)), attributes_raw)),
        'folds_file_as_window_rows': refused(lambda: build(*with_attrs(folds_raw))),
        'fold_column_added_to_rows': refused(lambda: build(*with_attrs(fold_col.encode('utf-8')))),
        'recording_and_vehicle_day_swapped': refused(lambda: build(*with_attrs(swapped.encode('utf-8')))),
        'city_column_renamed': refused(lambda: build(*with_attrs(renamed.encode('utf-8')))),
        'unauthorized_split_name': refused(lambda: build(dict(base, split='confirmation'), attributes_raw)),
        'f0_columns_0_1_swapped': refused(lambda: LH.check_f0_names(model_for_names, names)),
    }
    neg_ok = all(v.startswith('REFUSED') for v in negatives.values())
    print(json.dumps({'negatives': negatives, 'all_refused': neg_ok}, sort_keys=True, ensure_ascii=False))
    print('LOADER_CONTROLS', 'PASS' if all_ok and neg_ok else 'FAIL')
    return 0 if all_ok and neg_ok else 1


if __name__ == '__main__':
    sys.exit(main())
