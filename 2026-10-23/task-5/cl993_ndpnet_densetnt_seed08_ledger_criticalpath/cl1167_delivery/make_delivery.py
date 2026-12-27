"""Build the CL1167 delivery from template.md; every claim is checked here before it is written. Usage: python -B make_delivery.py <out .md (new)>"""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parent; T5 = CP.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'; R = B + 'n0_entry\\records\\'; M = B + 'dense_main118\\'; G = B + 'cl1167_ndp_repeat243\\'; L = 'T5\\cl131_post_seed2_tools\\phase_b\\ssh_log\\'; N = B + r'cl1167_delivery\NUMBERS_01.txt'; Z = B + 'dense_n1zero118\\'
P = lambda rel: T5 / rel[3:].replace('\\', '/')
def out(tag, rel, rx, n=1):
    rx = rx.strip()   # the gate does the same
    assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, P(rel).read_text(encoding='utf-8', errors='replace'), re.M)); assert got == n, (tag, got)
    return f'{tag} | output | {rel} | regex {rx} | exactly {n}'
def line(tag, rel, k, text):
    got = P(rel).read_text(encoding='utf-8', errors='replace').split('\n')[k - 1]; assert text in got and '"' not in text, (tag, 'line')
    return f'{tag} | line | {rel} | {k} | contains "{text}"'
digest = lambda rel: hashlib.sha256(P(rel).read_bytes()).hexdigest()
sha = lambda tag, rel: f'{tag} | sha | {rel} | {digest(rel)}'
D = r'T5\cl1081_dense_n1_baseline_reading_and_host_measure\DISPATCH_CL1081_DENSE_N1_BASELINE_AND_HOST_MEASURE.md'; CT = B + 'cl1148_ctrain\\'; J = M + r'outputs\test_main_job_05.txt'
S = lambda tag, s, r, w, m: out(tag, Z + 'TOTALS_CL1077_01.txt', rf'^SEED {s} .* rows 2996460 bitwise_equal_118_S0 2996460 gate_R failing_rows {r} failing_windows {w} top_differs 0 max_m {m} ')
c = [sha('C01', r'T5\cl1167_approval_118_ctrain_full_waiter_by_sha\APPROVAL_CL1167_118_CTRAIN_FULL_BY_SHA_AND_243_NDPNET_REPEAT.md'), line('C02', D, 27, '118 上正幅 N1、N1b 的正式产出现在不放行。判据不改，也不把基准换成 118 自己的零幅臂'),
     line('C03', r'T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md', 32, 'S0 取该种子正式账本里的原生输出'), line('C04', r'T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md', 211, '最大绝对差 ≤ 1e-3 m 且 Top-1 相同，模态概率的最大差照报。闸 V 仍是逐位一致'),
     line('C05', B + r'contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md', 102, 'Noise production follows main-ledger production'),
     line('C10', B + 'DELIVERY_DENSE08_LEDGER_FINAL_20261213.md', 13, '08 主账本在 133 上于 2026-12-13T11:54:23 正常结束，退出码 0'), sha('C11', B + 'DELIVERY_N0_ENTRY_R4_20261213.md'),
     S('C12', 20261006, 3348, 3, r'5\.4738'), S('C13', 20261007, 8742, 7, r'3\.9133'), S('C14', 20261008, 12958, 13, r'7\.2251'), out('C15', B + r'dense_s0pre118\S0PRE_COMPARE_01.txt', r'^VALUES 2026100[678] .*windows.: 5858, .bitwise_equal.: 0, ', 3),
     sha('C16', B + 'DELIVERY_CL1081_DENSE_HOST_DIFF_20261213.md'), out('C17', R + 'noise_ready118_02.txt', r'^KIND R rows 53723 over_1e-3_m 67 top_flips 0 '), out('C18', Z + 'FACTS_CL1077_01.txt', r'^RECEIPTS .* 36 of 36; bytes in all 29752688640$'),
     out('C19', R + 'cl1167_rehearse_end_02', r'^2026-12-14T11:53:07\+08:00 JOB_END lanes rc 9 9 shards done 0 of 36 total rc=not_run '),
     out('C20', N, r'^MAIN forwards_per_seed 3299254 three 9897762 per_s_per_card 132\.47 hours_per_seed_two_cards 3\.46 hours_three 10\.38 minutes_per_shard 69$'), out('C21', M + r'outputs\test_total_main_01.txt', r"^PASS good exit 0 \[\] .*'rows': 3299254. fails as required *$"),
     out('C22', J, r'^RESULT PASS cases failed 0$'), out('C23', N, r'^DISK .* GB_per_seed 10\.92 to 11\.57 GB_three_high 34\.72 free_1129_GB 79\.18 free_1151_GB 55\.53 swing_GB 23\.66 four_shards_GB 3\.86 above_line_30_GB 25\.53 seeds_that_fit 2\.21$'), out('C24', J, r'^PASS 21_one_failure_is_tried_again'), out('C37', J, r'^PASS 23_a_failed_check_is_not_tried_again'),
     out('C25', B + r'cl1147_118_abd\outputs\NUMBERS_ABD_01.txt', r'^CTRAIN_NDPNET estimate minutes 67 '), out('C26', N, r'^WALK runs 5 windows 95 rows 58756 keys values identity good$'),
     out('C27', R + 'cl1167_checker_walk_01', r'^CASE \w+ exit 2 CHECK_MAIN ', 4), out('C28', R + 'cl1167_checker_walk_02', r'^CASE (?:same exit 0)?(?:bit exit 3)? CHECK_MAIN ', 2), out('C29', M + r'outputs\test_total_main_01.txt', r'^PASS \w+ exit [02] ', 6),
     out('C30', R + 'cl1148_full_read_01', r'^2026-12-14T11:14:15\+08:00 STEP_EXIT common 8 STOP 8 training-00008: checks failed, nothing written$'), out('C31', R + 'cl1148_full_read_01', r'^2026-12-14T11:14:23\+08:00 ALL_END densetnt rc=8 ndpnet rc=8 tables rc=not_run; '),
     out('C32', R + 'cl1148_dry_02', r'^CASE \w+ PASS', 15), out('C33', N, r'^DRY roots 100 records 36854 selected 36854 .* actors_invalid_with_size 396 actors_negative_size 1 .* records_only_the_pack_shows_it 10 records_limit_over_2mm 133 seconds_118 35 largest_limit_um 8067$'),
     out('C34', R + 'cl1148_diag_04', r'^  actor 19 frame 12 col 22 pack -0\.6470980644226074 store 0\.6470980644226074$'), out('C35', R + 'cl1148_diag_03', r'^FUTURE training-00(?:885)?(?:348)?(?:351)? largest difference .* spacing of float32 there \[', 3),
     out('C36', R + 'cl1167_rehearse_end_02', r'^[01], \d\d MiB, 0 %$', 2), out('C40', L + r'7704_10.4.42.243\stdout.txt', r'^2026-12-14T11:28:46\+08:00 RUN_START a_smoke_112846 free card MiB 21878 .* apps \[2597948, 10198 MiB;\]$'),
     out('C41', L + r'7721_10.4.42.243\stdout.txt', r'writes_outside.: \[\], .reads_outside.: \[\]\}$'),
     out('C42', L + r'7704_10.4.42.243\stdout.txt', r'^SOURCES files 56 different or missing 0 '), out('C43', G + r'outputs\test_compare_formal_02.txt', r'^PASS \w+ exit [02] ', 4), out('C44', G + r'records\relay_weights_01.txt', r' RELAY_DONE 4 files$'),
     out('C45', L + r'7726_10.4.42.243\stdout.txt', r'^a_20261006_p1_t1 1707$'), out('C46', N, r'^PASS243 windows 1333 at 11:39:53 and 1707 at 11:42:07 minutes_per_pass 35 to 38 six_passes_end_PC_time 15:04 to 15:22$'),
     out('C47', L + r'7668_10.4.42.243\stdout.txt', r'^NDP08_FORMAL_READBACK_COMPLETE$'), out('C48', L + r'7668_10.4.42.243\stdout.txt', r'^drwx.* ledger_ndpnet_2026100\d$', 2), sha('C49', R + 'cl1167_probe_main_01')]
