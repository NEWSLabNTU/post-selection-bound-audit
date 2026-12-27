"""Build the stop report from template.md; every claim is checked here first. Usage: make_delivery.py <243 ssh_log folder name> <out .md (new)>"""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parent; T5 = CP.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'; R = B + 'n0_entry\\records\\'; CT = B + 'cl1148_ctrain\\'; L = 'T5\\cl131_post_seed2_tools\\phase_b\\ssh_log\\'; N = B + 'cl1167_stop01\\NUMBERS_01.txt'; J = CT + r'outputs\TEST_WAIT_FULL_04.txt'
P = lambda rel: T5 / rel[3:].replace('\\', '/')
def out(tag, rel, rx, n=1):
    rx = rx.strip(); assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, P(rel).read_text(encoding='utf-8', errors='replace'), re.M)); assert got == n, (tag, got)
    return f'{tag} | output | {rel} | regex {rx} | exactly {n}'
def line(tag, rel, k, text):
    got = P(rel).read_text(encoding='utf-8', errors='replace').split('\n')[k - 1]; assert text in got and '"' not in text, (tag, got)
    return f'{tag} | line | {rel} | {k} | contains "{text}"'
digest = lambda rel: hashlib.sha256(P(rel).read_bytes()).hexdigest(); sha = lambda tag, rel: f'{tag} | sha | {rel} | {digest(rel)}'
row = lambda rel, text: next(i for i, x in enumerate(P(rel).read_text(encoding='utf-8').split('\n'), 1) if text in x)
W, S, F, G = R + 'cl1148_wait_start_01', R + 'cl1148_startcheck_read_01', R + 'cl1148_ref_05', R + 'cl1148_progress_01'
c = [sha('C01', r'T5\cl1167_approval_118_ctrain_full_waiter_by_sha\APPROVAL_CL1167_118_CTRAIN_FULL_BY_SHA_AND_243_NDPNET_REPEAT.md'), sha('C02', B + r'cl1167_delivery\DELIVERY_CL1167_118_NEXT_CTRAIN_243_20261214.md'),
     out('C10', R + 'cl1148_resumed_full_03', r'^2026-12-14T12:09:09\+08:00 WAIT_START resume '), out('C11', S, r'^START_CHECK densetnt \d+ PASS records 66 same_choice 66 within_1cm 6[56]$', 3), out('C12', G, r'^densetnt \d+ roots 60 of 100$', 3),
     out('C13', W, r'^2026-12-14T12:14:04\+08:00 STEP_EXIT start_check_ndpnet 1 '), out('C14', S, r'^START_CHECK ndpnet \d+ FAIL ', 3), out('C15', G, r'^1, GPU-911e7491-9515-5b40-860a-2a3e24c60be8, 24 MiB, 0 %$'), out('C16', N, r'^NDPNET .* together 72$'),
     out('C20', R + 'cl1148_diag_07', r'^records where a search meets its cap 14 \[6, 11, 14, 29, 30, 32, 35, 36, 45, 48, 50, 55, 57, 59\]$'), out('C21', R + 'cl1148_diag_07', r'^records where card and CPU differ by more than 1e-4 m 14 \[6, 11, 14, 29, 30, 32, 35, 36, 45, 48, 50, 55, 57, 59\]$'),
     out('C22', F, r'^SEARCH NDPNet_map_encoder.py:143 calls 198 calls over the cap 42 most points within reach 653 cap 300$'), out('C23', R + 'cl1148_diag_07', r'^CPU with the first ones in index order against the card \d+ largest difference m [48]\.\d+e-05 over 1e-4 0 over 1e-2 0 same first choice 66 of 66 ', 3), out('C24', N, r'^SHARE records_at_cap 14 of 66 percent 21\.2$'),
     out('C25', F, r'^START_CHECK ndpnet \d+ PASS records 66 same_choice 66 within_1cm 66$', 3), out('C26', F, r'^START_CHECK ndpnet \d+ FAIL records 66 same_choice 6[356] within_1cm 5[678]$', 3), out('C27', F, r'^START_CHECK ndpnet \d+ FAIL records 66 same_choice \d+ within_1cm 0$', 3),
     out('C28', J, r'^PASS \w+', 28), out('C29', J, r'^RESULT PASS cases failed 0$'), line('C31', CT + r'code\start_check.py', row(CT + r'code\start_check.py', 'same >= 64 and near >= 63'), 'n == 66 and same >= 64 and near >= 63'),
     line('C35', CT + r'code_07\full_job.sh', row(CT + r'code_07\full_job.sh', 'TRIAL=trial_05'), '= ndpnet ] && TRIAL=trial_05'), out('C36', CT + r'scripts\arm118_full_04.sh', r'REFUSED: ', 3), out('C40', L + sys.argv[1] + r'\stdout.txt', r'^2026-12-14T12:06:11\+08:00 RUN_END a_20261006_p1_t1 rc=0 N0_RESULT ..S0_0.: ..rows.: 5858, ')]
files = dict(C30=CT + r'code_07\full_job.sh', C32=CT + r'scripts\arm118_full_04.sh', C33=CT + r'code_07\cpu_reference.py', C34=F)
c += [sha(k, v) for k, v in files.items()] + ['N01 | nocode | 本会话这次的动作和状态；如实列出', 'N02 | nocode | 由上面几行实测和作业条件推出的判断、建议和估计']
tail = '```access\nREAD   | pc  | ' + B[:-1] + '\nREAD   | pc  | T5\\cl1167_approval_118_ctrain_full_waiter_by_sha\nWRITE  | pc  | ' + B + '*\nWRITE  | pc  | ' + L + '*\nWRITE  | 118 | /home/thsxw/cl1148_ctrain\nWRITE  | 118 | /mnt/renegade/thsxw/cl1148_ctrain\n```\n\n```claims\n' + '\n'.join(c) + '\n```\n'
body = (H / 'template.md').read_bytes().decode(); assert '\r' not in body and body.count('@@TAIL@@') == 1
for k, v in files.items(): body = body.replace(f'@{k}@', digest(v))
assert not re.search(r'@C\d\d@', body)
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used
body = body.replace('@@TAIL@@', tail)
Path(sys.argv[2]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
