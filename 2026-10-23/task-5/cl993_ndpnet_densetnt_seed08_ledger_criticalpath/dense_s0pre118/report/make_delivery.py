"""Fill CHECKS and append access and claims blocks. Usage: <python> -B make_delivery.py <checks section .md> <out .md (new)>
Every tag is checked against its file here before the gate sees it; tags must be used and defined."""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; S = H.parent; CP = S.parent; T5 = CP.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'
CMP, JOB, TOP, TOP2 = r'dense_s0pre118\S0PRE_COMPARE_01.txt', r'dense_s0pre118\runs\job.log', r'dense_s0pre118\COUNT_TOP_MODE_01.txt', r'dense_s0pre118\COUNT_TOP_MODE_02.txt'
NC = r'cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md'
A04 = r'cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md'
def path(rel, root): return (CP if root == B else T5) / rel.replace('\\', '/')
def out(tag, rel, rx, n, root=B):
    assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, path(rel, root).read_text(encoding='utf-8'), re.M)); assert got == n, (tag, got, rx)
    return f'{tag} | output | {root}{rel} | regex {rx} | exactly {n}'
def line(tag, rel, n, text, root=B):
    assert '"' not in text and '|' not in text, tag
    assert text in path(rel, root).read_text(encoding='utf-8').splitlines()[n - 1], (tag, n)
    return f'{tag} | line | {root}{rel} | {n} | contains "{text}"'
def sha(tag, rel, root=B): return f'{tag} | sha | {root}{rel} | {hashlib.sha256(path(rel, root).read_bytes()).hexdigest()}'
T = 'T5\\'
def values(seed, over, over5, q50, q90, q99, q999, mx, score):
    return (rf'^VALUES {seed} ..windows.: 5858, .bitwise_equal.: 0, .over.: ..0\.001.: {over}, .0\.0001.: {over}, .1e-05.: {over5}., .top_differs.: 0, .gate_R_fail.: {over}, '
            rf'.xy_quantiles_m.: ..0\.5.: {q50}\d*e-06, .0\.9.: {q90}\d*e-06, .0\.99.: {q99}\d*e-05, .0\.999.: {q999}, .1\.0.: {mx}\d*., .score_max.: {score}')
c = [out('C01', CMP, r'^SELF 20261006 two processes on 118 ..rows.: 5858, .bitwise_equal.: 5858, .max_abs_m.: 0\.0.$', 1),
     out('C02', CMP, values(20261006, 4, 467, r'3\.597', r'7\.823', r'1\.5259', r'2\.3449\d*e-05', r'5\.4738', r'0\.79506'), 1),
     out('C03', CMP, values(20261007, 16, 474, r'3\.774', r'8\.583', r'1\.5260', r'1\.6708\d*', r'4\.8824', r'0\.84941'), 1),
     out('C04', CMP, values(20261008, 28, 508, r'3\.337', r'8\.973', r'1\.9072', r'3\.0683\d*', r'8\.9595', r'0\.44732'), 1),
     line('C05', A04, 211, '最大绝对差 ≤ 1e-3 m 且 Top-1 相同，模态概率的最大差照报。闸 V 仍是逐位一致', T),
     out('C06', TOP, r'^SEED 20261006 over_1e-3 4 max_m 5\.47 top_mode_over_1e-3 2 top_mode_max_m 0\.453 windows_with_L>0 3 N1_zero_rows_in_them 3348 ', 1),
     out('C07', TOP, r'^SEED 20261007 over_1e-3 16 max_m 4\.88 top_mode_over_1e-3 7 top_mode_max_m 1\.487 windows_with_L>0 7 N1_zero_rows_in_them 8742 ', 1),
     out('C08', TOP, r'^SEED 20261008 over_1e-3 28 max_m 8\.96 top_mode_over_1e-3 14 top_mode_max_m 0\.505 windows_with_L>0 13 N1_zero_rows_in_them 12958 ', 1),
     out('C09', TOP2, r'^OVERLAP 06&07 0 06&08 0 07&08 0 all distinct windows 48$', 1),
     line('C10', NC, 32, 'N1：收益 = J_w(S0) − J_w(扰动后的输入)，S0 取该种子正式账本里的原生输出', T),
     line('C11', NC, 32, '用它自己的 S0′ 算 D′ = J(S0′) − J(·)，不与正式账本的 S0 混用', T),
     line('C12', NC, 43, '幅度、打分、聚合、报告的量与 N1 相同', T),
     line('C13', A04, 207, '定义、幅度、随机流、要报告的量与读法，照噪声对照登记 v1.0 冻结版', T),
     line('C14', r'contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md', 70, 'A04 items 9–10 use their specified noise products'),
     line('C15', r'cl436_womd_reader_implementation\code\womdr\noise.py', 351, "g = sc['J'][0] - J", T),
     out('C16', TOP2, r'^SEED 20261006 L>0_and_top_mode_over_1e-3 1 ', 1), out('C17', TOP2, r'^SEED 20261007 L>0_and_top_mode_over_1e-3 3 ', 1),
     out('C18', TOP2, r'^SEED 20261008 L>0_and_top_mode_over_1e-3 8 ', 1), out('C19', CMP, r'^OVER 2026100[678] ', 48),
     sha('C20', r'dense_s0pre118\S0PRE_COMPARE_01_windows.csv'), out('C21', CMP, r'^(?:KEYS )2026100[678] PASS$', 3), out('C22', CMP, r'^IDENTITY 2026100[678] PASS$', 3),
     out('C23', CMP, r'^NEGATIVE .* fails as required', 13), out('C24', JOB, r'^DRYRUN PASS$', 1),
     out('C25', JOB, r'^PASS negative: weight 08 as seed 07: observed AssertionError expected AssertionError$', 1),
     out('C26', JOB, r'^SMOKE_VS \w+ bitwise_equal 2 of 2 max_abs_m 0\.0$', 2), out('C27', JOB, r'RUN_END s0_0\w+ rc=0 N0_RESULT ..S0_0.: ..rows.: 5858, ', 4),
     out('C28', JOB, r'^VERSIONS .* numpy 2\.2\.6 torch 2\.11\.0\+cu128 cuda 12\.8 cudnn 91900 ', 1)]
