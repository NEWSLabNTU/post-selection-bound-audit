"""Digest list of the delivery, and the delivery's numbers against the result files."""
import hashlib, json, os, re, sys
D = 'DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md'
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
t = open(D, encoding='utf-8').read()
files = [D, 'deploy_womd_v4.tar', 'preflight/preflight_real.py', 'STOP_CL1020_29_01.md']
for b in ('results/v4', 'results/v4_code_check', 'results/preflight_v4_a'):
    files += sorted(os.path.join(r, f).replace('\\', '/') for r, _, fs in os.walk(b) for f in fs)
have = {sha(f): f for f in files}
bad = []
known = {'6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588'}
real = json.load(open('results/v4/cfg_v4/config_real.json'))
known |= {v['checkpoint_sha256'] for v in real['child']['seeds'].values()}
for h in set(re.findall(r'\b[0-9a-f]{64}\b', t)):
    if h not in have and h not in known: bad.append(h)
print('digests in text', len(set(re.findall(r'\b[0-9a-f]{64}\b', t))), 'unknown', bad)
J = lambda p: json.load(open('results/v4/' + p, encoding='utf-8'))
F = J('free_v4/FREE.json')
for s, v in F['seeds'].items(): assert (v['actions'], v['scenes_bitwise'], v['max_abs_xy_m'], v['top1_changes'], v['random_combinations'], v['pass']) == (2427836, 5858, 0.0, 0, 14916, True)
B = J('BATCH_EFFECT_v4.json')
def row(nm, v):
    r = '| %s | %s | %.4f | %.4f | %s | %d |' % (nm, format(v['n'], ','), v['median_mm'], v['p99_mm'], '%.4f', v['top1_mode_changes'])
    a = r % v['max_mm']; b = a.replace('%.4f |' % v['max_mm'], '**%.4f** |' % v['max_mm'])
    print(a in t or b in t, a)
row('全部，三颗合并', B['pooled']['all_combinations'])
for s in B['seeds']: row('全部，%s' % s, B['seeds'][s]['effect']['all_combinations'])
for k in '235': row('S_%s（出手的）' % k, B['pooled']['S_' + k])
row('S_k，不看门槛，三个 k 合并', B['pooled']['S_all'])
print('largest family', max((v['max_mm'], k) for k, v in B['pooled'].items()), [(s, v['effect']['DEL_rand_5']['max_mm'], v['scenes_with_combinations'], v['v3_layout_max_mm']) for s, v in B['seeds'].items()], B['pooled']['all_combinations']['max_mm'] / B['delta_W_mm_registered'])
for k in ('slot', 'candidate', 'scene'):
    m = J('free_v4_mustfail/MUSTFAIL_20261008_miswire_%s.json' % k); print(k, m['scenes_over_tol'], m['scenes'], m['check_stops'])
m, d = J('rehearsal_v4/full/root/RESULTS_MAIN.json')['timing']['main'], J('rehearsal_v4/full/root/RESULTS_DESCRIPTIVE.json')['timing']['descriptive']
n = m['forwards'] + d['forwards']; print('forwards', n, 'seconds', m['seconds'] + d['seconds'], 'h at 591', n / 591 / 3600, 'h at 319', n / 319 / 3600, 'cpu h', n / (6509 / 267.1) / 3600, 'main min', m['forwards'] / (6509 / 267.1) / 60)
x = J('rehearsal_v4_child_b/child_crashes_once/root/RESULTS_MAIN.json')['timing']['main']['seconds'] + J('rehearsal_v4_child_b/child_crashes_once/root/RESULTS_DESCRIPTIVE.json')['timing']['descriptive']['seconds']; print('child_b seconds', x)
print('FFFD', '�' in t)
out = ''.join('%s  %s\n' % (sha(f), f) for f in files)
if len(sys.argv) > 1 and not bad:
    open(sys.argv[1], 'x', encoding='utf-8', newline='\n').write(out); print('written', sha(sys.argv[1]))
print('delivery sha', sha(D))
