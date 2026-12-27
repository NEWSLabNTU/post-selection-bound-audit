"""Build the CL1092 delivery from template.md; every claim is checked here before it is written. Usage: python -B make_delivery.py <out .md (new)>"""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parent; T5 = CP.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'; O = B + 'readback_cl1092\\outputs\\'; R = B + 'n0_entry\\records\\'; D7 = B + 'dense07_concurrency\\records\\'
P = lambda rel: T5 / rel[3:].replace('\\', '/')
def out(tag, rel, rx, n=1):
    assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, P(rel).read_text(encoding='utf-8'), re.M)); assert got == n, (tag, got)
    return f'{tag} | output | {rel} | regex {rx} | exactly {n}'
def line(tag, rel, text):
    assert '|' not in text and '"' not in text, tag
    hit = [i for i, x in enumerate(P(rel).read_text(encoding='utf-8').splitlines(), 1) if text in x]; assert len(hit) == 1, (tag, hit)
    return f'{tag} | line | {rel} | {hit[0]} | contains "{text}"'
sha = lambda tag, rel: f'{tag} | sha | {rel} | {hashlib.sha256(P(rel).read_bytes()).hexdigest()}'
F = O + 'CHECK_FINAL_01.txt'; A = O + 'COMPARE_ADAPTERS_01.txt'; S = O + 'SPACE118_01.txt'; W = O + 'WATCH118_READ_20261213T1406.txt'; G = B + r'dense_s0pre118\S0PRE_COMPARE_01.txt'; L5 = B + r'dense08_ledger\scripts_r2\launch08_05.sh'
OLD = r'T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py'; NEW = B + r'dense08_ledger\entry_s08\predict_ledger_133.py'
r6, r7 = R + 'cl1092_readback06_final_01.txt', R + 'cl1092_readback07_final_01.txt'; c6, c7 = O + 'CHECK_READBACK06_FINAL_01.txt', O + 'CHECK_READBACK07_FINAL_01.txt'
# 12-07 outputs equal byte for byte, the sentence in section 2
for new, old in ((c6, D7 + 'check_readback06_01.txt'), (c7, D7 + 'check_readback07_01.txt')): assert P(new).read_bytes() == P(old).read_bytes()
c = [r'C01 | sha | T5\cl1092_gate_cl1091_return_and_readback_0607\GATE_CL1092_CL1091_RETURN_AND_READBACK_0607_r2.md | 9a0a33fcad1b42f1f8729f273f3c3493222a8ea4f3c3f2b9139a91a850bf73ef',
     out('C02', F, r'^RESULT PASS$'), out('C03', c6, r'^(  remote )?PASS ', 17), out('C04', c7, r'^(  remote )?PASS ', 17),
     out('C05', F, r'^PASS 20261006 R2 folder listing before = after '), out('C06', F, r'^PASS 20261007 R2 folder listing before = after '),
     out('C07', A, r'^PASS adapter line numbers .* observed @@ -53 \+53 @@ '), out('C08', A, r'^PASS reasons why the change could reach the output .* observed \[\] '),
     out('C09', F, r'^PASS 20261006 R1 ', 3), out('C10', F, r'^PASS 20261007 R1 ', 3), out('C11', F, r'^PASS 20261006 R3 size and time before = after = digest table '), out('C12', F, r'^PASS 20261007 R3 size and time before = after = digest table '),
     out('C13', F, r'^PASS 20261006 R4 header read from the ledger = receipt .* observed \[\] '), out('C14', F, r'^PASS 20261007 R4 header read from the ledger = receipt .* observed \[\] '),
     line('C15', r6, 'NOW 2026-12-13T14:04:11+08:00 HOST newslab-server133 SEED 20261006'), line('C16', r7, 'NOW 2026-12-13T14:04:21+08:00 HOST newslab-server133 SEED 20261007'),
     out('C17', F, r'^PASS script R1 checks and everything after the open call identical to the 08 script .* observed True '), out('C18', F, r'^PASS script R1 lines changed against the 08 script .* observed 3 '),
     line('C19', B + r'readback_cl1092\PLAN_DIGESTS_CL1092_01.txt', '2026-12-13T14:04:03+08:00'), out('C20', F, r'^CONTROL 2026100[67] .* as required$', 10), sha('C21', r6), sha('C22', r7), sha('C23', c6), sha('C24', c7), sha('C25', OLD), sha('C26', NEW), sha('C27', A),
     line('C28', NEW, "20261008:'9e516fca6f479349c235a7141ced33317e56c34e97a0074e682771620e6ca34d'"), line('C29', NEW, "state['run']==dict(seed=args.seed,order_sha256=expected_order[args.seed]"), out('C30', A, r'^CONTROL .* as required$', 4),
     out('C31', A, r'^PASS entry folders on 133 at 12-11 20:32: files that differ .* observed \[.predict_ledger_133.py., .run_ledger_133.sh.\] '), out('C32', A, r'^PASS start scripts equal after taking out the new root, the seed and the entry folder name .* observed True '),
     line('C33', L5, 'assert hashlib.sha256(WRAP.read_bytes()).hexdigest() == WRAP_SHA'), line('C34', L5, "assert hashlib.sha256(weight).hexdigest() == rec['checkpoint_sha256']"),
     out('C35', O + 'COMPARE_SOURCES_01.txt', r'^FILES 12 SAME 11 DIFF 1$'),
     out('C36', G, r'^VALUES 20261006 .*top_differs.: 0,.*0\.5.: 3\.5970065\d+e-06.*0\.9.: 7\.8\S+ .*score_max'), out('C37', G, r'^VALUES 2026100[78] .*top_differs.: 0,.*xy_quantiles_m.: \{.0\.5.: 3\.[37][37][47]\d+e-06,', 2),
     out('C38', G, r'^VALUES 20261008 .*over.: \{.0\.001.: 28,'), sha('C39', W), line('C40', W, 'FREE 63440396288'), out('C41', W, r'^  DU 24123813888\t/home/thsxw$'), out('C42', W, r'^  DU 3495858176\t/home/thsxw/dense_n1zero118_20261213$'),
     out('C43', S, r'^FALL 2026-12-13T12:32:59\+08:00 -> 2026-12-13T12:43:00\+08:00 .* = 16121810944 bytes$'), out('C44', S, r'^JOB folder 3495858176 bytes; .* fall 27773788160 not explained by the job folder at least 24277929984$'),
     out('C45', S, r'^SINCE .* fall 2\.06 GB/h; the job writes 1\.77 GB/h '), out('C46', S, r'^LEFT to write at most about 26351942389 ; .* 37088453899 ; margin over the 30e9 floor 7088453899$'), out('C47', W, r'^  DONE_SHARDS 2$'),
     out('C48', W, r'SHARD_CHECK 2026100[67]_s00 rc=0 CHECK .*rows.: 249860, .bitwise_equal_118_s0.: 249860, ', 2), line('C49', B + r'receipts_cl1091\tools\check_receipts.py', "res.append(('X2 receipt header = header stored in the ledger', not diff"),
     sha('C50', B + r'readback_cl1092\outputs\SELFTEST_01.txt'), sha('C51', B + r'readback_cl1092\tools\space118.py'),
     'N01 | nocode | 本会话这次的动作：133 上两次只读调用，118 上监视的例行只读读取，其余在本机', 'N02 | nocode | 推断、局限与建议，依据写在同一条或相邻的条里']
tail = '```access\nREAD   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_20261006\nREAD   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_20261007\n' \
       'READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/native_v1/windows.jsonl\nREAD   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/entry\nREAD   | 118 | /home/thsxw\n' \
       'READ   | pc  | T5\\cl1092_gate_cl1091_return_and_readback_0607\nREAD   | pc  | T5\\cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\nWRITE  | pc  | ' + B + '*\n```\n\n```claims\n' + '\n'.join(sorted(c)) + '\n```'
body = (H / 'template.md').read_bytes().decode(); assert '\r' not in body and body.count('@@TAIL@@') == 1
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used
body = body.replace('@@TAIL@@', tail)
Path(sys.argv[1]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
