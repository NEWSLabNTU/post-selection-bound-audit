"""Build the delivery of the NDPNet 07 zero N1 package and of entry r8; every claim is checked here first. Usage: make_delivery.py <NN of the arm set> <record of the rehearsal> <out .md (new)>"""
import hashlib, json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parent; T5 = CP.parent; nn, reh, dest = sys.argv[1:4]
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'; R = B + r'n0_entry\records' + '\\'; F = B + 'ndp_n1zero118\\'; G = B + 'cl1192_r8_ndp\\'; SL = r'T5\cl131_post_seed2_tools\phase_b\ssh_log' + '\\'
D87 = r'T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md'; D92 = r'T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept\RULING_CL1192_DENSE118_ENTRY_R7_STORAGE_CTRAIN.md'; D93 = r'T5\cl1193_approval_118_dense_zero_n2_by_sha\APPROVAL_CL1193_118_DENSE_ZERO_N2_BY_SHA.md'
T, Q, W, J, NT = R + 'cl1187_ndp07_test_01', R + reh, F + r'outputs\test_ndp_job_01.txt', F + r'code\ndp_job.sh', F + r'outputs\NUMBERS_TIME_NDP_01.txt'; R1, R2 = R + 'cl1192_r8_test_01', R + 'cl1192_r8_test_02'; AB = B + r'cl1147_118_abd\outputs\NUMBERS_ABD_01.txt'
P = lambda rel: T5 / rel[3:].replace('\\', '/'); bad = []
def out(tag, rel, rx, n=1):
    rx = rx.strip(); assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, P(rel).read_text(encoding='utf-8', errors='replace'), re.M)); got == n or bad.append((tag, 'found', got, 'expected', n))
    return f'{tag} | output | {rel} | regex {rx} | exactly {n}'
def line(tag, rel, text):
    L = [i for i, x in enumerate(P(rel).read_text(encoding='utf-8').splitlines(), 1) if text in x]; len(L) == 1 and '"' not in text and '|' not in text or bad.append((tag, L)); return f'{tag} | line | {rel} | {L[0] if L else 0} | contains "{text}"'
