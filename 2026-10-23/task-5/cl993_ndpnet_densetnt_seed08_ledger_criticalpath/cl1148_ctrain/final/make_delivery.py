"""Build the final C-train delivery; every claim is checked here first. Usage: make_delivery.py <out .md (new)>"""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parents[1]; T5 = CP.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'; R = B + r'n0_entry\records' + '\\'; X = R + 'cl1148_collect_01'; Y = R + 'cl1148_ref_05'
P = lambda rel: T5 / rel[3:].replace('\\', '/')
def out(tag, rel, rx, n=1):
    rx = rx.strip(); assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, P(rel).read_text(encoding='utf-8', errors='replace'), re.M)); assert got == n, (tag, got)
    return f'{tag} | output | {rel} | regex {rx} | exactly {n}'
digest = lambda rel: hashlib.sha256(P(rel).read_bytes()).hexdigest(); sha = lambda tag, rel: f'{tag} | sha | {rel} | {digest(rel)}'
rec = P(X).read_text(encoding='utf-8'); names = [f'C_TRAIN_{m}_{s}{e}' for m in ('densetnt', 'ndpnet') for s in (20261006, 20261007, 20261008) for e in ('.npz', '_META.json')]
dig = {n: re.search(rf'^([0-9a-f]{{64}})  {re.escape(n)}$', rec, re.M).group(1) for n in names}
A75 = r'T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path\APPROVAL_CL1175_118_DENSE_MAIN_REWRITE_AND_CTRAIN_RESUME_BY_SHA.md'
c = [sha('C01', r'T5\cl1148_dispatch_ctrain_table_densetnt_ndpnet_118\DISPATCH_CL1148_CTRAIN_TABLE_DENSETNT_NDPNET_118.md'), sha('C02', r'T5\cl1167_approval_118_ctrain_full_waiter_by_sha' + '\\' + next(p.name for p in P(r'T5\cl1167_approval_118_ctrain_full_waiter_by_sha').glob('APPROVAL*.md'))), sha('C03', A75), sha('C04', r'T5\cl1179_approval_118_ctrain_ndp_resume_04_by_sha\APPROVAL_CL1179_118_CTRAIN_NDP_RESUME_04_BY_SHA.md'),
     out('C10', X, r'^2026-12-14T13:45:42\+08:00 ALL_END densetnt rc=0 ndpnet rc=0 tables rc=0; nothing else is started$')]
