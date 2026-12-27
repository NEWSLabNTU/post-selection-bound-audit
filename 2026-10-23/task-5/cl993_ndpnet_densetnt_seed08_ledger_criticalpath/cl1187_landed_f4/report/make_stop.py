"""Build the stop note; every claim is checked here first. Usage: make_stop.py <out .md (new)>"""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parents[1]; T5 = CP.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'; R = B + r'n0_entry\records' + '\\'; F = B + 'cl1187_landed_f4\\'; D87 = r'T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md'
X, M, S1, S2, Y, N = R + 'cl1187_joblog_01', R + 'cl1187_mismatch_read_01', R + 'cl1187_landed_scan_01', R + 'cl1187_landed_scan_02', R + 'cl1187_deploy_03', F + r'outputs\NUMBERS_STOP_01.txt'
P = lambda rel: T5 / rel[3:].replace('\\', '/')
def out(tag, rel, rx, n=1):
    rx = rx.strip(); assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, P(rel).read_text(encoding='utf-8', errors='replace'), re.M)); assert got == n, (tag, got)
    return f'{tag} | output | {rel} | regex {rx} | exactly {n}'
def line(tag, rel, text):
    L = [i for i, x in enumerate(P(rel).read_text(encoding='utf-8').splitlines(), 1) if text in x]; assert len(L) == 1 and '"' not in text, (tag, L); return f'{tag} | line | {rel} | {L[0]} | contains "{text}"'
digest = lambda rel: hashlib.sha256(P(rel).read_bytes()).hexdigest(); sha = lambda tag, rel: f'{tag} | sha | {rel} | {digest(rel)}'
c = [sha('C01', D87), sha('C02', F + r'code\n0_ledger_r7.py'), sha('C03', F + r'outputs\R7_DIFF.txt'), sha('C04', F + r'scripts\start118_03.sh'), line('C05', D87, '核对内容、反例和入口 r4 的字节不变'), line('C06', D87, 'D（落盘位移）不是登记项，照样做，排最后'),
     out('C10', X, r'^2026-12-14T14:4[16]:[35][35]\+0800 MISMATCH c00[23] kd$', 2), out('C11', X, r'^KD K PASS D PASS databases 8 ', 10), out('C12', X, r'^2026-12-14T14:59:31\+0800 JOB_END rc=3 MISMATCH done 10 of 144$'), out('C13', M, r'^AssertionError: landed displacement not exact in float32$'), out('C14', X, r' STEP c\d+ a1 ptu rc=0 PASS ', 12),
     out('C28', S1, r'^/home/thsxw/dense_checks118_20261214/out/c00[23]_20261214T140723_a1/kd\.log$', 2),
     out('C20', S1, r'^N1_0\.1 .*-0\.08697181940078735., .0\.012143013067543507., .0\.09911483246833086.'), out('C21', S2, r'^subset windows with any 22 arms '), out('C27', S2, r'^shards 144 shards with an affected window 21$'),
     out('C22', S2, r'^SHARD c00[23] windows 40 window_setup lines 1[27] stopped last window_setup \w+ next in list (f9cb6193d4e0d369 affected \[.f9cb6193d4e0d369.\])?(dc2cf90f1c5784b6 affected \[.dc2cf90f1c5784b6.\])?$', 2), out('C23', S2, r'^SHARD c0\d\d windows \d+ window_setup lines \d+ not stopped .* affected \[\]$', 10),
     out('C24', N, r'^SUBSET values 3797304608 not_exact_f4 52295 records 6004636 records_hit 5652 largest_error_m 3\.73e-09 not_exact_f8 0$'), out('C25', N, r'^ALL_ARMS 10 values 15137987744 not_exact_f4 2661386 not_exact_f8 0 windows 63 '), line('C26', B + r'cl1180_n1zero243\code\n0_ledger_r5.py', "'landed displacement not exact in float32'"),
     out('C30', Y, r'^SAME_R4_R7 PASS rows 234 landed rows 66 values 41052 '), out('C31', Y, r'^r4 on a window where it stops EXIT 1 AssertionError: landed displacement not exact in float32$'), sha('C32', Y), out('C33', Y, r'^20\S+ JOB_END rc=0 ALL_END done 4 of 4$'), out('C34', Y, r'^20\S+ JOB_END rc=3 MISMATCH done 0 of 1$'),
     out('C40', N, r'^CHECKS .*core_hours_all_144 117 hours_with_8 14\.6 '), out('C41', N, r'^SLOW .* slower_percent_from 15 to 26$'), out('C42', N, r'^STORE .* seed_f8 79\.8 GB .* three_seeds 239 GB largest_single_file 0\.96 GiB '),
     sha('C50', F + r'scripts\deploy118_03.sh'), sha('C51', F + r'outputs\CHECKS_R7_DIFF.txt'), sha('C52', F + 'PLAN_DIGESTS_R7_01.txt'), sha('C53', F + r'tools\numbers_stop.py'), 'N01 | nocode | 本会话的动作、设计和打算；如实列出', 'N02 | nocode | 由上面几行和入口代码推出的判断']
tail = '```access\nREAD   | pc  | T5\\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\nREAD   | pc  | ' + B[:-1] + '\nWRITE  | pc  | ' + B + '*\nWRITE  | 118 | /home/thsxw/dense_checks118_20261214\nREAD   | 118 | /home/thsxw/dense_n1zero118_20261213\nREAD   | 118 | /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1\n```\n\n```claims\n' + '\n'.join(c) + '\n```\n'
body = (H / 'template.md').read_bytes().decode(); assert '\r' not in body and body.count('@@TAIL@@') == 1 and '@@TESTS@@' not in body
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used
body = body.replace('@@TAIL@@', tail); Path(sys.argv[1]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
