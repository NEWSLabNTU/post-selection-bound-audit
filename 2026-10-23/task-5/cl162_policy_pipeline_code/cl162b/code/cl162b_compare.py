"""CL162B comparison of the three fits.  Usage: python cl162b_compare.py RUN1 RUN2 RUN3 > cmp.json"""
import csv
import hashlib
import json
import math
import os
import sys


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def load(d):
    s = json.load(open(os.path.join(d, 'SUMMARY.json'), encoding='utf-8'))
    with open(os.path.join(d, 'fold0_top.csv'), encoding='utf-8', newline='') as f:
        top = {r['window_id']: r for r in csv.DictReader(f)}
    return s, top


r1, r2, r3 = sys.argv[1:4]
(s1, t1), (s2, t2), (s3, t3) = load(r1), load(r2), load(r3)
out = {}
# 1. run 1 vs run 2
snaps = {}
for T in ('1000', '3000', '10000'):
    f = 'snap_%05d.bin' % int(T)
    a, b = open(os.path.join(r1, f), 'rb').read(), open(os.path.join(r2, f), 'rb').read()
    snaps[T] = {'run1_sha256': hashlib.sha256(a).hexdigest(), 'run2_sha256': hashlib.sha256(b).hexdigest(),
                'byte_identical': a == b,
                'json_identical': open(os.path.join(r1, 'snap_%05d.json' % int(T)), 'rb').read() ==
                open(os.path.join(r2, 'snap_%05d.json' % int(T)), 'rb').read()}
out['run1_vs_run2'] = {
    'snapshots': snaps,
    'standardizer_identical': open(os.path.join(r1, 'standardizer.bin'), 'rb').read() ==
    open(os.path.join(r2, 'standardizer.bin'), 'rb').read(),
    'fold0_windows': len(t1),
    'fold0_top_csv_identical': open(os.path.join(r1, 'fold0_top.csv'), 'rb').read() ==
    open(os.path.join(r2, 'fold0_top.csv'), 'rb').read(),
    'fold0_top_action_differs': sum(t1[w]['row'] != t2[w]['row'] for w in t1),
    'fold0_top_score_differs': sum(t1[w]['score_mm'] != t2[w]['score_mm'] for w in t1),
    'loss_per_step_identical': open(os.path.join(r1, 'loss_per_step.npy'), 'rb').read() ==
    open(os.path.join(r2, 'loss_per_step.npy'), 'rb').read(),
    'gradnorm_per_step_identical': open(os.path.join(r1, 'gradnorm_preclip_per_step.npy'), 'rb').read() ==
    open(os.path.join(r2, 'gradnorm_preclip_per_step.npy'), 'rb').read(),
}
# 2. run 1 stats (also run 2, run 3 for reference)
keys = ('stopped', 'steps_recorded_loss', 'steps_recorded_preclip_norm', 'loss_all_finite', 'gradnorm_all_finite',
        'loss_mean_first_1000', 'loss_mean_last_1000', 'gradnorm_preclip_max', 'gradnorm_preclip_median',
        'gradnorm_preclip_steps_gt_5', 'gradnorm_hook_max', 'fit_seconds', 'load_seconds', 'total_seconds',
        'cuda_max_allocated_bytes', 'device_name', 'torch', 'cuda', 'clip', 'seed', 'labels_header_kind')
out['stats'] = {name: {k: s.get(k) for k in keys} for name, s in (('run1', s1), ('run2', s2), ('run3', s3))}
for name, s in (('run1', s1), ('run2', s2), ('run3', s3)):
    out['stats'][name]['snapshots_all_finite'] = all(v['all_finite'] for v in s['snapshot_files'].values())
    out['stats'][name]['snapshot_bin_sha256'] = {T: v['bin_sha256'] for T, v in s['snapshot_files'].items()}
    out['stats'][name]['fold0'] = s['fold0']
# 3. run 3 vs run 1
diff = [w for w in t1 if t1[w]['row'] != t3[w]['row']]
gaps = [abs(float(t3[w]['score_mm']) - float(t1[w]['score_mm'])) for w in t1]
out['run3_vs_run1'] = {
    'fold0_top_action_differs': len(diff),
    'fold0_top_score_max_abs_diff_mm': max(gaps),
    'snapshots_byte_identical': {T: open(os.path.join(r1, 'snap_%05d.bin' % int(T)), 'rb').read() ==
                                 open(os.path.join(r3, 'snap_%05d.bin' % int(T)), 'rb').read()
                                 for T in ('1000', '3000', '10000')},
    'fold0_weighted_mse_mm2': {'run1': s1['fold0']['weighted_mse_mm2'], 'run3': s3['fold0']['weighted_mse_mm2']},
}
json.dump(out, sys.stdout, indent=1, sort_keys=True)
print()