c += [out(f'C{20 + i}', X, rf'^{dig[n]}  {re.escape(n)}$') for i, n in enumerate(names)]
c += [sha('C33', B + r'cl1148_ctrain\final\TABLE_DIGESTS_01.txt'), out('C32', X, r'^C_TRAIN_\w+\.(npz)?(json)? \d+ -r--------$', 12), out('C40', X, r'^RECOMPUTE (densetnt)?(ndpnet)? 2026100[678] cuts PASS values PASS records 31736$', 6), out('C41', X, r'^FORMAT PASS$', 6), out('C42', X, r'^SILENCE PASS files 70 lines 1920$'), out('C43', X, r'^logged against now: same 600 of 600$'), out('C44', X, r'^PRED files 600 list sha256 0f7b64b45ffe06b8213e7c38f0c244b46770dc7e29b322d8786500b91f1b1818$'),
      out('C45', X, r'^START_CHECK densetnt 2026100[678] PASS records 66 same_choice 66 within_1cm 6[56]$', 6), out('C46', X, r'^START_CHECK ndpnet 2026100[678] PASS records 66 same_choice 66 within_1cm 66$', 3), out('C47', X, r'^LAST_ROOT training-00994 2026100[678] PASS records 66 same_choice 66 within_1cm 66 six modes: records over 1e-4 m 0 largest m (4\.88)?(3\.96)?(4\.58)?e-05$', 3), out('C48', X, r'^2026-12-14T13:45:42\+08:00 CHECK2 \[--other-seed\] rc=1$'), out('C49', X, r'^2026-12-14T13:45:44\+08:00 CHECK2 \[--other-root training-00218\] rc=1$'),
      out('C50', X, r'^TABLE (densetnt)?(ndpnet)? 2026100[678] records 36854 selected 36854 used 31736$', 6), out('C51', X, r'^PER_STRATUM 3174 3173 3174 3173 3174 3173 3174 3173 3174 3174$', 6), out('C52', X, r'^V0_USED 1642 2759 2822 2508 2537 2181 2164 1777 1644 1500 1388 1361 958 967 863 1122 673 832 543 582 761 17 17 16 13 8 16 14 15 19 17$', 6),
      out('C53', X, r'^FORWARD densetnt files 300 records 110562 forward_min 21\.4 ms_mean 11\.6 '), out('C54', X, r'^FORWARD ndpnet files 300 records 110562 forward_min 63\.7 ms_mean 34\.6 '), out('C55', X, r'^2026-12-14T13:45:03\+08:00 STEP table_densetnt_20261006 start 1 '),
      out('C60', X, r'^START_CHECK ndpnet 2026100(6 FAIL records 66 same_choice 66 within_1cm 58)?(7 FAIL records 66 same_choice 65 within_1cm 56)?(8 FAIL records 66 same_choice 63 within_1cm 57)?$', 3), out('C61', Y, r'^START_CHECK ndpnet 2026100[678] PASS records 66 same_choice 66 within_1cm 66$', 3), out('C62', R + 'cl1148_diag_07', r'^records where a search meets its cap 14'), out('C63', B + r'cl1147_118_abd\outputs\NUMBERS_ABD_01.txt', r'^A \d+ rows 5858 bitwise_equal 0 ', 3),
      out('C70', X, r'^PACK_ONLY training-\d+ scene ', 10), f'C71 | line | {A75} | 21 | contains "10 条只有包能看出无效的记录，我接受，验收时列出"', sha('C80', X), sha('C81', Y), sha('C82', B + r'cl1148_ctrain\ACCEPTANCE_PLAN_CL1148.md'), sha('C83', B + r'cl1148_ctrain\code_07\full_job.sh'), sha('C84', B + r'cl1179_checks\code\check_last_root.py'),
      'N01 | nocode | 本会话这次的动作、设定和说明；如实列出', 'N02 | nocode | 由上面几行推出的判断']
assert '10 条只有包能看出无效的记录，我接受，验收时列出' in P(A75).read_text(encoding='utf-8').splitlines()[20]
body = (H / 'template.md').read_bytes().decode(); assert '\r' not in body and body.count('@@TAIL@@') == 1
for i, n in enumerate(names): assert f'{dig[n][:12]}… [C{20 + i}]' in body, n  # the table against the record
for m in re.finditer(r'^PACK_ONLY training-(\d+) scene (\w+) ego (\d+) actors .*? \[\((\d+), np\.int64\(\d+\), \[([\d, ]+)\]\)\]', rec, re.M): assert '| ' + ' | '.join((*m.groups()[:4], m.group(5).replace(', ', '、'))) + ' |' in body, m.group(0)
v0 = re.search(r'^V0_USED (.*)$', rec, re.M).group(1).replace(' ', '、'); assert v0 in body and sum(map(int, v0.split('、'))) == 31736
tail = '```access\nREAD   | pc  | T5\\cl1148_dispatch_ctrain_table_densetnt_ndpnet_118\nREAD   | pc  | T5\\cl1167_approval_118_ctrain_full_waiter_by_sha\nREAD   | pc  | T5\\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path\nREAD   | pc  | T5\\cl1179_approval_118_ctrain_ndp_resume_04_by_sha\nREAD   | pc  | ' + B[:-1] + '\nWRITE  | pc  | ' + B + '*\nWRITE  | 118 | /home/thsxw/cl1148_ctrain\nWRITE  | 118 | /mnt/renegade/thsxw/cl1148_ctrain\n```\n\n```claims\n' + '\n'.join(c) + '\n```\n'
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used
body = body.replace('@@TAIL@@', tail); Path(sys.argv[1]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
