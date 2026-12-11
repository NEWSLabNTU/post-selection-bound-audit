"""CL739 supplement 07 own check: summarize the r3 rehearsal fetch (synthetic gains, real object IDs)."""
import glob, json, os, re, sys
root, code = sys.argv[1], sys.argv[2]
sys.path.insert(0, code)
from cl162 import driver_planted as DR
R = os.path.join(root, 'runs', 'chain_r3')
lines = open(os.path.join(R, 'driver', 'progress.log'), encoding='utf-8').read().splitlines()
print('progress lines=%d format_violations=%d decimals=%d supp07_mentions=%d' % (len(lines), sum(1 for l in lines if not DR.PROGRESS_RE.match(l)),
      sum(1 for l in lines if re.search(r'\d+\.\d+', l.split(' ', 1)[1])), sum(1 for l in lines if 'supp07' in l)))
for f in ('driver_r3.stdout', 'driver_r3.stderr'):
    t = open(os.path.join(root, 'logs', f), encoding='utf-8', errors='replace').read()
    print(f, 'bytes', len(t), 'supp07_mentions', t.count('supp07'))
st = sorted(glob.glob(os.path.join(R, 'groups', '*', 'STATUS.json')))
gs = [json.load(open(p, encoding='utf-8')) for p in st]
print('groups=%d family2_groups=%d outcomes=%s' % (len(gs), sum(1 for s in gs if s['gid'].startswith('F2')), sorted({s['outcome'] for s in gs})))
sel = json.load(open(os.path.join(R, 'driver', 'selection_record.json'), encoding='utf-8'))
print('identity', sel['identity'], 'B', sel['B_decision']['B'], 'L1', sel['L1'], 'feasible', sel['feasible'], 'stage3', sel['stage3_plan'], 'followup_run', sel['followup']['run'])
ro = json.load(open(os.path.join(R, 'readout', 'readout.json'), encoding='utf-8'))
print('classes', ro['statement_class'], 'neg_failed', ro['negative_control']['failed'], 'family2', {k: v.get('run') for k, v in ro['item6_family2'].items()})
s0 = json.load(open(os.path.join(R, 'stage0', 'stage0.json'), encoding='utf-8'))
print('stage0 source', s0['object_ids_source'], 'conclusion', s0['retention']['conclusion']['P_del'], s0['retention']['conclusion']['G_direct'], 'kappa', s0['retention']['rule']['slot']['kappa'], s0['retention']['rule']['cand']['kappa'])
def s7(path):
    d = json.load(open(path, encoding='utf-8'))
    return d
def tim(tj):
    t = json.load(open(tj, encoding='utf-8'))['timing']
    m = {x['step']: x for x in t}
    a = m.get('report written'); b = [x for x in t if x['step'].startswith('supp07')]
    return (round(b[0]['elapsed_s'] - a['elapsed_s'], 1), b[0]['maxrss_kB'], a['maxrss_kB']) if a and b else None
for g in ('F1_d00_G_direct_main_k00', 'F1_d00_P_del_del_k00'):
    out = os.path.join(R, 'groups', g, 'try01', 'out')
    d = s7(os.path.join(out, 'supp07_readings.json'))
    print('chain', g, 'status', d['status'], 'M', d['M'], 'levels', sorted(d['levels']), 'alignment', {k: v.get('status') for k, v in d['alignment'].items()},
          'supp07_s/maxrss_after/before', tim(os.path.join(R, 'groups', g, 'try01', 'timing.json')))
    for k, v in d['levels'].items():
        print('   ', k, 'pairs', v['units']['pairs'], 'dropped wp/rec/day', v['units']['window_pairs_dropped'], v['units']['recordings_dropped'], v['units']['vehicle_days_dropped'],
              'nested g/h', v['nested']['reference']['g'], v['nested']['reference']['h'], 'pair_eq g', v['pair_equal']['reference']['g'],
              'reg19', len(v['nested']['registered_draws_T']), 'gap_median', v['gaps_s']['median'])
for name in ('s07_r3_persist_G', 's07_r3_persist_P', 's07_r3_cF_G', 's07_r3_cF_P'):
    d = s7(os.path.join(root, 'runs', name, 'supp07_readings.json'))
    lv = {k: (v['nested']['reference']['g'], v['pair_equal']['reference']['g']) for k, v in d['levels'].items()}
    al = {k: (v.get('status'), round(v.get('k_bar', float('nan')), 3), round(v.get('k_minus_F', float('nan')), 3) if 'k_minus_F' in v else None, v['reference']['g']) for k, v in d['alignment'].items()}
    print(name, d['status'], 'covariance g (nested, pair_eq):', lv, 'alignment (status, k_bar, k_-F, g):', al, 'supp07_s', tim(os.path.join(root, 'logs', name + '.timing.json')))
for name in ('s07_r2_G', 's07_r2_P'):
    print(name, 'has supp07 file:', os.path.isfile(os.path.join(root, 'runs', name, 'supp07_readings.json')))
