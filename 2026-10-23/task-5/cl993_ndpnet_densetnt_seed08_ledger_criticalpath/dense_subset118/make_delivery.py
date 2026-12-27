"""Build the delivery of the 0.1 m subset package; every claim is checked here first. Usage: make_delivery.py <out .md (new)>"""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parent; T5 = CP.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'; R = B + r'n0_entry\records' + '\\'; F = B + 'dense_subset118\\'
D87 = r'T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md'; D92 = r'T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept\RULING_CL1192_DENSE118_ENTRY_R7_STORAGE_CTRAIN.md'; D93 = r'T5\cl1193_approval_118_dense_zero_n2_by_sha\APPROVAL_CL1193_118_DENSE_ZERO_N2_BY_SHA.md'
T4, TR, Q, S, W, J, RS = R + 'cl1187_subset_test_04', R + 'cl1187_subset_trial_01', R + 'cl1187_subset_rehearsal_01', R + 'cl1187_state118_02', F + r'outputs\test_subset_job_03.txt', F + r'code\subset_job.sh', F + r'code\run_shard.py'; E7 = B + r'cl1187_landed_f4\code\n0_ledger_r7.py'; NT = F + r'outputs\NUMBERS_TIME_02.txt'
P = lambda rel: T5 / rel[3:].replace('\\', '/'); bad = []
def out(tag, rel, rx, n=1):
    rx = rx.strip(); assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, P(rel).read_text(encoding='utf-8', errors='replace'), re.M)); got == n or bad.append((tag, 'found', got, 'expected', n))
    return f'{tag} | output | {rel} | regex {rx} | exactly {n}'
def line(tag, rel, text):
    L = [i for i, x in enumerate(P(rel).read_text(encoding='utf-8').splitlines(), 1) if text in x]; len(L) == 1 and '"' not in text and '|' not in text or bad.append((tag, L)); return f'{tag} | line | {rel} | {L[0] if L else 0} | contains "{text}"'
