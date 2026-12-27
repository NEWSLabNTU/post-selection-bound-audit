"""Build the CL1148 delivery from template.md; every claim is checked here before it is written. Usage: python -B make_delivery.py <out .md (new)>"""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parent; T5 = CP.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'
P = lambda rel: T5 / rel[3:].replace('\\', '/')
def out(tag, rel, rx, n=1):
    assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, P(rel).read_text(encoding='utf-8', errors='replace'), re.M)); assert got == n, (tag, got)
    return f'{tag} | output | {rel} | regex {rx} | exactly {n}'
def line(tag, rel, text):
    assert '|' not in text and '"' not in text, tag
    hit = [i for i, x in enumerate(P(rel).read_text(encoding='utf-8', errors='replace').splitlines(), 1) if text in x]; assert len(hit) == 1, (tag, hit)
    return f'{tag} | line | {rel} | {hit[0]} | contains "{text}"'
sha = lambda tag, rel: f'{tag} | sha | {rel} | {hashlib.sha256(P(rel).read_bytes()).hexdigest()}'
I = B + 'cl1148_ctrain\\'; R = B + 'n0_entry\\records\\'; K = I + r'outputs\NUMBERS_CL1148_01.txt'; HE = I + r'outputs\HOST_EFFECT_03.txt'; RO = I + r'outputs\ROUNDING_EFFECT_01.txt'; T3 = R + 'cl1148_read_03c'; T3A = R + 'cl1148_read_03a'; T2 = R + 'cl1148_read_02f'; W = I + r'outputs\TEST_WAIT_FULL_02.txt'; CK = R + 'cl1148_check_full_01'
A4 = B + r'contract_r3\cl1060_clone_transport_probe\push55_2026-11-20\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md'; CO = B + r'contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md'; CL = r'T5\cl268_womd_training_ego_bias\SPEC_CL268_v1_1.md'
RS = B + r'contract_r3\cl1060_clone_transport_probe\push56_2026-11-20\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_1.md'
c = [r'C01 | sha | T5\cl1148_dispatch_ctrain_table_densetnt_ndpnet_118\DISPATCH_CL1148_CTRAIN_TABLE_DENSETNT_NDPNET_118.md | ed6df4ae6f1c0aa3a764e6db3bf491cc54de97f709fe59d59dd0d7c2ebdaf7a4', sha('C10', I + r'scripts\arm118_full_02.sh'),
     out('C11', K, r'^TIME densetnt forwards 110562 per_s 77\.9 input_ms 1\.8 minutes 25 twice_as_slow_minutes 50 '), out('C12', K, r'^TIME ndpnet forwards 110562 per_s 34\.69 input_ms 4\.3 minutes 56 twice_as_slow_minutes 112 '),
     out('C13', T3A, r'^COUNT roots 100 scenes 48287 centers 387903 ego 36854 selected 36854 used 31736$'), out('C14', K, r'^STRATA about 3173 to 3174 records each$'), out('C15', T3A, r'^COUNT_LISTS_AGREE membership, three orders, pack keys PASS$'),
     out('C16', K, r'^CL268_PER_ROOT roots 100 same_ego_count 100 differs 0 missing 0$'), out('C17', K, r'^NEGATIVE center list as the ego list: roots with another count 100$'), out('C18', K, r'^FORWARDS per_model 110562 '), out('C19', K, r' full_estimate_GB 1\.64$'),
     sha('C20', B + r'dense_s0pre118\S0PRE_COMPARE_01.txt'), out('C21', CK, r'^  free 47732404224; '), out('C22', K, r'^S0_118_133 windows_over_1e-3_any_mode 4 16 28 top_differs 0 0 0 '),
     out('C23', K, r'^HOST cells 1740 over_1mm 12 largest_mm 7\.84 largest_over_sampling_error 0\.261$'), out('C24', HE, r'^NEGATIVE .* seen$', 3), out('C25', K, r'^COORD used records with .xy. from 16384 m 393 below 31343 share_pct 1\.24$'),
     out('C26', RO, r'^ROUNDING 20261006 as_recorded largest_point_change_m 2\.1e-03 largest_median_change_m 1\.3e-03 '),
     line('C30', A4, '偏差表在 WOMD 训练集的自车记录上拟合'), line('C31', CL, '一条 H5 记录属于 TR_W，当且仅当它的 `center_objects_id` 等于同一 `scenario_id` 的场景的 `sdc_id`'), line('C32', CO, "Needs the seed's actual training-SDC error table and speed cuts, not the center manifest"),
     line('C33', A4, '只用 v0 ≥ 0.5 m/s 的训练记录'), line('C34', CL, '入选条件与读取顺序'), line('C35', CO, "Native Top-1 is the first maximum of each action's stored scores"), line('C36', A4, '每颗种子用自己的模型在训练记录上的误差 e'), line('C37', CO, 'translate by raw20 SDC and rotate to x forward/y left'),
     line('C38', A4, '层号 = 不大于 v0 的切点个数（`cl243_core.decile_cuts`'), line('C39', A4, '表里任何一层的训练记录不足 5 条'), line('C40', A4, '执行方只回报记录数、v0 的分布与文件 SHA'), line('C41', RS, 'read the immutable external CorrectionTable'),
     sha('C50', I + r'code\ego_arrays.py'), line('C51', A4, '另加位移残差 u = y'), line('C52', CO, 'literal probability-weighted-mean version is unavailable under P7'),
     out('C60', T3, r'^PRED (?:densetnt)?(?:ndpnet)? 2026100[678] training-00008 records 66 ', 6), out('C61', T3, r'^WEIGHT_OK ', 6), out('C62', T3, r'^CHECK (?!pairing)\w+ PASS$', 7), out('C63', T3, r'^RECOMPUTE \w+ 2026100[678] cuts PASS values PASS records 59$', 6), out('C64', T3, r'^FORMAT PASS$', 6),
     out('C65', T3, r'^ITEM \w+ PASS ', 42), out('C66', T3, r'^JOB_END must_fail PASS cases failed 0$'), out('C67', T3, r'^SILENCE PASS files 44 lines 113$'), 'C68', out('C69', T3A, r'^SECONDS 153$'), sha('C70', I + r'scripts\yield118_full_02.sh'),
     out('C71', W, r'^PASS ', 27), out('C72', W, r'^RESULT PASS cases failed 0$'), out('C73', R + 'cl1148_rehearse_04', r'^2026-12-14T01:59:03\+08:00 CHECK_ONLY$'), out('C92', R + 'cl1148_rehearse_04', r'^ROUTE roots 100 member rows 387903 .* same_file_as_trial_03 True$'),
     *(sha(f'C{n}', I + f) for n, f in ((74, r'code\wait_full.sh'), (75, r'code\full_job.sh'), (76, r'code\ego_arrays.py'), (77, r'code\ctrain_lib.py'), (78, r'code\forward_train.py'), (79, r'code\dense_input.py'), (80, r'code\build_table.py'), (81, r'code\recompute_table.py'), (82, r'code\check_format.py'),
                                        (83, r'code\check_silence.py'), (84, r'code\start_check.py'), (85, r'code\must_fail.py'), (86, r'code\trial_job.sh'), (87, 'ACCEPTANCE_PLAN_CL1148.md'), (88, 'PLAN_DIGESTS_CL1148_04.txt'), (89, r'scripts\progress118_full_02.sh'))), sha('C90', R + 'cl1148_count_json_03'),
     line('C91', r'T5\cl429_womd_train_tables\REPORT_CL429.md', '记录 36,854 条；v0 ≥ 0.5 m/s 的 31,736 条'),
     'N01 | nocode | 本会话这次的动作、自修清单和各行的说明；如实列出', 'N02 | nocode | 由实测数或登记条文推出的判断和建议，不是测量结果', 'N03 | nocode | 没有做过、没有找到或没有验到的事']
