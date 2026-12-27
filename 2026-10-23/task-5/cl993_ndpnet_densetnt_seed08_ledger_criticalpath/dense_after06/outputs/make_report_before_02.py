"""Build the report of the seed-06 comparison 118 against 133. Tables from the saved result; every claim is checked here first. Usage: make_report.py <record of compare_state118_06> <record of the start> <conclusion .md> <out .md (new)>"""
import hashlib, json, math, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parent; T5 = CP.parent; state, start, concl, dest = sys.argv[1:5]
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'; R = B + r'n0_entry\records' + '\\'; F = B + 'dense_after06\\'; V1 = r'T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md'; A1 = r'T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md'; A3 = r'T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md'; W4 = r'T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md'
D75 = r'T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path\APPROVAL_CL1175_118_DENSE_MAIN_REWRITE_AND_CTRAIN_RESUME_BY_SHA.md'; D81 = r'T5\cl1181_release_118_read_cl1156_relay_and_243_order\RELEASE_CL1181_118_READ_CL1156_RELAY_AND_243_ORDER.md'; D87 = r'T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md'
D92 = r'T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept\RULING_CL1192_DENSE118_ENTRY_R7_STORAGE_CTRAIN.md'; D93 = r'T5\cl1193_approval_118_dense_zero_n2_by_sha\APPROVAL_CL1193_118_DENSE_ZERO_N2_BY_SHA.md'; S = R + state
P = lambda rel: T5 / rel[3:].replace('\\', '/'); bad = []; text = lambda rel: P(rel).read_text(encoding='utf-8', errors='replace')
def out(tag, rel, rx, n=1):
    assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, text(rel), re.M)); got == n or bad.append((tag, 'found', got, 'expected', n)); return f'{tag} | output | {rel} | regex {rx} | exactly {n}'
def line(tag, rel, t):
    L = [i for i, x in enumerate(text(rel).splitlines(), 1) if t in x]; len(L) == 1 and '"' not in t and '|' not in t or bad.append((tag, L)); return f'{tag} | line | {rel} | {L[0] if L else 0} | contains "{t}"'
digest = lambda rel: hashlib.sha256(P(rel).read_bytes()).hexdigest(); sha = lambda tag, rel: f'{tag} | sha | {rel} | {digest(rel)}'
def up(x, n=3):
    if x == 0: return '0'
    e = math.floor(math.log10(x)) - n + 1; m = math.ceil(x / 10.0 ** e - 1e-9); v = m * 10.0 ** e; assert v >= x * (1 - 1e-12); return f'{v:.{max(0, -e)}f}' if x >= 1e-3 else re.sub(r'e-0', 'e-', f'{v:.{n - 1}e}')
raw = text(S); r = json.loads(raw[raw.index('\n{\n') + 1:raw.index('\n}\n') + 2]); assert r['seed'] == 20261006 and r['exit'] == 0 and not r['bad'] and r['rows'] == 3299254 and set(r['negatives'].values()) == {'fails as required'} and len(r['negatives']) == 7
(H / 'outputs').mkdir(exist_ok=True); q = H / 'outputs/result_06.json'; b = json.dumps(r, indent=1).encode(); q.exists() and q.read_bytes() != b and sys.exit('another result_06.json stands there'); q.write_bytes(b); assert f'{hashlib.sha256(b).hexdigest()}  ' in raw, 'the saved result is not the file on 118'
N = {'S0': '原生 S0', 'D': '删除 D', 'R': '替换 R', 'O': '次序对照 O', 'all': '合计'}; L = []
m = '| 动作 | 行数 | 窗数 | 逐位相同的行 | 超过 1e-3 m 的行 | 超过 1e-3 m 的窗 | 首选不同的行 | 最大差 | 分数最大差 | 出处 |\n|---|---|---|---|---|---|---|---|---|---|\n'; w = '| 动作 | 50% | 90% | 99% | 99.9% | 99.99% | 最大 | 超过 1 cm 的行 | 超过 10 cm 的行 | 超过 1 m 的行 |\n|---|---|---|---|---|---|---|---|---|---|\n'
for (k, zh), t in zip(N.items(), ('C40', 'C41', 'C42', 'C43', 'C44')):
    v = r['types'][k]; a = v['first_choice_mean30_quantiles_m']; o = v['first_choice_mean30_over']
    L.append(f"TYPE {k} rows {v['rows']} windows {v['windows']} bitwise {v['bitwise_equal']} over3_rows {v['over_1e3_rows']} over3_windows {v['over_1e3_windows']} choice {v['other_first_choice_rows']} max {v['max_m']!r} score {v['max_score']!r} q {' '.join(repr(a[x]) for x in a)} over {' '.join(str(o[x]) for x in o)}")
    m += f"| {zh} | {v['rows']:,} | {v['windows']:,} | {v['bitwise_equal']:,} | {v['over_1e3_rows']:,} | {v['over_1e3_windows']:,} | {v['other_first_choice_rows']:,} | {up(v['max_m'])} m | {up(v['max_score'])} | [{t}] |\n"
    w += f"| {zh} | " + ' | '.join(f'{up(a[x])} m' for x in ('0.5', '0.9', '0.99', '0.999', '0.9999', '1')) + f" | {o['1e-2']:,} | {o['1e-1']:,} | {o['1']:,} |\n"
