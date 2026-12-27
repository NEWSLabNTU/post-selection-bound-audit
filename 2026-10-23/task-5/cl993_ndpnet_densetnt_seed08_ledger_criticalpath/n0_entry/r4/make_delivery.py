"""Append the access and claims blocks to DELIVERY_template.md. Usage: <python> -B make_delivery.py <out .md (new)>"""
import hashlib, sys
from pathlib import Path
R4 = Path(__file__).resolve().parent; N0 = R4.parent; CP = N0.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'
T, S = r'n0_entry\r4\tests\TEST_R4_03.txt', r'n0_entry\records\noise_ready118_01.txt'
LED = r'n0_entry\n0_ledger_r4.py'
sha = lambda rel: hashlib.sha256((CP / rel.replace('\\', '/')).read_bytes()).hexdigest()
c = []
for tag, rel in (('C01', LED), ('C02', r'n0_entry\r4\n0_ledger_r4.diff'), ('C03', r'n0_entry\n0_checks_r5.py'),
                 ('C04', r'n0_entry\n0_marker_readback_r2.py'), ('C05', r'n0_entry\n0_landed_check_r3.py'),
                 ('C06', r'n0_entry\r4\tests\test_r4_02.py'), ('C07', T)):
    c.append(f'{tag} | sha | {B}{rel} | {sha(rel)}')
for tag, rel, n, text in (
        ('C10', LED, 166, "20261008: '9e516fca6f479349c235a7141ced33317e56c34e97a0074e682771620e6ca34d'"),
        ('C11', S, 176, 'order_sha256": "9e516fca6f479349c235a7141ced33317e56c34e97a0074e682771620e6ca34d'),
        ('C12', LED, 125, "if not k.startswith('O:')"),
        ('C13', r'contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md', 102, 'with N2 without O'),
        ('C14', LED, 119, "if k == 'S0'"), ('C15', LED, 415, 'if product not in UNPERTURBED:'),
        ('C16', LED, 428, "meta['excluded_actions'] = 'O'"),
        ('C20', T, 18, 'R_RUN PASS arms 15 mismatches []'),
        ('C21', T, 2, 'P_PLAN PASS windows 5858 totals {"main": 3299254, "S0": 5858, "N2": 3150786, "O_removed": 148468, "N1": 2996460'),
        ('C22', T, 1, "S_SOURCE PASS units 40 changed ['Dense.load', 'const UNPERTURBED', 'main', 'parse_arms', 'plan']"),
        ('C23', T, 35, 'TEST_R4 PASS failed []'), ('C26', T, 25, 'W_R4_REFUSES_WRONG_ORDER PASS'),
        ('C27', T, 27, 'K_CHECKS_PTU PASS N0_CHECKS PASS'), ('C28', T, 20, 'R_MIXED PASS S0 in the same run as the other arms, mismatches []'),
        ('C29', T, 28, 'K_READBACK PASS arms 15'), ('C30', T, 29, 'K_LANDED PASS N0_D PASS'),
        ('C31', T, 30, "N_DISPLACEMENT PASS mutant caught by ['N1_0.1'"), ('C32', T, 31, "N_S0_ROSTER PASS mutant caught by ['S0_0']"),
        ('C33', T, 32, "N_O_KEPT PASS mutant caught by ['N2_0', 'N2_0.01', 'N2_0.1']"),
        ('C34', r'n0_entry\r4\tests\TEST_R4_02.txt', 30, "N_DISPLACEMENT FAIL mutant caught by ['N1b_0.3', 'N1b_3']"),
        ('C35', r'n0_entry\r4\tests\test_r4_02.py', 92, "if r['window_id'] in first95 else ()"),
        ('C36', LED, 391, 'exist_ok=False'), ('C37', LED, 402, "(args.inputs / 'windows.jsonl')"),
        ('C38', r'noise118_readiness\HOURS118_20261213.txt', 21, 'minutes 3.3'),
        ('C40', r'outputs\X118_SUMMARY_20261211.txt', 17, 'SELF_R0 rows 53723 bitwise_equal 53723 outside_tolerance 0')):
    assert text in (CP / rel.replace('\\', '/')).read_text(encoding='utf-8').splitlines()[n - 1], (tag, n)
    c.append(f'{tag} | line | {B}{rel} | {n} | contains "{text}"')
c.append(f'C24 | output | {B}{T} | regex ^[SPRWKN]_[A-Z0-9_]+ PASS | exactly 18')
c.append(f'C25 | output | {B}{T} | regex ^W_ACCEPT_2026100[678] PASS$ | exactly 3')
c.append(r'C39 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 211 | contains "最大绝对差 ≤ 1e-3 m 且 Top-1 相同，模态概率的最大差照报。闸 V 仍是逐位一致"')
c += ['N01 | nocode | 科研（8）11:27 的答复（主聊天转来）和本会话对后果的判断', 'N02 | nocode | 本件只交文件，没有要执行的动作',
      'N03 | nocode | 本会话这次没有向 118 和 133 发送或运行 r4；本机测试用的是替身场景和替身模型',
      'N04 | nocode | 第一次替身运行的报错留在本会话记录里，旧替身模型存为 r4\\tests\\superseded\\womd_dense_run01.py',
      'N05 | nocode | 本会话的推断或建议，依据写在同一条里']
body = (R4 / 'DELIVERY_template.md').read_bytes().decode('utf-8')
assert '\r' not in body
body += '```access\n' + f'READ   | pc  | {B[:-1]}\nWRITE  | pc  | {B}*\n' + 'READ   | pc  | T5\\cl428_womd_addendum04_freeze\n' + '```\n\n```claims\n' + '\n'.join(sorted(c)) + '\n```\n'
tags = {x.split(' | ')[0] for x in c}
import re
used = set(re.findall(r'\[([CN]\d\d)\]', body))
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags))
out = Path(sys.argv[1]); out.open('xb').write(body.encode('utf-8'))
print('sha256', hashlib.sha256(body.encode('utf-8')).hexdigest())
