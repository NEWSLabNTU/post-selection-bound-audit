"""CL739 own check: summarize the fetched rehearsal (synthetic gains): progress-line format, group outcomes and tries,
identity check, B decision, L1 / stage-3 plan, follow-up decision, readout classes, full-config timing."""
import glob, json, os, re, sys
root = sys.argv[1]; code = sys.argv[2]
sys.path.insert(0, code)
from cl162 import driver_planted as DR
R = os.path.join(root, 'runs', 'chain')
lines = open(os.path.join(R, 'driver', 'progress.log'), encoding='utf-8').read().splitlines()
bad = [l for l in lines if not DR.PROGRESS_RE.match(l)]
num = [l for l in lines if re.search(r'\d+\.\d+', l.split(' ', 1)[1])]
print('progress lines=%d format_violations=%d lines_with_decimal_numbers=%d' % (len(lines), len(bad), len(num)))
print('events:', sorted({l.split(' ')[1] for l in lines}))
st = [json.load(open(p, encoding='utf-8')) for p in sorted(glob.glob(os.path.join(R, 'groups', '*', 'STATUS.json')))]
print('groups=%d' % len(st))
for s in st:
    print('  %-28s outcome=%-15s tries=%s' % (s['gid'], s.get('outcome'), [(t['try'], t.get('outcome'), t.get('inject')) for t in s['tries']]))
sel = json.load(open(os.path.join(R, 'driver', 'selection_record.json'), encoding='utf-8'))
print('identity', sel['identity']); print('B_decision', {k: sel['B_decision'][k] for k in ('E1_hours', 'stage1_groups', 'stage1_nominal_s', 'upper_nominal_s', 'extrapolated_hours', 'B')})
print('L1', sel['L1']); print('M', sel['M']); print('stage3_plan', sel['stage3_plan']); print('feasible', sel['feasible'])
print('followup', {k: sel['followup'][k] for k in ('run', 'plan')}, 'trigger', sel['followup']['trigger'])
ic = json.load(open(os.path.join(R, 'identity_check.json'), encoding='utf-8'))
print('identity rows', [(r['policy'], r['system'], r['actions'], r['selection_nested'], r.get('oof_actions_sha256')) for r in ic['rows']])
ro = json.load(open(os.path.join(R, 'readout', 'readout.json'), encoding='utf-8'))
print('classes', ro['statement_class'])
for k, lad in ro['item1_ladders'].items():
    print('  ladder', k, 'grid', lad['tested_grid'], 'recovered_draw1', lad['recovered_draw1'], 'L1', lad['L1'], 'monotone', lad['monotone'],
          'boundary_consistent', lad.get('boundary_consistent'), 'L*', lad.get('L_star'), 'incomplete', lad['fit_incomplete'])
nc = ro['negative_control']; print('negative control failed', nc['failed'], 'clauses', nc['fail_clause_U_and_V'], nc['fail_clause_V_above_zero_max'])
print('family2 check', {k: (v.get('run'), v.get('capture_agrees'), v.get('full_recovery_agrees')) for k, v in ro['item6_family2'].items()})
for f in ('full_G_main_k08', 'full_P_del_k04'):
    t = open(os.path.join(root, 'logs', f + '.time'), encoding='utf-8').read()
    el = re.search(r'Elapsed \(wall clock\) time.*: (\S+)', t).group(1); rss = re.search(r'Maximum resident set size \(kbytes\): (\d+)', t).group(1)
    tj = json.load(open(os.path.join(root, 'logs', f + '.timing.json'), encoding='utf-8'))
    cuda = max((x.get('cuda_max_allocated_bytes', 0) for x in tj['timing']), default=0)
    done = json.load(open(os.path.join(root, 'runs', f, 'DONE.json'), encoding='utf-8'))
    print('full', f, 'wall', el, 'maxrss_kB', rss, 'cuda_max_alloc_B', cuda, 'fits', tj['fits'], 'failures', len(tj['failures']), 'DONE', done)
