"""CL167 step 2 (seed-3 outputs only): on the 795 development-matched windows of CL166, the scoring windows.csv
J_S0_mm / minADE_S0_mm are compared per window with CL166 GATE_PER_WINDOW_S0.csv model_top1_ade / model_min_ade6, and
their day-equal three-level means (ego_scorer.aggregate, same aggregation as CL166 score) with the CL166 totals
297.2520311768667 / 121.73506587370086 mm (REPORT_CL166: 297.25 / 121.74).
usage: python -I -B cl167_consistency.py WINDOWS_CSV GATE_PER_WINDOW_S0_CSV GATE_RESULT_JSON SCORER_DIR
"""
import csv
import importlib.util
import json
import os
import sys

TOL = 1e-9


def main(wcsv, gcsv, gjson, scorer):
    spec = importlib.util.spec_from_file_location('ego_scorer', os.path.join(scorer, 'ego_scorer.py'))
    sys.path.insert(0, scorer)
    ES = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ES)
    w = {r['window_id']: r for r in csv.DictReader(open(wcsv, newline='', encoding='utf-8'))}
    g = list(csv.DictReader(open(gcsv, newline='', encoding='utf-8')))
    agg_g = json.load(open(gjson, encoding='utf-8'))['score']['aggregate']
    rows, dmax = [], {'top1': 0.0, 'min': 0.0}
    for r in g:
        rec, ts, sha = json.loads(r['identity'])
        wid = '%s|%d|ego' % (rec, ts)
        x = w[wid]
        dmax['top1'] = max(dmax['top1'], abs(float(x['J_S0_mm']) - float(r['model_top1_ade'])))
        dmax['min'] = max(dmax['min'], abs(float(x['minADE_S0_mm']) - float(r['model_min_ade6'])))
        rows.append({'identity': wid, 'vehicle_id': r['vehicle_id'], 'date': r['date'], 'recording_id': rec,
                     'J_S0_mm': float(x['J_S0_mm']), 'minADE_S0_mm': float(x['minADE_S0_mm'])})
    out = {'windows': len(rows), 'per_window_max_abs_diff_mm': dmax}
    for f, gk in (('J_S0_mm', 'model_top1_ade'), ('minADE_S0_mm', 'model_min_ade6')):
        a = ES.aggregate(rows, f)
        out[f] = {'scoring_day_equal_mean': a['total'], 'cl166': agg_g[gk]['total'], 'abs_diff': abs(a['total'] - agg_g[gk]['total']),
                  'n_days': a['n_days'], 'n_recordings': a['n_recordings'], 'n_windows': a['n_windows']}
    out['ok'] = (len(rows) == 795 and max(dmax.values()) <= TOL
                 and all(out[f]['abs_diff'] <= TOL for f in ('J_S0_mm', 'minADE_S0_mm')))
    print(json.dumps(out, indent=1, sort_keys=True))
    return 0 if out['ok'] else 1


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:5]))