digest = lambda rel: hashlib.sha256(P(rel).read_bytes()).hexdigest(); sha = lambda tag, rel: f'{tag} | sha | {rel} | {digest(rel)}'
c = [sha('C01', D87), sha('C02', D92), sha('C03', D93), *(sha(t, F + 'scripts\\' + n) for t, n in (('C10', 'arm118_subset_02.sh'), ('C11', 'baseline_main118_118_subset_02.sh'), ('C12', 'baseline_reader133_118_subset_02.sh'), ('C13', 'again118_subset_02.sh'), ('C14', 'yield118_subset_02.sh'), ('C15', 'progress118_subset_02.sh'))),
     out('C20', T4, r'^TEST_SHARD PASS 0$'), out('C21', TR, r'^TRIAL PASS$'), out('C22', TR, r'^RUN gpu[01]_[ab] exit 0 card GiB at most 0\.17 .* negatives 47 \{.fails as required.\}', 4), out('C23', TR, r'^SAME_CARD True True SAME_ACROSS_CARDS True$'), out('C24', TR, r'^GPU-\S+ \d+, 638 MiB$', 2),
     out('C25', W, r'^RESULT PASS cases failed 0$'), out('C26', T4, r'^PASS ', 38), out('C27', W, r'^PASS ', 41), out('C30', Q, r'^PC_END .* EXIT 0$'), out('C31', Q, r'^lists/t04\.txt: FAILED$'), out('C32', Q, r'^\S+ WAIT_CONDITIONS missing: n2_over baseline$', 3), out('C33', Q, r'^REFUSED: session subset_reh exists$'), out('C34', Q, r'^REFUSED: main118 stands there$'),
     out('C35', Q, r'^\S+ JOB_END lanes rc 9 9 shards done 285 of 288 ', 3), out('C36', Q, r'^REFUSED: YIELD exists$'), out('C37', Q, r'^\S+ JOB_END lanes rc 0 0 shards done 288 of 288 ', 2), sha('C38', F + r'outputs\REHEARSAL_01_REPLACED.txt'),
     out('C40', S, r'^PC_END .* EXIT 0$'), out('C41', NT, r'^FORWARDS a seed 12294492 ; .* hours a seed 14\.5 ; three seeds 43\.5$'), out('C42', F + r'outputs\LARGEST_96_01.txt', r'largest single database 0\.51 GiB of 1 GiB$'), out('C43', R + 'cl1187_checks03_start', r'^2026-12-14T15:19:15\S+ JOB_START session .* shards 144 to do 144 workers 8 '), out('C44', S, r'^2026-12-14T15\S+ STEP c00\d a1 ptu rc=0 PASS ', 8), out('C45', S, r'^CHECKS done 8 steps; not PASS: 0$'),
     out('C46', NT, r'^MAIN slower during the checks by 9\.6 to 21\.7 percent$'), out('C47', S, r'^2026-12-14T15:49:19\S+ WORKERS lowered to 4$'),
     sha('C50', J), line('C51', J, 'n2_over() { [ -e'), line('C52', J, 'gate_v() { local t;'), line('C53', J, 'baseline() { case'), sha('C54', F + r'code\same_as_trial.py'), line('C55', J, '( lane gpu0 '), line('C56', J, 'LIMIT=21600; NEED=4000'), sha('C57', RS), line('C58', J, 'LIMIT=21600; NEED=4000'),
     sha('C60', B + r'cl1187_dense_checks\code\n0_ledger_r4.py'), sha('C61', B + r'dense_n2zero118\code\n0_ledger_r6.py'), sha('C62', E7), sha('C63', B + r'cl1180_n1zero243\code\n0_ledger_r5.py'), line('C64', E7, 'dxy <f4 [m, 21, 2]) of the arm'), line('C65', E7, 'Each value is asserted exact in float32'),
     out('C70', R + 'cl1187_subset_test_02', r'^TypeError: cannot unpack non-iterable NoneType object$'), out('C71', R + 'cl1187_subset_test_03', r'^sqlite3\.OperationalError: table metadata already exists$'), sha('C72', F + r'outputs\superseded_arm_01\PLAN_DIGESTS_ARM_01.txt'),
     *(sha(t, F + n) for t, n in (('C80', r'code\check_pos.py'), ('C81', r'code\nas_store.py'), ('C82', r'code\total_subset.py'), ('C83', r'code\TRIAL.json'), ('C84', r'shards\LISTS.json'), ('C85', 'ACCEPTANCE_PLAN_CL1187_SUBSET_02.md'), ('C86', 'PLAN_DIGESTS_ARM_02.txt'))),
     'N01 | nocode | 本会话的设计、动作和打算；如实列出', 'N02 | nocode | 由上面几行和脚本推出的判断']
assert not bad, bad
body = (H / 'template.md').read_bytes().decode(); assert '\r' not in body and body.count('@@TAIL@@') == 1 and digest(F + r'scripts\arm118_subset_02.sh') in body
tail = '```access\nREAD   | pc  | T5\\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\nREAD   | pc  | T5\\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept\nREAD   | pc  | T5\\cl1193_approval_118_dense_zero_n2_by_sha\nREAD   | pc  | ' + B[:-1] + '\nWRITE  | pc  | ' + B + '*\nWRITE  | 118 | /home/thsxw/dense_checks118_20261214\nWRITE  | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_dense_checks118\nWRITE  | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_dense_subset118\nREAD   | 118 | /home/thsxw/dense_main118_20261214\nREAD   | 118 | /home/thsxw/dense_n1zero118_20261213\nREAD   | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202\nREAD   | 118 | /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1\n```\n\n```claims\n' + '\n'.join(c) + '\n```\n'
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used
body = body.replace('@@TAIL@@', tail); Path(sys.argv[1]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