# the six predictions of run 02 and run 03 carry the same digests
d = [sorted(re.findall(r'^PRED (\w+ \d+) \S+ records 66 .* sha256 ([0-9a-f]{64})$', P(R + n).read_text(encoding='utf-8'), re.M)) for n in ('cl1148_read_02e', 'cl1148_read_03c')]; d0 = sorted(set(d[0])); assert d0 == d[1] or (len(d[1]) == 6 and set(d[0]) <= set(d[1])), d
f = I + r'outputs\SAME_PREDICTIONS_01.txt'; t = f'runs 02 and 03: predictions compared {len(d0)} of 6, digests equal {sum(x in d[1] for x in d0)}\n'
if not P(f).exists(): P(f).write_text(t)
assert P(f).read_text() == t; c[c.index('C68')] = out('C68', f, r'^runs 02 and 03: predictions compared 6 of 6, digests equal 6$')
tail = '```access\nREAD   | pc  | T5\\cl1148_dispatch_ctrain_table_densetnt_ndpnet_118\nREAD   | pc  | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\nREAD   | pc  | T5\\cl268_womd_training_ego_bias\nREAD   | pc  | T5\\cl429_womd_train_tables\nWRITE  | pc  | ' + I + '*\nWRITE  | pc  | ' + R + '*\nWRITE  | 118 | /home/thsxw/cl1148_ctrain\nWRITE  | 118 | /mnt/renegade/thsxw/cl1148_ctrain\n' \
       + ''.join(f'READ   | 118 | {x}\n' for x in ('/mnt/renegade/ndpnet_densetnt_dense_packs_20261202', '/mnt/renegade/thsxw', '/home/thsxw/ndpnet_womd_prep_20261202', '/home/thsxw/ndpnet_densetnt_dense_linux_20261202', '/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202', '/home/thsxw/cl820', '/home/thsxw/cl1147_118_abd')) + '```\n\n```claims\n' + '\n'.join(c) + '\n```\n'
body = (H / 'template.md').read_bytes().decode(); assert '\r' not in body and body.count('@@TAIL@@') == 1
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CNP]\d\d)\]', body)); assert len(tags) == len(c), len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used
body = body.replace('@@TAIL@@', tail)
Path(sys.argv[1]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
