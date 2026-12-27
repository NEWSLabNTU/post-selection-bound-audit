"""Label-free description from the fetched SUMMARY.json.  usage: read_summary.py P1_END.txt OUT_JSON"""
import hashlib, json, sys
t = open(sys.argv[1], encoding='utf-8').read()
b = t.split('=== SUMMARY\n')[1].split('=== MANIFEST\n')[0]
m = json.loads(t.split('=== MANIFEST\n')[1].split('\n\n[ssh_log]')[0])
assert hashlib.sha256(b.encode()).hexdigest() == m['files']['SUMMARY.json'], 'fetched summary is not the sealed one'
open(sys.argv[2], 'w', encoding='utf-8', newline='\n').write(b)
d = json.loads(b)
print('summary equals the sealed one; child failures', d['child_failures'], 'wall', d['wall_seconds'], 'all', d['all_checks_pass'])
for s, v in d['systems'].items():
    print(s, 'replaceable', v['replaceable_windows'], v['forward'])
    for k, x in v['S_k'].items():
        q, w = x['two_or_more_swaps'], x['output_distance_to_S_where_different_mm']
        f = lambda z: 'mean %.1f med %.1f p90 %.1f' % (z['mean'], z['median'], z['p90'])  # noqa: E731
        print('  k', k, 'acted', x['acted_windows'], 'swaps used', x['swaps_used'], 'differs from S', x['windows_output_differs_from_S'], '| dist to S', f(w), '| n', q['windows'], 'real', f(q['real_displacement_mm']), 'add', f(q['additive_displacement_mm']), 'diff', f(q['real_minus_additive_path_mm']))
