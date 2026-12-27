"""Build the CL1147 delivery from template.md; every claim is checked here before it is written. Usage: python -B make_delivery.py <out .md (new)>"""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parent; T5 = CP.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'
P = lambda rel: T5 / rel[3:].replace('\\', '/')
def out(tag, rel, rx, n=1):
    assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, P(rel).read_text(encoding='utf-8', errors='replace'), re.M)); assert got == n, (tag, got)
    return f'{tag} | output | {rel} | regex {rx} | exactly {n}'
def line(tag, rel, text):
    assert '|' not in text and '"' not in text, tag
    hit = [i for i, x in enumerate(P(rel).read_text(encoding='utf-8', errors='replace').splitlines(), 1) if text in x]; assert len(hit) == 1, (tag, hit)
    return f'{tag} | line | {rel} | {hit[0]} | contains "{text}"'
sha = lambda tag, rel: f'{tag} | sha | {rel} | {hashlib.sha256(P(rel).read_bytes()).hexdigest()}'
I = B + 'cl1147_118_abd\\'; R = B + 'n0_entry\\records\\'; K = I + r'outputs\NUMBERS_CL1147_01.txt'; T4 = R + 'cl1147_trial_04.txt'; T1 = R + 'cl1147_trial_01.txt'; D44 = B + r'cl1144_118_next\DELIVERY_CL1144_118_NEXT_20261214.md'
TS, TC, TP = (I + rf'outputs\TEST_{x}_06.txt' for x in ('SCRIPTS', 'CHECKERS', 'CHECK_PATHS')); D1 = r'T5\cl1147_dispatch_118_next_ndpnet_repeat_forward\DISPATCH_CL1147_118_NEXT_A_B_D.md'
c = [f'C01 | sha | {D1} | 03055663681a2079945a115bc9d9d0744fee99e978cd77b06729fc5e537f6aa2', sha('C02', K),
     line('C03', D44, '同一颗两遍全部逐位相同'), line('C04', D44, '都在 1e-5 m 以内'), line('C05', D44, '有窗超过 1e-3 m'),
     sha('C10', I + r'scripts\arm118_abd_04.sh'), out('C11', K, r'^A six passes forwards 35148 minutes_per_pass 7\.5 hours 0\.75$'),
     out('C12', K, r'^B forwards 168766 hours 1\.35$'), out('C13', K, r'^D forwards 322338 hours_if_no_gain_from_more_processes 1\.15 '), out('C14', K, r'^WRITES_GB ..A.: 0\.141, .B.: 0\.558, .D.: 1\.066, '),
     out('C15', K, r'^ZERO_JOB_END_ESTIMATE lanes ..2026-12-14T04:18\+08:00., .2026-12-14T04:23\+08:00..$'), out('C16', K, r' expected at the end of the zero job 37\.1 GB; above the line 32 GB by 5\.1 '),
     out('C20', R + 'cl1147_deploy_04.txt', r'^DIGESTS_OK 19 files$'),
     *(sha(f'C{n}', I + f) for n, f in ((21, r'code\waiter.sh'), (22, r'code\job.sh'), (23, r'code\compare_repeat.py'), (24, r'code\check_zero_arms_r2.py'), (25, r'code\check_n1zero.py'), (26, r'code\speed_d.py'), (27, r'code\summary.py'), (28, r'code\dryrun_abd.py'),
                                        (29, r'code\dryrun_dense.py'), (30, r'code\run_audited.py'), (31, r'code\n0_ledger_r4.py'), (32, r'code\expected.json'), (33, r'scripts\progress118_abd_04.sh'), (34, r'scripts\yield118_abd_04.sh'), (35, 'ACCEPTANCE_PLAN_CL1147.md'))),
     out('C36', I + 'PLAN_DIGESTS_CL1147_03.txt', r'^2026-12-14T01:08:13\+08:00$'),
     out('C40', TC, r'^PASS ', 17), out('C41', TC, r'^RESULT PASS$'), out('C42', TS, r'^PASS N-2 no end marker: not started '), out('C43', TS, r'^PASS N-2 one byte below the space line: not started '), out('C44', TS, r'^PASS ', 26), out('C45', TS, r'^RESULT PASS cases failed 0$'),
     out('C46', TP, r'^PASS .* exit 1 expected 1 ', 11), out('C47', TP, r'^RESULT PASS$'), out('C48', T4, r'^AUDIT ..exit.: 0, .*.writes_outside.: .., .reads_outside.: ...$', 2), out('C49', TS, r'^PASS N-4 .* fails', 3),
     out('C50', T4, r'^START 2026-12-14T01:10:5\d\+08:00$'), out('C51', T4, r'^WOULD_NOT_START$'), out('C52', R + 'cl1147_procs_01.txt', r'^\d+ .*/home/thsxw/dense_n1zero118_20261213/code/n', 8),
     out('C53', T4, r'^PASS read-only inputs that differ, of 80 .*: observed .. expected ..$'), out('C54', T4, r'^PASS the same window, seed 06: entry r4 now equals the 12-11 CPU row of entry r1: observed True expected True$'),
     out('C55', T4, r'^PASS negative: weight 07 offered as seed 06: observed AssertionError expected AssertionError$'), out('C56', T4, r'^DENSE one window .* max xy difference m 3\.914105036528781e-06 first choice equal True '),
     out('C60', T4, r'^-rw------- 1 thsxw users 10496 2026-12-14 00:59:32\.\d+ \+0800 /tmp/layers\.attention_layer_AttentionLayer_propagate_itzw294s\.py$'), out('C61', T4, r'^files now: 32$'),
     'N01 | nocode | 本会话这次的动作、自修清单和各行的说明；如实列出', 'N02 | nocode | 由实测数或登记条文推出的判断和建议，不是测量结果', 'N03 | nocode | 没有做过或没有验到的事']
tail = '```access\nREAD   | pc  | T5\\cl1147_dispatch_118_next_ndpnet_repeat_forward\nREAD   | pc  | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\nWRITE  | pc  | ' + I + '*\nWRITE  | pc  | ' + R + '*\nWRITE  | 118 | /home/thsxw/cl1147_118_abd\n' \
       + ''.join(f'READ   | 118 | {x}\n' for x in ('/home/thsxw/dense_n1zero118_20261213', '/home/thsxw/dense_x118_20261211', '/home/thsxw/ndpnet_womd_prep_20261202', '/home/thsxw/ndpnet_densetnt_dense_linux_20261202', '/home/thsxw/ndp_hours118_20261211', '/home/thsxw/cl820', '/mnt/renegade/thsxw')) + '```\n\n```claims\n' + '\n'.join(sorted(c)) + '\n```'
body = (H / 'template.md').read_bytes().decode(); assert '\r' not in body and body.count('@@TAIL@@') == 1
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used
body = body.replace('@@TAIL@@', tail)
Path(sys.argv[1]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