digest = lambda rel: hashlib.sha256(P(rel).read_bytes()).hexdigest(); sha = lambda tag, rel: f'{tag} | sha | {rel} | {digest(rel)}'
X = json.loads((H / 'outputs/NUMBERS_TIME_NDP_01.json').read_text()); q = P(Q).read_text(encoding='utf-8', errors='replace'); done = int(re.search(r'^\S+ JOB_END lanes rc 9 9 shards done (\d+) of 48 ', q, re.M).group(1)); same = r'^COMPARE_R5_R8 SAME .*.N%s_%s.: \{.rows.: \d+, .rows_that_differ.: 0, .*.landed_that_differ.: 0'
c = [sha('C01', D87), sha('C02', D92), sha('C03', D93), *(sha(t, F + f'scripts\\{n}118_ndp07_{nn}.sh') for t, n in (('C10', 'arm'), ('C11', 'again'), ('C12', 'yield'), ('C13', 'progress'))),
     out('C20', T, r'^TEST_NDP PASS 0$'), out('C21', T, r'^PASS 2_memory_rows_against_the_run_on_the_disk \{.rows.: 31, .bitwise_equal.: 31, '), out('C22', T, r'^PASS 8_frame_1_moved_2e-3_counts_in_all_three \(0, 1, 1, 1\)$'), out('C23', T, r'^PASS 8b_frame_31_moved_2e-3_counts_over_60_frames_only \(0, 1, 0, 0\)$'), out('C24', T, r'^PASS 1[3456]_(?:read_back_unequal|no_drive_in_time|no_room_on_the_disk|no_room_and_the_drive)', 4),
     out('C25', W, r'^RESULT PASS cases failed 0$'), out('C26', W, r'^PASS ', 42), out('C27', T, r'^PASS 17_total \(0, 2996460, '), out('C30', Q, r'^PC_END .* EXIT 0$'), out('C31', Q, r'^lists/s21\.txt: FAILED$'), out('C32', Q, r'^REFUSED: session ndp07_reh exists$'), out('C33', Q, X['rx_gives'], X['n_gives']), out('C34', Q, X['rx_goes'], X['n_goes']), out('C35', Q, rf'^\S+ JOB_END lanes rc 9 9 shards done {done} of 48 ', len(re.findall(r'^\S+ JOB_END lanes rc 9 9 ', q, re.M))), out('C36', Q, r'^REFUSED: YIELD exists$'), out('C37', Q, r'^\S+ JOB_END lanes rc 0 0 shards done 48 of 48 seeds read again 1 of 1 ', len(re.findall(r'^\S+ JOB_END lanes rc 0 0 shards done 48 of 48 ', q, re.M))),
     out('C40', NT, r'^PROCESSES chosen %d ' % X['procs']), out('C41', NT, r'^HOURS '), out('C42', AB, r'^A 20261007 rows 5858 '), out('C43', AB, r'^A 2026100[678] rows 5858 bitwise_equal 0 ', 3), out('C44', SL + r'7830_10.4.42.243\stdout.txt', r'^COMPARE_R4_R5 SAME .*N1_0.: 62, .*.bad.: \[\]'),
     sha('C50', J), line('C51', J, 'n2_over() { [ -e'), line('C52', J, 'wanted() { [ -e'), line('C53', J, 'LIMIT=21600; NEED=4000'), line('C54', J, '&& rc=40; log'),
     *(sha(t, F + n) for t, n in (('C60', r'code\n0_ledger_r5.py'), ('C61', r'code\check_ndp.py'), ('C62', r'code\run_ndp.py'), ('C63', r'code\nas_store.py'), ('C64', r'code\total_ndp.py'), ('C65', 'ACCEPTANCE_PLAN_CL1187_NDP07_N1.md'), ('C66', f'PLAN_DIGESTS_ARM_{nn}.txt'), ('C67', rf'outputs\REHEARSAL_{reh[-2:]}_REPLACED.txt'))),
     sha('C70', G + r'code\n0_ledger_r8.py'), sha('C71', G + r'outputs\R8_DIFF.txt'), out('C72', R1, r'^PC_END .* EXIT 0$'), out('C73', R1, r'^COMPARE_R5_R8 SAME ', 3), out('C74', R2, r'^COMPARE_R5_R8 SAME .*.N1_0.1.: .*.N1b_0.1.: .*.bad.: \[\]'), out('C75', R1, r'^ENTRY \S+_r5 exit 1 AssertionError: landed displacement not exact in float32$', 2), out('C76', R1, r'^ENTRY (?:real_n1|marker_stops)_r8 exit 0 ', 2),
     *(sha(t, G + n) for t, n in (('C77', r'code\compare_r5_r8.py'), ('C78', 'ACCEPTANCE_PLAN_CL1192_R8.md'), ('C79', 'PLAN_DIGESTS_01.txt'), ('C80', 'PLAN_DIGESTS_02.txt'))),
     'N01 | nocode | 本会话的设计、动作和打算；如实列出', 'N02 | nocode | 由上面几行和脚本推出的判断']
assert not bad, bad
body = (H / 'template.md').read_bytes().decode(); assert '\r' not in body
for k, v in (('@@NN@@', nn), ('@@ARMSHA@@', digest(F + f'scripts\\arm118_ndp07_{nn}.sh')), ('@@PROCS@@', str(X['procs'])), ('@@HOURS@@', X['text']), ('@@LEFT@@', str(48 - done)), ('@@R8SHA@@', digest(G + r'code\n0_ledger_r8.py'))): assert k in body, k; body = body.replace(k, v)
E = '/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/'
acc = [('READ', 'pc', 'T5\\' + x) for x in ('cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet', 'cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept', 'cl1193_approval_118_dense_zero_n2_by_sha', r'cl131_post_seed2_tools\phase_b\ssh_log')] + [('READ', 'pc', B[:-1]), ('WRITE', 'pc', B + '*'), ('WRITE', '118', '/home/thsxw/dense_checks118_20261214'), ('WRITE', '118', E + 'cl1187_dense_checks118'), ('WRITE', '118', E + 'cl1187_ndp_n1zero118'), ('READ', '118', '/home/thsxw/ndp_hours118_20261211'), ('READ', '118', '/home/thsxw/ndpnet_womd_prep_20261202'), ('READ', '118', '/home/thsxw/cl1147_118_abd'), ('READ', '118', '/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1')]
tail = '```access\n' + '\n'.join(f'{a:<6} | {h:<3} | {p}' for a, h, p in acc) + '\n```\n\n```claims\n' + '\n'.join(c) + '\n```\n'
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used and body.count('@@TAIL@@') == 1
body = body.replace('@@TAIL@@', tail); assert '@@' not in body; Path(dest).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
