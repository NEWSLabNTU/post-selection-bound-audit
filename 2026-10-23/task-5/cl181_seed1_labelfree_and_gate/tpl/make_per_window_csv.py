"""CL166: write the per-window S0 rows returned by ego_scorer.score (GATE_RESULT.json score.windows) as CSV,
same columns as CL149 GATE_PER_WINDOW_S0.csv.  usage: python -I -B make_per_window_csv.py GATE_RESULT.json OUT.csv"""
import csv, json, sys
COLS = ['recording_id', 'vehicle_id', 'date', 'identity', 'model_top1_ade', 'model_min_ade6', 'model_fde', 'reference_available',
        'cv_ade', 'cv_fde', 'k6_min_ade6', 'd_top1_vs_cv', 'd_minade6_vs_k6', 'reference_lag_frames', 'reference_zero_speed']
g = json.load(open(sys.argv[1], encoding='utf-8'))
with open(sys.argv[2], 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(COLS)
    for r in g['score']['windows']:
        w.writerow([json.dumps(r[c]) if c == 'identity' else r[c] for c in COLS])