TB = F + r'outputs\TABLES_06.txt'; P(TB).write_bytes(('\n'.join(L) + '\n').encode()); print('\n'.join(L)); esc = lambda x: re.escape(x).replace('\\ ', ' ').replace('\\-', '-')
c = [sha('C01', D75), sha('C02', D81), sha('C03', D87), sha('C04', V1), sha('C05', A1), sha('C06', W4), out('C10', S, r'^COMPARE_END 0 '), sha('C11', F + r'code\compare_main_133.py'), out('C12', S, r'^ .bin_sha256.: .0b6793ba148d5e2427f713808c79aa84b73b4925d79c6be031c4ccbd14a7677d.,$'), out('C13', S, r'^  .\w+.: .fails as required.,?$', 7),
     sha('C14', F + r'scripts\compare118_06_01.sh'), out('C15', R + 'cl1187_after06_real_02', r'^REAL_ROWS PASS exit 0 '), sha('C16', F + r'outputs\result_06.json'), out('C17', S, r'^[0-9a-f]{64}  \S+/out/over\.csv$'),
     line('C20', A1, '每一行与该种子正式账本的 S0 比较'), line('C21', V1, 'S0 取该种子正式账本里的原生输出'), line('C22', V1, '**ρ(δ) = P̄(δ) ÷ H̄**'), line('C23', V1, 'ρ 的分母：同一颗种子、同一批评估窗口、同一单位的场景等权 H̄'), line('C24', V1, '窗口级 P_w(δ) 与 H_w 的 Spearman'), line('C25', W4, '4. **候选数对齐版**'), line('C26', W4, '闸 V 仍是逐位一致，范围是账本里存的 N2 动作字段'), line('C27', W4, 'N2 零幅全账本逐动作逐位一致'),
     line('C28', V1, '= 原账本的最优替换在扰动后账本里的收益'), line('C29', V1, 'T_B = 以 B 为目标的两个定向跨种子迁移比的平均'), out('C30', B + r'dense_n1zero118\TOTALS_CL1077_01.txt', r'^SEED 2026100[678] .* rows 2996460 bitwise_equal_118_S0 2996460 ', 3), line('C31', D93, '主账本三颗约 12-15 凌晨 4 点做完'), line('C32', W4, '在第 8 节规定的每颗种子唯一的一次读取里，真值留在该进程的内存中'), sha('C33', D92), sha('C34', D93), sha('C35', B + r'dense_subset118\DELIVERY_CL1187_118_SUBSET_01M_PACKAGE_20261214.md'), line('C36', A3, '取另外两颗来源种子 A、C 在各自**原账本**的逐窗赢家'),
     *(out(t, TB, '^' + esc(x) + '$') for t, x in zip(('C40', 'C41', 'C42', 'C43', 'C44'), L)), 'N01 | nocode | 本会话的设计、动作和没有做的事；如实列出', 'N02 | nocode | 由上面几行和条文推出的判断与建议']
assert not bad, bad
body = (H / 'template_06.md').read_bytes().decode('utf-8').replace('\r\n', '\n')
for k, v in (('CONCLUSION', Path(concl).read_bytes().decode('utf-8').replace('\r\n', '\n').strip()), ('TABLE_MAIN', m.rstrip()), ('TABLE_QUANTILES', w.rstrip())): assert body.count(f'@@{k}@@') == 1; body = body.replace(f'@@{k}@@', v)
acc = [('READ', 'pc', '\\'.join(d.split('\\')[:2])) for d in (D75, D81, D87, D92, D93, V1, A3, W4)] + [('READ', 'pc', B[:-1]), ('WRITE', 'pc', B + '*'), ('WRITE', '118', '/home/thsxw/dense_main118_20261214'), ('WRITE', '118', '/home/thsxw/dense_checks118_20261214'), ('READ', '118', '/home/thsxw/dense_n1zero118_20261213'), ('READ', '118', '/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay'), ('READ', '118', '/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1')]
tail = '```access\n' + '\n'.join(f'{a:<6} | {h:<3} | {p}' for a, h, p in acc) + '\n```\n\n```claims\n' + '\n'.join(c) + '\n```\n'
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used and body.count('@@TAIL@@') == 1
body = body.replace('@@TAIL@@', tail); assert '@@' not in body; Path(dest).open('xb').write(body.encode('utf-8')); print('sha256', hashlib.sha256(body.encode('utf-8')).hexdigest())
