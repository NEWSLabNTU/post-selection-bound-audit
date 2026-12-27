"""Build the CL1118 section A delivery from template.md; every claim is checked here before it is written. Usage: python -B make_delivery.py <out .md (new)>"""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parent; T5 = CP.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'; M = r'T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211' + '\\'
WK = r'T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work' + '\\'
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
I = B + 'cl1118_inputs\\'; K = I + r'outputs\CHECK_CL1118_01.txt'; F = I + 'FACTS_CL1118_r2.tsv'; MF = I + r'outputs\MAKE_FACTS_02.txt'; R = B + 'n0_entry\\records\\'
SP = R + 'cl1118_space133_01.txt'; IN = R + 'cl1118_inputs_01.txt'; IX = WK + 'indexes\\'; PU = B + 'contract_r3\\cl1060_clone_transport_probe\\'
G94 = r'T5\cl1094_gate_cl1093_sources_digest_return\GATE_CL1094_CL1093_SOURCES_DIGEST_RETURN.md'; G93 = r'T5\cl1093_gate_cl1092_return_and_sources_digest_133\GATE_CL1093_CL1092_RETURN_AND_SOURCES_DIGEST_133.md'
S = ('20261006', '20261007', '20261008'); N = '/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203'
c = [r'C01 | sha | T5\cl1118_dispatch_womd_label_free_inputs_three_lines\DISPATCH_CL1118_WOMD_LABEL_FREE_INPUTS_THREE_LINES_r2.md | b7b730e84564154f2bc9a4916c22772a2ae7e7cb2ef788cb4800ebc1b8163f5a',
     out('C02', K, r'^RESULT PASS checks failed 0$')]
for t, s in zip(('C03', 'C04', 'C05'), S): c.append(out(t, K, rf'^PASS {s} b whole-file digest = the one delivered in CL1091 '))
c += [out('C06', K, r'^PASS \d+ k rows whose window, SDC, anchor, action, ids, outgoing, incoming, model, seed or weight digest differ . observed 0 . expected 0$', 3),
      line('C07', G94, '没有做的：全表逐行核对（三颗都只读回了第一窗口）'), out('C08', K, r'^FEATURE_NAMES 10$'), line('C09', MF, 'with feature in the name 6 distinct names'),
      out('C10', SP, r'^/dev/nvme0n1p2 +1967317549056 +1847478730752 +19828998144 +99% /$'), out('C11', SP, r'^/dev/nvme1n1p1 +983349346304 +912123158528 +61207379968 +94% /mnt/p5plus$', 2),
      sha('C12', F), out('C13', MF, r'^FACT_ROWS 122$')]
hh = {'20261006': ('06', '21:59:28', '22:00:15'), '20261007': ('07', '22:01:14', '22:02:03'), '20261008': ('08', '22:02:36', '22:03:45')}
for t, s in zip(('C14', 'C15', 'C16'), S):
    q, a, b = hh[s]; rel = R + f'cl1118_ledger{q}_01.txt'; text = P(rel).read_text(encoding='utf-8')
    assert f'HASH_START 2026-12-13T{a}+08:00' in text and f'HASH_END 2026-12-13T{b}+08:00' in text; c.append(sha(t, rel))
