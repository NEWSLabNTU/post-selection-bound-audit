"""Build the delivery of the zero N2 package; every claim is checked here first. Usage: make_delivery.py <out .md (new)>"""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parent; T5 = CP.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'; R = B + r'n0_entry\records' + '\\'; F = B + 'dense_n2zero118\\'; D87 = r'T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md'; SC = r'T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\SCHEDULE_118.txt'
A75 = r'T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path\APPROVAL_CL1175_118_DENSE_MAIN_REWRITE_AND_CTRAIN_RESUME_BY_SHA.md'
T, Q, W, U, J = R + 'cl1175_n2prep_test_01', R + 'cl1187_n2zero_rehearsal_01', F + r'outputs\test_n2_job_04.txt', F + r'outputs\TEST_TOTAL_N2_01.txt', F + r'code\n2zero_job.sh'
P = lambda rel: T5 / rel[3:].replace('\\', '/'); bad = []
def out(tag, rel, rx, n=1):
    rx = rx.strip(); assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, P(rel).read_text(encoding='utf-8', errors='replace'), re.M)); got == n or bad.append((tag, 'found', got, 'expected', n))
    return f'{tag} | output | {rel} | regex {rx} | exactly {n}'
def line(tag, rel, text):
    L = [i for i, x in enumerate(P(rel).read_text(encoding='utf-8').splitlines(), 1) if text in x]; len(L) == 1 and '"' not in text or bad.append((tag, L)); return f'{tag} | line | {rel} | {L[0] if L else 0} | contains "{text}"'
digest = lambda rel: hashlib.sha256(P(rel).read_bytes()).hexdigest(); sha = lambda tag, rel: f'{tag} | sha | {rel} | {digest(rel)}'
c = [sha('C01', D87), sha('C02', A75), *(sha(t, F + 'scripts\\' + n) for t, n in (('C10', 'arm118_n2zero_01.sh'), ('C11', 'again118_n2zero_01.sh'), ('C12', 'yield118_n2zero_01.sh'), ('C13', 'progress118_n2zero_01.sh'))),
     out('C20', T, r'^cases 10 failed 0 RESULT PASS '), out('C21', T, r'^PASS real model: ', 2), out('C22', T, r'^PASS two rows of the main file changed: exactly these two are stored, '), out('C23', T, r'^PASS one bit of the main file changed after the run: the digest tells, exit 3 3$'), out('C24', T, r'^PASS (one row less counted)?(checked as another seed)?(checked with another weight)?: exit 2 2$', 3),
     out('C25', W, r'^PASS \d\d', 39), out('C26', U, r'^PASS \w+ exit [02] ', 6), out('C30', Q, r'^PC_END .* EXIT 0$'), out('C31', Q, r'^/home/thsxw/dense_n1zero118_20261213/shards/s01\.txt: FAILED$'), out('C32', Q, r'^DIGESTS_OK 42 files$'), out('C33', Q, r'^REFUSED: session n2zero_reh exists$'),
     out('C34', Q, r'^2026-12-14T14:58:14\+08:00 JOB_END lanes rc 9 9 shards done 0 of 36 ', 3), out('C35', Q, r'^REFUSED: YIELD exists$'), out('C36', Q, r'^2026-12-14T14:59:16\+08:00 JOB_END lanes rc 9 9 '), sha('C37', F + r'outputs\REHEARSAL_01_REPLACED.txt'),
     out('C40', B + r'noise118_readiness\HOURS118_20261213.txt', r'^FORWARDS windows 5858 main_with_O 3299254 N2_without_O 3150786 '), line('C41', J, 'lane_over() {'), out('C42', SC, r'^ZERO_N2 three seeds, both cards, 9\.9 h, '), line('C43', J, 'LINE=30000000000'), line('C44', F + r'code\n0_ledger_r6.py', 'if base.get(key) == made:'), line('C45', J, 'GATE_V_HIT $tag rows not bitwise equal'), line('C46', J, '&& rc=6;'),
     line('C47', D87, 'DenseTNT 噪声整套以 118 的主账本作基准'), line('C48', J, "CAP=$(date -d '2026-12-16T12:00:00+08:00' +%s)"), line('C49', J, 'LIMIT=21600'),
     *(sha(t, F + n) for t, n in (('C50', r'code\n2zero_job.sh'), ('C51', r'code\n0_ledger_r6.py'), ('C52', r'outputs\R6_DIFF.txt'), ('C53', r'code\check_n2.py'), ('C54', r'code\total_n2.py'), ('C55', 'ACCEPTANCE_PLAN_CL1175_N2ZERO.md'), ('C56', 'PLAN_DIGESTS_ARM_01.txt'))), sha('C57', W), sha('C58', U), sha('C59', Q),
     'N01 | nocode | 本会话的设计、动作和打算；如实列出', 'N02 | nocode | 由上面几行和脚本推出的判断']
assert not bad, bad
body = (H / 'template.md').read_bytes().decode(); assert '\r' not in body and body.count('@@TAIL@@') == 1 and digest(F + r'scripts\arm118_n2zero_01.sh') in body
tail = '```access\nREAD   | pc  | T5\\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\nREAD   | pc  | T5\\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path\nREAD   | pc  | ' + B[:-1] + '\nWRITE  | pc  | ' + B + '*\nWRITE  | 118 | /home/thsxw/dense_main118_20261214\nREAD   | 118 | /home/thsxw/dense_n1zero118_20261213\nREAD   | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202\nREAD   | 118 | /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1\n```\n\n```claims\n' + '\n'.join(c) + '\n```\n'
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used
body = body.replace('@@TAIL@@', tail); Path(sys.argv[1]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
