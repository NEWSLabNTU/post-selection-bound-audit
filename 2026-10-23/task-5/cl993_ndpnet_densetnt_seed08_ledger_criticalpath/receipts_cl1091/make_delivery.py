"""Build the CL1091 delivery from template.md; every claim is checked here before it is written. Usage: python -B make_delivery.py <out .md (new)>"""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parent; T5 = CP.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'; M = r'T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211' + '\\'
P = lambda rel: T5 / rel[3:].replace('\\', '/')
def out(tag, rel, rx, n=1):
    assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, P(rel).read_text(encoding='utf-8'), re.M)); assert got == n, (tag, got)
    return f'{tag} | output | {rel} | regex {rx} | exactly {n}'
def line(tag, rel, text):
    assert '|' not in text, tag
    hit = [i for i, x in enumerate(P(rel).read_text(encoding='utf-8').splitlines(), 1) if text in x]; assert len(hit) == 1, (tag, hit)
    return f'{tag} | line | {rel} | {hit[0]} | contains "{text}"'
sha = lambda tag, rel: f'{tag} | sha | {rel} | {hashlib.sha256(P(rel).read_bytes()).hexdigest()}'
K = B + r'receipts_cl1091\outputs\CHECK_RECEIPTS_01.txt'; I = B + r'receipts_cl1091\outputs\CHECK_INPUT_ROOT_01.txt'; R = B + 'n0_entry\\records\\'; D7 = B + 'dense07_concurrency\\records\\'
E8 = B + r'dense08_ledger\entry_s08\predict_ledger_133.py'; FH = B + 'DELIVERY_N0_FIRST_HOUR_20261211.md'; T = B + r'receipts_cl1091\LEDGER_DIGESTS_CL1091.tsv'; X = B + 'dense_x118\\records\\'
S = ('20261006', '20261007', '20261008')
c = [r'C01 | sha | T5\cl1091_dispatch_dense_ledger_receipts_133_readonly\DISPATCH_CL1091_DENSE_LEDGER_RECEIPTS_133_READONLY_r2.md | 89f7dc59491bd3bc4984dd1e5fc0bb7ff4a48f29a123733c476a06696d73fb23']
for t, s in zip(('C02', 'C03', 'C04'), S): c.append(out(t, K, rf'^PASS {s} X1 whole-file digest = prediction_sha256 in the receipt '))
c += [out('C05', K, r'^RESULT PASS$'), out('C06', I, r'^PASS 08 input root .* expected /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/native_v1$'),
      out('C07', I, r'^PASS 06 and 07 input root .* expected /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/native_v1$')]
row = {'20261006': (r'28961202176\t2026-12-07T11:22:51', 'c28be9c0ce3b', '13:49:50', '13:50:37', '431aca2358d1'), '20261007': (r'28961202176\t2026-12-09T01:36:13', 'a11df3c004a4', '13:50:39', '13:51:27', 'a3034e32c9c2'),
       '20261008': (r'28961202176\t2026-12-13T11:51:56', 'bc85b9a33128', '13:51:29', '13:52:43', '7184f55a888f')}
for t, s in zip(('C08', 'C09', 'C10'), S):
    a = row[s]; c.append(out(t, T, rf'^{s}\t133\t\S+\t{a[0]}\S+\t{a[1]}\w+\t2026-12-13T{a[2]}\S+\t2026-12-13T{a[3]}\S+\t{a[4]}\w+\t'))
c.append(sha('C11', T))
for t, s in zip(('C12', 'C13', 'C14'), S): c.append(out(t, K, rf'^SAVED {s} \S+ 9\d\d \w+ equal to 133 True$'))
c += [out('C15', K, r'^PASS \d+ P2 ledger size and time before = after ', 3), out('C16', K, r'^PASS \d+ X3 rows .* expected 3299254$', 3),
      sha('C17', D7 + 'check_readback06_01.txt'), out('C18', D7 + 'check_readback06_01.txt', r'^  remote PASS rows for the first window: observed 962 expected 962$'),
      line('C19', D7 + 'server_04_readback06.txt', '2026-12-07T01:13:37.215776+08:00'), line('C20', D7 + 'duration06_01.txt', 'finished 2026-12-07T11:24:17+08:00 exit 0'),
      line('C21', D7 + 'duration06_01.txt', '3,299,254 rows, 5858 windows'), line('C22', FH, '三臂逐行逐位相同，失败 0'),
      sha('C23', D7 + 'check_readback07_01.txt'), out('C24', D7 + 'check_readback07_01.txt', r'^  remote PASS rows for the first window: observed 962 expected 962$'),
      line('C25', D7 + 'server_11_readback07.txt', '2026-12-07T21:15:40.612590+08:00'), line('C26', R + 'status_first_hour_01_d.txt', 'finished_at.txt 2026-12-09T01:37:31+08:00'),
      sha('C27', B + 'DELIVERY_DENSE08_LEDGER_FINAL_20261213.md'), sha('C28', B + r'dense08_ledger\server_tmux_20261213\CHECK_READBACK_FINAL_02.txt'),
      out('C29', B + r'dense08_ledger\server_tmux_20261213\CHECK_READBACK_FINAL_02.txt', r'^  remote PASS rows for the first window: observed 962 expected 962$'),
      line('C30', E8, 'fetchone()[0];assert actual==count')]
