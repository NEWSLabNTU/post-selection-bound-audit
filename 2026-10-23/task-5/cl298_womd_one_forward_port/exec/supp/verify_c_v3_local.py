"""CL298 v3: local check of the fetched real C outputs (JSON only; the per-window CSVs stay on 241).

Written after the v3 C run was launched; not part of the frozen package, not run on 241.  Reads only the fetched JSON
files and the server SHA listing.  Checks: every fetched file's SHA equals the server listing; every JSON file's SHA
equals the driver's own STAND-IN_CHECKS.file_sha256 entry; CHECKS complete; STAND-IN outer keys and N6-1se flags; the
per-fold parameters (11 arms, 5 folds, no M1/M2, RELABEL fold PERM[f] equals RUN_1 fold f; RUN_1 == RUN_2 bytes);
SUMMARY content (endpoints, pairs, increments, finite) and RELABEL SUMMARY == RUN_1 SUMMARY.  Prints a JSON verdict.

  python verify_c_v3_local.py FETCH_DIR SHA_LISTING
"""
import hashlib
import json
import math
import os
import sys

TAG = 'STAND-IN'
FLAG = '补充说明 04 未冻结'
NOTE = 'STAND-IN，仅验证流程，无科学含义'
SEEDS = (20261006, 20261007)
NAMES = ('RUN_1', 'RUN_2', 'RELABEL')
PERM = (2, 4, 1, 0, 3)
LABELS = sorted(['C(F0)', 'CG(F0)', 'S(F0)', 'N1(F0)', 'N2(F0)', 'N3(F0)', 'N4(F0)', 'N5(F0)', 'N6(F0)', 'S_donor(F0)',
                 'N6-1se〔%s〕' % FLAG])
PAIRS = sorted(['N6(F0)-M1', 'M2-C-eval', 'N6(F0)-M2', 'N6-1se〔%s〕-N6(F0)' % FLAG])