c += [out('C17', K, r'^PASS \d+ j rows by action kind .* expected \{.D.: 148468, .O.: 148468, .R.: 2996460, .S0.: 5858\}$', 3), out('C18', K, r'^SAVED receipt_\d+\.json 9\d\d \w+ equal to 133 True$', 3),
      out('C19', K, r'^PASS \d+ e bytes and time after = before ', 3), out('C20', K, r'^PASS \d+ f folder listing after = before .no side file. ', 3), line('C21', G93, '06、07 的读回记录现在与 08 同级'),
      sha('C22', R + 'cl1092_readback06_final_01.txt'), sha('C23', R + 'cl1092_readback07_final_01.txt'), sha('C24', R + 'readback08_final_01.txt'), sha('C25', B + r'dense08_ledger\server_tmux_20261213\CHECK_READBACK_FINAL_02.txt'),
      line('C26', G94, '08 的在它自己的终态交付里'), out('C27', K, rf'^PASS inputs e 08 input root .* expected .{N}/native_v1.$'), out('C28', K, r'^PASS inputs b 08 launch record names this wrapper and its digest .* observed .*a3ee0ecddba5\w+.* expected '),
      out('C29', K, r'^PASS inputs f window table in that root = digest in the 08 receipt = PC copy . observed ..7ebad77db0aa\w+., .3375408.. '), out('C30', K, r'^PASS inputs h window table rows and distinct windows . observed .5858, 5858. '),
      out('C31', IN, r'^FOLDER_FILES 5860 FOLDER_BYTES 2656825634 OTHER '), out('C32', IN, r'^PAYLOADS_CHECKED 5858 DIFFERENT 0 FILES 5858 NOT_IN_TABLE 0$'), out('C33', IN, r'^PAYLOAD_FILE_BYTES 2653450001$'),
      out('C34', IN, rf'^ARCHIVE 2661324800 \S+ \S+ \S+ 83db559aaeb1\w+  {N}/native_history_complete_v1\.tar$'), out('C35', K, r'^PASS inputs k archive copy on the PC . observed .2661324800, .83db559aaeb1\w+.. '),
      out('C36', IN, r'^DESCRIPTOR 11807 \S+ \S+ \S+ 3b305b7c8d28\w+  \S+/entry\S*/scenario_descriptor_set\.pb$', 2), out('C37', K, r'^PASS inputs m descriptor copies '),
      line('C38', WK + 'build_stream.py', 'for track in scene.tracks:del track.states[21:]'), out('C39', WK + r'records\transfer_streamed.txt', r'.deserialized_scenarios.: 5867, .stored_windows.: 5858, .stored_future_fields.: 0'),
      sha('C40', IX + r'stage0\windows.jsonl'), sha('C41', IX + 'EXCLUDED_INPUT_WINDOWS.jsonl'), sha('C42', IX + r'cache\WINDOWS.jsonl'),
      out('C43', K, r'^PASS lists c cached plus excluded = first list, as sets of scenes . observed true '), out('C44', K, r'^PASS lists a rows and distinct scenes: first list, cached, excluded . observed .5867, 5867, 5858, 5858, 9, 9. '),
      out('C45', K, r'^PASS lists d position number in the first list = line order from 0 . observed 0 '), out('C46', K, r'^PASS lists e position numbers of cached and excluded rows that differ from the first list . observed 0 '),
      out('C47', K, r'^PASS lists g window table order = cached order '), out('C48', K, r'^PASS lists i roster and outside ids in the window table differ from the first list . observed 0 '),
      out('C49', K, r'^PASS lists j reasons recorded for the excluded rows . observed ...IndexError., .index 0 is out of bounds for axis 0 with size 0., .datasets/common_utils\.py., 197.. '),
      line('C50', PU + r'push14_2026-11-15\womd_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md', '只接受同一种空掩码异常，其他异常即停'), line('C51', PU + r'push23_2026-11-17\cl250_womd_eval_ledger_forward\PROMPT_CL250_womd_eval_ledger_forward.md', 'A5. **预处理失败的窗口**'),
      out('C52', WK + r'records\transfer_streamed.txt', r'.deserialized.: 5867, '), line('C53', WK + 'build_stream.py', 'assert set(found)==set(wanted)'),
      out('C54', R + 'cl1091_receipts133_01.txt', r'^/dev/nvme0n1p2 +1967317549056 +1730642440192 +136665288704 +93% /$'), line('C55', M + 'REPORT_CL1067_RESERVE133_LEDGER_TABLE_20261213.md', '10 段全过，最后剩约 19.8 GB'),
      out('C56', SP, r'^/dev/nvme0n1p2 +1967317549056 +1847478722560 +19829006336 +99% /$'), out('C57', MF, r'^EXTRACT per seed 9676711982 three 29030135946$'), out('C58', MF, r'^LEFT /mnt/p5plus after three extracts 32177244022$'),
      out('C59', MF, r'^LEFT / after one extract 10152286162$'), line('C60', M + r'records\ssh241_s06_join_verify.txt', 'JOIN_OK windows 5858 actions 3150786'), out('C61', M + r'records\ssh133_66_share_job.txt', r'^NAS_WRITE_TEST windows 429 shards 858 bytes 12155075807 write_s 703\.7 MB_per_s 17\.3 '),
      out('C62', M + r'records\ssh133_66_share_job.txt', r'^NAS_WRITE2 windows 429 shards 858 bytes 12155075807 wall_s 413\.5 MB_per_s 29\.4 '), sha('C63', r'T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE.md'),
      out('C64', I + 'PLAN_DIGESTS_CL1118_01.txt', r'^2026-12-13T21:59:26\+08:00$'), line('C65', R + 'cl1118_ledger06_01.txt', 'PC_START 2026-12-13T21:59:27'), out('C66', K, r'^CONTROL .* . as required$', 31), out('C67', K, r'NOT AS REQUIRED', 0),
      out('C68', I + r'outputs\SELFTEST_01.txt', r'^STANDIN one .* rows put in 1[34] ', 2), sha('C69', K), out('C70', SP, r'^GPU_PROC 646125 +6730 MiB thsxw +Sun Dec 13 21:54:47 2026 python$'), sha('C71', I + r'tools\make_facts_r2.py'),
      'N01 | nocode | 本会话这次的动作：133 上五次只读调用，其余在本机读已存文件；如实列出', 'N02 | nocode | 由核对结果推出的判断或建议，依据写在同一条里；上限 58 是 5,867 的百分之一向下取整', 'N03 | nocode | 没有查到、没有量过或没有做过的事，找过的位置写在句中',
      'N04 | nocode | 按 C57、C61、C62 所作的除法']
assert 5867 // 100 == 58; e, t3 = 9676711982, 29030135946
assert [round(x / v / 60, 1) for x in (e, t3) for v in (17.3e6, 29.4e6)] == [9.3, 5.5, 28.0, 16.5], [round(x / v / 60, 1) for x in (e, t3) for v in (17.3e6, 29.4e6)]
assert 19829006336 - 19828998144 == 8192
tail = '```access\nREAD   | pc  | T5\\cl1118_dispatch_womd_label_free_inputs_three_lines\nREAD   | pc  | T5\\cl436_womd_reader_implementation\\k31_cl1027\nREAD   | pc  | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n' \
       'READ   | pc  | T5\\cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\nREAD   | pc  | T5\\cl829_mtr_formal_training_entry\\exec\nREAD   | pc  | T5\\cl1093_gate_cl1092_return_and_sources_digest_133\nREAD   | pc  | T5\\cl1094_gate_cl1093_sources_digest_return\n' \
       'WRITE  | pc  | ' + I + '*\nREAD   | 133 | ' + N + '\nREAD   | 133 | /var/tmp/thsxw_dense08_root_20261211\nFORBID | 142 | *\nFORBID | 118 | *\n```\n\n```claims\n' + '\n'.join(sorted(c)) + '\n```'
body = (H / 'template.md').read_bytes().decode(); assert '\r' not in body and body.count('@@TAIL@@') == 1
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used
body = body.replace('@@TAIL@@', tail)
Path(sys.argv[1]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
