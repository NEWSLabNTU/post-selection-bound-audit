"""Build the delivery of the zero N2 package of seed 06 on 243; every claim is checked here first. Usage: make_delivery.py <out .md (new)>"""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parent; T5 = CP.parent; dest = sys.argv[1]
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'; F = B + 'cl1187_n2_06_243\\'; TS, RH, ES = F + r'outputs\test243_switch_02.txt', F + r'outputs\rehearse243_02.txt', F + r'outputs\ESTIMATE_N2_06.txt'; SP = r'T5\cl131_post_seed2_tools\phase_b\ssh_log\8894_10.4.42.243\stdout.txt'
D87 = r'T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md'; D85 = r'T5\cl1185_approval_243_n1zero_frames_and_118_plan\APPROVAL_CL1185_243_N1ZERO_FRAMES_118_PLAN.md'; D93 = r'T5\cl1193_approval_118_dense_zero_n2_by_sha\APPROVAL_CL1193_118_DENSE_ZERO_N2_BY_SHA.md'
P = lambda rel: T5 / rel[3:].replace('\\', '/'); bad = []
def out(tag, rel, rx, n=1):
    rx = rx.strip()
    assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, P(rel).read_text(encoding='utf-8', errors='replace'), re.M)); got == n or bad.append((tag, 'found', got, 'expected', n)); return f'{tag} | output | {rel} | regex {rx} | exactly {n}'
digest = lambda rel: hashlib.sha256(P(rel).read_bytes()).hexdigest(); sha = lambda tag, rel: f'{tag} | sha | {rel} | {digest(rel)}'
L = P(ES).read_text().splitlines(); pick = lambda p: '^' + re.escape(next(x for x in L if x.startswith(p))).replace('\\ ', ' ').replace('\\-', '-') + '$'
again = r'T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\again243_n1_02.sh'
c = [sha('C01', D87), sha('C02', D85), sha('C03', D93), sha('C10', F + r'scripts\arm243_n2_06_02.sh'), sha('C11', F + r'code\switch_n2_06.sh'), sha('C12', F + r'code\config_N2_06.json'), sha('C13', again), *(sha(t, F + rf'scripts\{n}243_n2_06_02.sh') for t, n in (('C14', 'again'), ('C15', 'yield'), ('C16', 'progress'))),
     out('C20', TS, r'^cases 18 failed 0 RESULT PASS switch c9eee9ec9114'), out('C21', TS, r'^PASS S1 asked for the card only after seed 06 was whole '), out('C22', TS, r'^PASS S5 one row over the limit in the two windows: 60, N1 goes on '), out('C23', TS, r'^PASS a reading over the limit in a shard: logged, N2 goes on '), out('C24', TS, r'^PASS S1 the total of N1 does not end 0: 52, N2 not started '), out('C25', TS, r'^PASS S2 N1 ended with 41: 54, N2 not started '),
     out('C26', TS, r'^PASS S4 the card is given away during N1: the switch waits, goes on later '), out('C27', TS, r'^PASS S4 somebody writes YIELD while N1 ends: 91, N2 not started, file left '), out('C28', TS, r'^PASS S4 (?:YIELD during N2: 91, N1 not started, file left) '), out('C29', TS, r'^PASS S2 the two jobs never compute at the same time, no shard twice '), out('C30', RH, r'^EXIT_REHEARSAL 0$'),
     out('C31', TS, r'^EXIT_real_rows 0 \(want 0\)$'), out('C32', TS, r'^EXIT_other_seed 2 \(want 2\)$'), out('C33', TS, r'^EXIT_other_list 2 \(want 2\)$'), out('C34', RH, r'^config_N2_06\.json: FAILED$'), out('C35', RH, r'^REFUSED: session cl1187_switch exists$'), out('C36', RH, r'^REFUSED: YIELD exists$'), out('C37', RH, r'^DONE N1 12 of 12 N2 6 of 6$'),
     out('C40', SP, r'^\S+ CONDITIONS_MET '), out('C41', ES, pick('SPEED ')), out('C42', SP, r'^\S+ RATE 1 processes 1\.1364 work per s card \(19789, \{3768193: 9080, 1831156: 3202\}\) now wanted 2$'), out('C43', SP, r'^\S+ RATE 2 processes 0\.9543 work per s card \(16634, \{382788: 2878, 397099: 3280, 538465: 9274\}\) now wanted 3$'), out('C44', SP, r'^\S+ RATE 3 processes 1\.038 work per s card \(14737, \{382788: 2878, 397099: 3280, 682997: 2728, 979040: 8438\}\) now wanted 1$', 2),
     out('C45', ES, pick('SEED06 zero_N1 ')), out('C46', ES, pick('SEED06 zero_N2 ')), out('C47', ES, pick('SEED06 subset_01m ')), sha('C50', F + 'ACCEPTANCE_PLAN_CL1187_N2_06.md'), sha('C51', F + 'PLAN_DIGESTS_ARM_02.txt'), sha('C52', F + r'tools\estimate_02.py'),
     'N01 | nocode | 本会话的设计、动作和没有做的事；如实列出', 'N02 | nocode | 由上面几行推出的判断']
assert not bad, bad
body = (H / 'template.md').read_bytes().decode('utf-8').replace('\r\n', '\n'); assert body.count('@@ARMSHA@@') == 1; body = body.replace('@@ARMSHA@@', digest(F + r'scripts\arm243_n2_06_02.sh'))
acc = [('READ', 'pc', '\\'.join(d.split('\\')[:2])) for d in (D87, D85, D93)] + [('READ', 'pc', r'T5\cl131_post_seed2_tools\phase_b\ssh_log'), ('READ', 'pc', B[:-1]), ('WRITE', 'pc', B + '*'), ('WRITE', '243', '/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243')]
tail = '```access\n' + '\n'.join(f'{a:<6} | {h:<3} | {p}' for a, h, p in acc) + '\n```\n\n```claims\n' + '\n'.join(c) + '\n```\n'
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used and body.count('@@TAIL@@') == 1
body = body.replace('@@TAIL@@', tail); assert '@@' not in body; Path(dest).open('xb').write(body.encode('utf-8')); print('sha256', hashlib.sha256(body.encode('utf-8')).hexdigest())