def sha(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def rd(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def flag_scan(obj, path=''):
    bad = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == 'N6-1se_flag':
                bad += [] if v == FLAG else [path + '/' + k]
            elif 'N6-1se' in k and FLAG not in k:
                bad.append(path + '/' + k)
            bad += flag_scan(v, path + '/' + k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            bad += flag_scan(v, '%s[%d]' % (path, i))
    elif isinstance(obj, str) and 'N6-1se' in obj and FLAG not in obj:
        bad.append(path)
    return bad


def finite_band(e):
    return all(isinstance(e[k], float) and math.isfinite(e[k]) for k in ('point', 'low', 'high'))


def main(fetch, listing):
    root = os.path.join(fetch, 'c_run_v3')
    server = {}
    with open(listing, encoding='utf-8') as f:
        for line in f:
            h, p = line.split(None, 1)
            server[p.strip().lstrip('*')] = h
    ok = {}
    out = {'fetched_vs_server': {}}
    n_checked = 0
    for p, h in sorted(server.items()):
        lp = os.path.join(fetch, p)
        if os.path.isfile(lp):
            n_checked += 1
            ok['sha_' + p] = sha(lp) == h
    out['fetched_files_checked'] = n_checked
    out['server_files'] = len(server)
    out['server_csv_not_fetched'] = sorted(p for p in server if p.endswith('.csv'))
    ok['no_csv_fetched'] = not any(os.path.exists(os.path.join(fetch, p)) for p in out['server_csv_not_fetched'])
    chk = rd(os.path.join(root, '%s_CHECKS.json' % TAG))
    ok['checks_outer'] = list(chk) == [TAG]
    chk = chk[TAG]
    for k in ('complete', 'byte_identical_RUN_1_RUN_2', 'relabel_identical_per_window_and_choices', 'summary_all_finite',
              'ten_scenario_test'):
        ok['checks_' + k] = chk[k] is True
    ok['checks_tags'] = sorted(chk['tags_complete']) == sorted(NAMES) and all(chk['tags_complete'].values())
    ok['checks_perm'] = chk['fold_permutation'] == list(PERM)
    ok['checks_flag_note'] = chk['N6-1se_flag'] == FLAG and chk['note'] == NOTE
    ok['checks_per_seed'] = sorted(chk['per_seed_checks']) == sorted(str(s) for s in SEEDS) and all(
        v['passed'] is True for v in chk['per_seed_checks'].values())
    out['per_seed_checks'] = chk['per_seed_checks']
    # every file listed by the driver: JSON files fetched must match the driver's own SHA; CSV SHA must match the server
    for nm in NAMES:
        for f, h in chk['file_sha256'][nm].items():
            p = 'c_run_v3/%s_%s/%s' % (TAG, nm, f)
            ok['driver_sha_vs_server_' + p] = server.get(p) == h
    expect = sorted(['%s_%s_s%d.%s' % (TAG, k, s, e) for s in SEEDS for k, e in
                     (('PER_WINDOW', 'csv'), ('PARAMS', 'json'), ('SEED_CHECKS', 'json'))] + ['%s_SUMMARY.json' % TAG])
    ok['driver_file_lists'] = all(sorted(chk['file_sha256'][nm]) == expect for nm in NAMES)
    for f in expect:
        ok['RUN_1_eq_RUN_2_' + f] = chk['file_sha256']['RUN_1'][f] == chk['file_sha256']['RUN_2'][f]
    pf = {}
    for nm in NAMES:
        for s in SEEDS:
            j = rd(os.path.join(root, '%s_%s' % (TAG, nm), '%s_PARAMS_s%d.json' % (TAG, s)))
            ok['params_outer_%s_%d' % (nm, s)] = list(j) == [TAG]
            p = j[TAG]
            pf[(nm, s)] = p['per_fold']
            ok['params_labels_%s_%d' % (nm, s)] = sorted(p['per_fold']) == LABELS
            ok['params_folds_%s_%d' % (nm, s)] = all(sorted(x['outer_fold'] for x in v) == list(range(5)) for v in p['per_fold'].values())
            ok['params_n6se_flag_%s_%d' % (nm, s)] = all(x['chosen'].get('flag') == FLAG for x in p['per_fold']['N6-1se〔%s〕' % FLAG])
            ok['params_note_%s_%d' % (nm, s)] = p['note'] == NOTE and p['N6-1se_flag'] == FLAG
    for s in SEEDS:
        ok['params_relabel_%d' % s] = all(
            {x['outer_fold']: x['chosen'] for x in pf[('RUN_1', s)][lab]}[f] ==
            {x['outer_fold']: x['chosen'] for x in pf[('RELABEL', s)][lab]}[PERM[f]] for lab in LABELS for f in range(5))
    sm = {nm: rd(os.path.join(root, '%s_%s' % (TAG, nm), '%s_SUMMARY.json' % TAG)) for nm in NAMES}
    ok['summary_outer'] = all(list(v) == [TAG] for v in sm.values())
    s1 = sm['RUN_1'][TAG]
    ok['summary_relabel_equal'] = sm['RELABEL'][TAG] == s1
    ok['summary_note_level'] = s1['note'] == NOTE and s1['level'] == 0.9875
    ok['summary_delta'] = isinstance(s1['delta_W_mm'], float) and math.isfinite(s1['delta_W_mm']) and s1['delta_W_mm'] > 0
    ok['summary_endpoints'] = sorted(s1['endpoints']) == ['W1', 'W2', 'W3', 'W4'] and all(
        r['state'] in ('甲', '乙', '丙', '丁', '戊') and finite_band(r['two_seed_average']) and
        all(finite_band(e) for e in r['per_seed_descriptive'].values()) and sorted(r['per_seed_descriptive']) == sorted(str(s) for s in SEEDS)
        for r in s1['endpoints'].values())
    ok['summary_pairs'] = sorted(s1['descriptive_pairs']) == PAIRS and s1['descriptive_pairs']['N6-1se〔%s〕-N6(F0)' % FLAG].get('flag') == FLAG
    ok['summary_increments'] = len(s1['descriptive_increments']) == 16 and s1['descriptive_increments']['N6-1se〔%s〕-C-eval' % FLAG].get('flag') == FLAG
    ok['summary_finite'] = s1['all_points_and_bands_finite'] is True
    bad = []
    for dp, _, fs in os.walk(root):
        for f in fs:
            if f.endswith('.json'):
                bad += ['%s%s' % (os.path.relpath(os.path.join(dp, f), root), b) for b in flag_scan(rd(os.path.join(dp, f)))]
                ok['outer_' + os.path.relpath(os.path.join(dp, f), root)] = list(rd(os.path.join(dp, f))) == [TAG]
            ok['name_tag_' + f] = TAG in f
    out['flag_violations'] = bad
    ok['flag_scan'] = not bad
    ri = rd(os.path.join(root, '%s_RUNINFO.json' % TAG))[TAG]
    out['runinfo'] = {k: ri[k] for k in ('started', 'finished', 'wall_seconds', 'numpy', 'env_threads')}
    out['seed_stats'] = {nm: ri[nm]['seed_stats'] for nm in NAMES}
    out['attempt_seconds'] = {nm: ri[nm]['seconds'] for nm in NAMES}
    out['checks'] = {k: bool(v) for k, v in ok.items()}
    out['failed'] = sorted(k for k, v in ok.items() if not v)
    out['n_checks'] = len(ok)
    out['passed'] = bool(ok) and all(ok.values())
    print(json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False))
    return 0 if out['passed'] else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
