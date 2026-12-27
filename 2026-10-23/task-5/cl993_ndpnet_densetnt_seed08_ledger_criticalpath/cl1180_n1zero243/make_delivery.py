"""Build the CL1180 package delivery; every claim is checked here first. Usage: make_delivery.py <out .md (new)>"""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parent; T5 = CP.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'; K = B + 'cl1180_n1zero243\\'; L = lambda n: rf'T5\cl131_post_seed2_tools\phase_b\ssh_log\{n}_10.4.42.243\stdout.txt'
P = lambda rel: T5 / rel[3:].replace('\\', '/')
def out(tag, rel, rx, n=1):
    rx = rx.strip(); assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, P(rel).read_text(encoding='utf-8', errors='replace'), re.M)); assert got == n, (tag, got)
    return f'{tag} | output | {rel} | regex {rx} | exactly {n}'
def line(tag, rel, no, text): assert text in P(rel).read_text(encoding='utf-8').splitlines()[no - 1], tag; return f'{tag} | line | {rel} | {no} | contains "{text}"'
digest = lambda rel: hashlib.sha256(P(rel).read_bytes()).hexdigest(); sha = lambda tag, rel: f'{tag} | sha | {rel} | {digest(rel)}'
A4 = r'T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md'; A1 = B + r'contract_r3\cl1060_clone_transport_probe\push39_2026-11-18\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md'
c = [sha('C01', r'T5\cl1180_dispatch_243_next_ndpnet_zero_n1\DISPATCH_CL1180_243_NEXT_NDPNET_ZERO_N1.md'), sha('C02', A4), line('C03', A4, 211, '闸 R 的比较范围相应为 6 个模态前 30 帧的 x、y'), line('C04', A1, 19, '6 个模态全部 60 帧'),
     sha('C10', K + r'scripts\arm243_n1_01.sh'), out('C11', L(7839), r'^REFUSED: (the two-window card trial has not passed)?(SUMS is not the approved one)?$', 2), sha('C12', K + r'scripts\arm243_n2_PREPARED_ONLY.sh'),
     out('C20', L(7830), r'^COMPARE_R4_R5 SAME .*N1_0.: 62, .N2_0.: 126, .S0_0.: 2.*.bad.: \[\]'), out('C21', L(7826), r'^COMPARE_R4_R5 SAME .*N1_0.: 589, .N2_0.: 653, .S0_0.: 2.*.marker.: .yes.*.bad.: \[\]'), out('C22', L(7834), r'^cases 30 failed 0 RESULT PASS runner 7bdb5287434469b8'),
     out('C23', L(7839), r'^EXIT [01]$', 7), out('C24', L(7839), r' JOB_END rc=91 YIELD shards left 7 done 5 '), out('C25', L(7839), r'^done 12 of 12 starts 12$'),
     out('C26', L(7847), r'^CHECK_ZERO .*.rows.: 62, .*.keys_failed.: 0, .identity_failed.: \[\].*.top_differs_rows.: 0, .failing_windows.: 0, .max_m.: 3\.2499985536560416e-05.*.exit.: 0, '), out('C27', L(7847), r'^EXIT_OTHER_SEED \(must be 2\) 2$'), out('C28', L(7847), r'^EXIT_OTHER_LIST \(must be 2\) 2$'), out('C29', L(7847), r'^VERIFY_S0 formal_s0_20261006\.npz same reading .* moved copy: fails as required$', 2),
     out('C30', L(7820), r'^2026-12-14T12:48:36\+08:00 FORMAL_EXIT 20261006 p2 0$'), out('C31', L(7846), r'^3564179\s*$'), out('C32', L(7836), r'^sda .* 98\.52$'), out('C33', L(7847), r'^EXTRACTED .*.seed.: 20261006, .*.seconds.: 1402\.9'), out('C34', B + r'n0_entry\records\cl1179_state118_02', r', 1405899, 7894 MiB$'), out('C35', L(7824), r'^FAIL 1, 2 and 3 processes measured'),
     out('C36', L(7829), r' TRIAL_WAIT starter \[3564179 \] '), out('C37', L(7847), r'^EXTRACTED .*.seed.: 20261007, .*.seconds.: 9\.4'), out('C38', L(7811), r'^\s*3564179 3564167\s+828 SN '), out('C39', L(7802), r'^2026-12-14T12:37:42\+08:00 RUN_END a_20261006_p2_t1 rc=0 '),
     out('C40', B + r'cl1144_118_next\outputs\NUMBERS_CL1144_01.txt', r'^NDPNET arm_lines 13 .* per_s 34\.69 '), out('C41', L(7828), r'^RATE_S0 a_20261007_p1_t1 .* draw_weighted_ratio_243_to_118 0\.994 '), out('C42', L(7828), r'^RATE_S0 a_20261006_p1_t1 .* draw_weighted_ratio_243_to_118 1\.619 '), sha('C43', K + r'outputs\ESTIMATE_02.txt'),
     sha('C50', K + 'ACCEPTANCE_PLAN_CL1180.md'), sha('C51', K + 'PLAN_DIGESTS_CL1180_01.txt'), sha('C52', K + r'code\n0_ledger_r5.py'), sha('C53', K + r'outputs\R5_DIFF.txt'), sha('C54', K + r'code\runner.py'), sha('C55', K + r'code\check_zero.py'), sha('C56', K + r'code\total_zero.py'), sha('C57', K + r'code\config_N1.json'), sha('C58', K + r'outputs\SUMS_03'), sha('C59', K + r'scripts\yield243_n1_01.sh'), sha('C60', K + r'scripts\again243_n1_01.sh'), sha('C61', K + r'scripts\progress243_n1_01.sh'), sha('C62', K + r'code\test_runner_02.py'), sha('C63', K + r'scripts\trial243_card_01.sh'), sha('C64', K + 'ACCEPTANCE_PLAN_CL1180_A_S0.md'), sha('C65', K + r'code\extract_s0.py'), sha('C66', K + r'scripts\rehearse243_01.sh'),
     'N01 | nocode | 本会话的设定、做法和打算；如实列出', 'N02 | nocode | 由上面几行实测和冻结文本推出的判断和估计']
tail = '```access\nREAD   | pc  | T5\\cl1180_dispatch_243_next_ndpnet_zero_n1\nREAD   | pc  | T5\\cl428_womd_addendum04_freeze\nREAD   | pc  | ' + B[:-1] + '\nWRITE  | pc  | ' + B + '*\nWRITE  | pc  | T5\\cl131_post_seed2_tools\\phase_b\\ssh_log\\*\nWRITE  | 243 | /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243\nREAD   | 243 | /mnt/disk1/thsxw/cl1167_ndpnet_repeat243\nREAD   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203\nREAD   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211\nREAD   | 243 | /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210\n```\n\n```claims\n' + '\n'.join(c) + '\n```\n'
body = (H / 'template.md').read_bytes().decode(); assert '\r' not in body and body.count('@@TAIL@@') == 1
D = {x.split(' | ')[0]: x.split(' | ')[-1] for x in c if x.split(' | ')[1] == 'sha'}; body = re.sub(r'@(C\d\d)@', lambda m: D[m.group(1)], body)
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used
body = body.replace('@@TAIL@@', tail); Path(sys.argv[1]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