for t, s in zip(('C31', 'C32', 'C33'), S): c.append(out(t, X + f's0pre_fetch133_{s}.txt', r'^ROWS 5858 STREAM_SHA256 \w+ WINDOWS 5858 ZERO_ROW_WINDOWS 0$'))
L = R + 'cl1091_receipts133_01.txt'; J = M + r's06_join\run_join_241_r1.sh'
c += [out('C34', L, r'^/dev/nvme1n1p1 +983349346304 +897306238976 +76024299520 +93% /mnt/p5plus$'), out('C35', L, r'^/dev/nvme0n1p2 +1967317549056 +1730642440192 +136665288704 +93% /$'),
      line('C36', J, 'NAS=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205;'), out('C37', J, r'^  \{.host.: .133., .range.: \[\d+, \d+\], .path.: .\$NAS/s06_133_', 7),
      line('C38', M + r'records\ssh241_s06_join_verify.txt', 'JOIN_OK windows 5858 actions 3150786'), out('C39', M + r'records\ssh133_63_share_job.txt', r'^NAS_WRITE_TEST windows 429 shards 858 bytes 12155075807 write_s 703\.7 MB_per_s 17\.3 ', 2),
      out('C40', I, r'^PASS 08 wrapper on the PC = wrapper digest in the launch record .* observed a3ee0ecddba5\w+ '),
      line('C41', E8, "assert sha(args.inputs/'windows.jsonl')=='7ebad77db0aa"), line('C42', E8, "assert hashlib.sha256(raw).hexdigest()==row['payload_sha256']"),
      out('C43', K, r'^CONTROL .* as required$', 22), out('C44', K, r'NOT AS REQUIRED', 0), sha('C45', K),
      sha('C46', B + r'receipts_cl1091\PLAN_DIGESTS_CL1091_01.txt'), out('C47', B + r'receipts_cl1091\PLAN_DIGESTS_CL1091_01.txt', r'^2026-12-13T13:49:31\+08:00$'),
      line('C48', L, 'PC_START 2026-12-13T13:49:37'), sha('C49', B + r'receipts_cl1091\tools\check_input_root.py'),
      'N01 | nocode | 本会话这次的动作：133 上四次只读调用，其余在本机读已存文件', 'N02 | nocode | 由核对结果推出的判断，依据写在同一条里', 'N03 | nocode | 对已有记录范围的说明与建议，找过的位置写在句中',
      'N04 | nocode | 没有查到或没有量过的事，以及按 C39 的速度所作的除法：28,961,202,176 字节除以每秒 17.3 MB，约 1,674 秒', 'N05 | nocode | 本会话自己的检索动作，如实列出']
tail = '```access\nREAD   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_20261006\nREAD   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_20261007\n' \
       'READ   | 133 | /var/tmp/thsxw_dense08_root_20261211/ledger_densetnt_20261008\nREAD   | pc  | T5\\cl1091_dispatch_dense_ledger_receipts_133_readonly\n' \
       'READ   | pc  | T5\\cl829_mtr_formal_training_entry\\exec\\mtr_133_gap_20261211\nREAD   | pc  | T5\\cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\nWRITE  | pc  | ' + B + '*\n```\n\n```claims\n' + '\n'.join(sorted(c)) + '\n```'
body = (H / 'template.md').read_bytes().decode(); assert '\r' not in body and body.count('@@TAIL@@') == 1
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used
assert round(28961202176 / 17.3e6) == 1674 and round(1674 / 60) == 28
body = body.replace('@@TAIL@@', tail)
Path(sys.argv[1]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