files = dict(C50=M + r'scripts\arm118_main_03.sh', C51=M + r'code\main_job.sh', C52=M + r'code\check_main.py', C53=M + r'code\total_main.py', C54=B + r'cl1147_118_abd\code\n0_ledger_r4.py', C55=M + r'scripts\again118_main_03.sh', C56=M + r'scripts\yield118_main_03.sh', C57=M + r'scripts\progress118_main_03.sh',
             C58=M + 'ACCEPTANCE_PLAN_CL1167_MAIN118.md', C59=M + 'PLAN_DIGESTS_03.txt', C60=CT + r'scripts\arm118_full_03.sh', C61=CT + r'code_06\dense_input.py', C62=CT + r'code_06\ego_arrays.py', C63=G + 'ACCEPTANCE_PLAN_CL1167_243.md', C64=G + 'PLAN_DIGESTS_CL1167_243_01.txt')
c += [sha(k, v) for k, v in files.items()] + ['N01 | nocode | 本会话这次的动作、设定和状态；如实列出', 'N02 | nocode | 由上面几行实测推出的判断、建议和估计']
tail = '```access\nREAD   | pc  | T5\\cl1167_approval_118_ctrain_full_waiter_by_sha\nREAD   | pc  | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\nWRITE  | pc  | ' + B + '*\nWRITE  | pc  | ' + L + '*\nWRITE  | 118 | /home/thsxw/cl1148_ctrain\nWRITE  | 243 | /mnt/disk1/thsxw/cl1167_ndpnet_repeat243\n```\n\n```claims\n' + '\n'.join(c) + '\n```\n'
body = (H / 'template.md').read_bytes().decode(); assert '\r' not in body and body.count('@@TAIL@@') == 1
for k, v in files.items(): body = body.replace(f'@{k}@', digest(v))
assert not re.search(r'@C\d\d@', body)
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used
body = body.replace('@@TAIL@@', tail)
Path(sys.argv[1]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
