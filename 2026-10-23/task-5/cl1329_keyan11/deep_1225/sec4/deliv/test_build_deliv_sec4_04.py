"""Local test of build_deliv_sec4_04.py (v04: no full digest outside the claims block; v03: digest lines get line claims; the DenseTNT fold-check line is in the read) on synthetic lines in the program's output format (research 11, 2026-12-25;
own tool test, PC only).  Writes into a NEW folder <out> under this folder.  Checks: the build succeeds, no placeholder
is left, every generated output claim's regex matches exactly one line of the synthetic read, a DenseTNT line stops it.
usage: python -I -B test_build_deliv_sec4_01.py <new folder name>"""
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(HERE, sys.argv[1])
os.makedirs(out)
spec = importlib.util.spec_from_file_location('b', os.path.join(HERE, 'build_deliv_sec4_04.py'))
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)
C, SEEDS = b.CELLS, b.SEEDS
L = ['PROGRAM deep_sec4_01.py x', 'SELFTEST 10/10 PASS', 'PROBE refused /home/thsxw/womd_recv_v1/densetnt/__probe__',
     'LOADED DenseTNT seconds 1.0', 'FOLD womd-fold-v1 counts=[1158, 1261, 1121, 1154, 1164]']
for c in C:
    L.append('FOLD_CELL %s source=record_column equal_to_womd_fold_v1_by_seed=yes,yes,yes' % c)
L += ['FOLD_CELL DenseTNT source=record_column equal_to_womd_fold_v1_by_seed=yes,yes,yes', 'MATRIX rows=20000 sha256=' + 'ab' * 32 + ' equal_to_ndpnet_records=yes', 'COMMON n=3247']
for c in C:
    L.append('S0_CELL %s gates=111 n=5858 own=3247 common=3247 ' % c)
    for sd in SEEDS:
        for arm in ('S', 'N6'):
            L.append('S1_PROP %s %s %s over_tol=0 max_abs_mm=1.1e-12 tol_mm=0.001 mustfail=DETECTED' % (c, sd, arm))
        if c == 'Wayformer':
            L.append('S1_WFCOLS %s %s arms_N6_vs_duals_W4_max=0.0 arms_S_vs_duals_W1_max=0.0' % (c, sd))
        else:
            L.append('S2_CHECK %s %s sel_over_H=0 sel_plus_B_over_H=17' % (c, sd))
L.append('DRAWS columns=90 seconds=12.0')
for c in C:
    for s in ('own', 'common'):
        L.append('S1_H %s %s n=3247 H=123.456 A95=120.001,126.999' % (c, s))
        L.append('S1_B %s %s B=-1.25 A95=-2.5,0.5' % (c, s))
        for a in b.ARMS:
            L.append('S1_ARM %s %s %s gain=10.5 A95=9.0,12.0 ratio_to_H=0.0851 ratio_A95=0.07,0.1' % (c, s, a))
        if c == 'Wayformer':
            L.append('S2_SEL %s %s NA record_holds_no_S_choice' % (c, s))
        else:
            L.append('S2_SEL %s %s gain=50.0 A95=45.0,55.0 ratio_to_H=0.4 ratio_A95=0.35,0.45' % (c, s))
        L.append('S3_OOF %s %s S_minus_oof=3.0 A95=1.0,5.0 in_fold=2.0 in_fold_not_larger=yes arms=N6|F0,N6|F0,M1,N6|F0,'
                 'N6-1se in_fold_arms=N6|F0,N6|F0,M1,N6|F0,N6-1se' % (c, s))
    for sd in SEEDS:
        for arm in ('S', 'N6'):
            L.append('S5_RATE %s %s %s exact_kind=flag exact=100 lower=99 repl=3247 exact_rate=0.0308 lower_rate=0.0305 '
                     'gap=1 lower_outside_repl=0 aggregate=NA' % (c, sd, arm))
for c in C:
    L.append('S4_MENU %s seeds_used=3 windows=3247 windows_with_repeated_keys=0' % c)
for a in C:
    for c2 in C:
        if a != c2:
            L.append('S4_PAIR %s %s windows=3247 A_keys=1000 A_keys_in_B_menu=900 A_winner_none=10 A_winner_in_B_menu=3000 '
                     'both_winners=3000 same_winner=1500 same_share=0.5 retained=0.6' % (a, c2))
L += ['S4_COMMON NDPNet_AutoBot_Wayformer windows=3247 common_sum=1000.0 separate_sum=2000.0 ratio=0.5 '
      'common_over_separate_windows=0 no_shared_key_windows=3', 'CROSS seconds 5.0',
      'DT_FILE sec4_densetnt.txt bytes 100 sha256 ' + 'cd' * 32, 'DONE seconds 100.0',
      'OPEN_CHECK opened=40 truth_word_paths=0 stream_paths=0']
rd = os.path.join(out, 'read.txt')
with open(rd, 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(L) + '\n')
draft = os.path.join(out, 'draft.md')
with open(draft, 'w', encoding='utf-8', newline='\n') as f:
    f.write('写于 {{NOW}}\n{{T_ITEM1}}\n{{T_ITEM2}}\n{{T_ITEM3}}\n{{T_ITEM4}}\n{{T_ITEM5}}\n{{T_CHECKS}}\n```claims\n{{CLAIMS}}\n```\n')
base = os.path.join(out, 'base.txt')
with open(base, 'w', encoding='utf-8') as f:
    f.write('N01 | nocode | x\n')
o = os.path.join(out, 'built.md')
b.main([draft, rd, base, o, '200'])
text = open(o, encoding='utf-8').read()
ok = '{{T_' not in text and '{{CLAIMS}}' not in text and '{{NOW}}' in text
bad = 0
n = 0
for line in text.splitlines():
    m = re.match(r'^C\d+ \| output \| \S+ \| regex (.*) \| exactly 1$', line)
    if m:
        n += 1
        rx = re.compile(m.group(1))
        bad += int(sum(1 for x in L if rx.search(x)) != 1)
print('CLAIMS', n, 'regex_not_once', bad)
# v03: the two digest lines get line claims; each must name the line number that holds that exact text
nl = 0
badl = 0
for line in text.splitlines():
    m = re.match(r'^C\d+ \| line \| \S+ \| (\d+) \| contains "(.*)"$', line)
    if m:
        nl += 1
        badl += int(L[int(m.group(1)) - 1] != m.group(2) or not re.search(r'[0-9a-f]{64}', m.group(2)))
print('LINE_CLAIMS', nl, 'wrong', badl)
ok = ok and nl == 2 and badl == 0
# v04: outside the claims block no full 64-hex digest is shown; the two shortened forms are shown
body = text.split('```claims')[0]
full = len(re.findall(r'[0-9a-f]{64}', body))
short = body.count('sha256=abababab…') + body.count('sha256 cdcdcdcd…')
print('BODY_FULL_DIGESTS', full, 'SHORT', short)
ok = ok and full == 0 and short == 2
L2 = L + ['S1_H DenseTNT own n=1 H=1 A95=0,1']
with open(rd, 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(L2) + '\n')
try:
    b.main([draft, rd, base, os.path.join(out, 'built2.md'), '200'])
    stopped = False
except SystemExit as e:
    stopped = str(e).startswith('STOP a DenseTNT line')
print('DT_STOP', stopped)
print('ALL', 'PASS' if ok and bad == 0 and n > 0 and stopped else 'FAIL')
