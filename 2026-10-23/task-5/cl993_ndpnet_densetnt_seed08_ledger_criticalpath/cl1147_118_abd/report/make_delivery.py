"""Build the CL1147 result report from template.md; every claim is checked here before it is written. Usage: python -B make_delivery.py <out .md (new)>"""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parents[1]; T5 = CP.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'
P = lambda rel: T5 / rel[3:].replace('\\', '/')
def out(tag, rel, rx, n=1):
    assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, P(rel).read_text(encoding='utf-8', errors='replace'), re.M)); assert got == n, (tag, got)
    return f'{tag} | output | {rel} | regex {rx} | exactly {n}'
sha = lambda tag, rel: f'{tag} | sha | {rel} | {hashlib.sha256(P(rel).read_bytes()).hexdigest()}'
I = B + 'cl1147_118_abd\\'; R = B + 'n0_entry\\records\\'; F = R + 'cl1147_fetch_01'; T = R + 'cl1147_timing_01'; N = I + r'outputs\NUMBERS_ABD_01.txt'
A = lambda tag, s, w, m, sc, med: out(tag, N, rf'^A {s} rows 5858 bitwise_equal 0 first_choice_differs 0 windows_over_1e-5 {w} windows_over_1e-3 0 max_xy_m {m} max_score {sc} median_m {med} p99_m 1\.14e-05 script_case GAP ')
exact = {20261006: ('2.160998', 2.161), 20261007: ('2.288741', 2.289), 20261008: ('2.606748', 2.607)}   # the report rounds the largest differences outward
txt = P(F).read_text(encoding='utf-8')
for s, (d, r) in exact.items():
    v = float(re.search(rf'^A {s} exit 0 .*"max_abs_xy_m": ([\d.e-]+),', txt, re.M).group(1)); assert f'{v * 1e5:.8f}'.startswith(d) and r - 1e-3 < v * 1e5 <= r, s
D = r'T5\cl1161_approval_118_abd_waiter_by_sha\APPROVAL'
appr = [p for p in (T5 / 'cl1161_approval_118_abd_waiter_by_sha').glob('*.md') if hashlib.sha256(p.read_bytes()).hexdigest() == '46ff11a02d863db0262d798c8062716543e03b99ac0f5cb88f326e031213e4b8']; assert len(appr) == 1
disp = [p for p in (T5 / 'cl1147_dispatch_118_next_ndpnet_repeat_forward').glob('DISPATCH*.md')]; assert len(disp) == 1, disp
rel = lambda p: 'T5\\' + str(p.relative_to(T5)).replace('/', '\\')
c = [sha('C01', rel(disp[0])), sha('C02', rel(appr[0])), sha('C03', F), sha('C04', T), out('C05', N, r'^RUNS 19 with exit 0 19 . comparisons with exit 0 3$'), out('C06', F, r'^ITEM [ABD] DONE rc=0$', 6),
     out('C07', F, r'^2026-12-14T06:55:53\+08:00 ALL_END lanes gpu1 rc=0 gpu0 rc=0 summary rc=0; '), out('C08', F, r'^[01], GPU-\S+, \d\d MiB, 0 %$', 2),
     A('C10', 20261006, 99, r'2\.16e-05', r'9\.72e-06', r'1\.68e-06'), A('C11', 20261007, 98, r'2\.29e-05', r'5\.63e-06', r'1\.71e-06'), A('C12', 20261008, 94, r'2\.61e-05', r'5\.51e-06', r'1\.64e-06'),
     out('C13', N, r'^B V rows 56287 bitwise_equal 0 first_choice_differs 0 rows_over_1e-5 685 rows_over_1e-3 0 max_xy_m 1\.91e-05$'), out('C14', N, r'^B R rows 53723 bitwise_equal 0 first_choice_differs 0 rows_over_1e-5 382 rows_over_1e-3 0 max_xy_m 1\.91e-05$'),
     out('C15', F, r'^a_smoke exit 0 windows 2 V .*max_abs_xy_m.: 2\.7270376222077175e-05, ', 2), out('C20', N, r'^D 2 processes per_s 132\.47 each 66\.23 ratio 1\.538 util 68\.1 mem_MiB 1433 '), out('C21', N, r'^D 3 processes per_s 77\.21 each 25\.74 ratio 0\.896 util 98\.2 mem_MiB 2120 '),
     out('C22', N, r'^D [123] processes .* rows equal to 12-11 \[53723\]$', 3), out('C23', N, r'^D 1 processes per_s 86\.13 each 86\.13 ratio 1 util 33\.6 mem_MiB 745 '), out('C24', N, r'^D_SAMPLES 3 .* load_max 4\.25 most processes on the card 3$'), out('C25', R + 'cl1147_read118_02.txt', r' NPROC 1 ALL 48 ENV_OMP 1 '),
     out('C30', N, r'^WALL minutes A 70\.2 B 85\.1 D 59\.1 '), out('C31', N, r'^A_TIME per window: input preparation ms 83\.9 forward ms 34\.8$'), out('C32', F, r'^BYTES_WRITTEN 1799484783$', 2), out('C33', F, r'^NOW \S+ FREE 35653750784$'),
     out('C34', F, r'^AUDIT [ad]_smoke writes outside \[\] reads outside \[\] ', 4), out('C35', F, r'^FILES_CHANGED_IN_READ_ONLY_FOLDERS_SINCE_START 0 \[\]$', 2), out('C36', N, r'^CTRAIN_NDPNET estimate minutes 67 '),
     sha('C40', B + r'cl1148_ctrain\DELIVERY_CL1148_CTRAIN_DESIGN_20261214.md'), 'N01 | nocode | 本会话这次的动作和状态；如实列出', 'N02 | nocode | 由上面几行实测推出的判断、建议和估计']
tail = '```access\nREAD   | pc  | T5\\cl1147_dispatch_118_next_ndpnet_repeat_forward\nREAD   | pc  | T5\\cl1161_approval_118_abd_waiter_by_sha\nREAD   | pc  | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\nWRITE  | pc  | ' + I + '*\nWRITE  | pc  | ' + R + '*\nWRITE  | 118 | /home/thsxw/cl1147_118_abd\n```\n\n```claims\n' + '\n'.join(c) + '\n```\n'
body = (H / 'template.md').read_bytes().decode(); assert '\r' not in body and body.count('@@TAIL@@') == 1
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used
body = body.replace('@@TAIL@@', tail)
Path(sys.argv[1]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