for tag, s in (('C29', 20261006), ('C30', 20261007), ('C31', 20261008)):
    c.append(out(tag, rf'dense_x118\records\s0pre_fetch133_{s}.txt', r'^LOCAL_STREAM rows 5858 sha256 \w{64}$', 1))
c += [out('C32', r'dense_x118\records\s0pre_fetch133_20261008.txt', r'/var/tmp/thsxw_dense08_root_20261211/checkpoints/densetnt/20261008/last\.pt', 1),
      out('C33', JOB, r'^/ +102068486144$', 1), out('C34', r'n0_entry\records\n1zero_launch118_02.txt', r'SHARD_START pc_a .* free 91214184448$', 1),
      out('C35', r'n0_entry\records\space118_01.txt', r' aeon .*/cargo build ', 2),
      sha('C36', r'dense_s0pre118\tools\compare_s0.py'), sha('C37', r'dense_s0pre118\PLAN_DIGESTS_02_compare.txt'),
      sha('C38', r'dense_s0pre118\ACCEPTANCE_PLAN_S0PRE118.md'), sha('C39', r'dense_s0pre118\S0PRE_COMPARE_01.txt'), sha('C40', r'dense_s0pre118\runs\job.log'),
      'N01 | nocode | 本会话由条文和上表推出的判断，不是测量', 'N02 | nocode | 本会话自己的动作说明；服务器记录都在 n0_entry\\records 和 dense_x118\\records']
exec(compile((H / 'checks_claims.py').read_text(encoding='utf-8'), 'checks_claims.py', 'exec'))
body = (H / 'template.md').read_bytes().decode(); assert '\r' not in body and body.count('@@CHECKS@@') == 1
body = body.replace('@@CHECKS@@', Path(sys.argv[1]).read_bytes().decode().strip())
body += ('## 8. 文件\n\n- 验收计划 [C38]，先于第一次运行记摘要。比对脚本 [C36]，摘要先于取行记下 [C37]。\n- 比对输出 [C39]；118 作业日志（含空跑全文、四遍运行）[C40]。\n\n')
body += ('```access\nREAD   | pc  | ' + B[:-1] + '\nWRITE  | pc  | ' + B + '*\nREAD   | pc  | T5\\cl275_noise_controls_v0_2\nREAD   | pc  | T5\\cl428_womd_addendum04_freeze\n'
         'READ   | pc  | T5\\cl436_womd_reader_implementation\n```\n\n```claims\n' + '\n'.join(sorted(c)) + '\n```\n')
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CKN]\d\d)\]', body))
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags))
Path(sys.argv[2]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
