"""Build the storage plan; every claim is checked here first. Usage: make_store_delivery.py <out .md (new)>"""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parent; T5 = CP.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'; R = B + r'n0_entry\records' + '\\'; S = B + 'dense_subset118\\'; X = R + 'cl1187_store_test_01'; N = S + r'outputs\NUMBERS_STORE_01.txt'
P = lambda rel: T5 / rel[3:].replace('\\', '/')
def out(tag, rel, rx, n=1):
    rx = rx.strip(); assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, P(rel).read_text(encoding='utf-8', errors='replace'), re.M)); assert got == n, (tag, got)
    return f'{tag} | output | {rel} | regex {rx} | exactly {n}'
digest = lambda rel: hashlib.sha256(P(rel).read_bytes()).hexdigest(); sha = lambda tag, rel: f'{tag} | sha | {rel} | {digest(rel)}'
c = [sha('C01', r'T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md'), out('C10', X, r'^TEST_STORE PASS 0$'), out('C11', X, r'^14:24:31 STORED .*real\.sqlite 829620224 .*.rows.: 249860\} write 11 s read back 22 s parts 1$'), out('C12', X, r'^PASS [3-6]_\w+ Unequal, final name given: False$', 4),
     out('C13', X, r'^PASS 7_drive_away_four_times_then_back '), out('C14', X, r'^PASS 8_writes_fail_then_work_memory_kept '), out('C15', X, r'^PASS 9_drive_lost_after_writing_next_part_from_memory .*broken\.sqlite\.part1'), out('C16', X, r'^PASS 1[012]_\w+ ', 3),
     out('C20', N, r'^SHARD shards_per_seed 48 GB_each 1\.27 in_memory_four 5\.1 GB$'), out('C21', R + 'cl1187_checks_read_01', r'^Mem: .*\s110$'), out('C22', N, r'^REREAD MB_per_s 37\.7 minutes_per_seed 27$'), out('C23', N, r'^TIME .*store_s_per_shard 51 minutes_per_process_and_seed 10$'), out('C24', N, r'^LOSS one_shard_h 1\.07 '),
     out('C25', X, r'^17365552590848 /home/thsxw/labdrive_home$'), out('C26', N, r'^LOCAL .* above_the_30_GB_line 13\.1 eight_shards_GB 10\.2$'), sha('C30', S + r'code\nas_store.py'), sha('C31', S + r'code\test_store.py'), sha('C32', S + 'ACCEPTANCE_PLAN_CL1187_STORE.md'), sha('C33', S + 'PLAN_DIGESTS_STORE_01.txt'), sha('C34', S + r'tools\numbers_store.py'), sha('C35', N),
     'N01 | nocode | 本会话的设计、动作和打算；如实列出']
tail = '```access\nREAD   | pc  | T5\\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\nREAD   | pc  | ' + B[:-1] + '\nWRITE  | pc  | ' + B + '*\nWRITE  | 118 | /home/thsxw/dense_checks118_20261214\nWRITE  | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_dense_checks118\nREAD   | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1077_dense_n1zero118\n```\n\n```claims\n' + '\n'.join(c) + '\n```\n'
body = (H / 'template_store.md').read_bytes().decode(); assert '\r' not in body and body.count('@@TAIL@@') == 1
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used
body = body.replace('@@TAIL@@', tail); Path(sys.argv[1]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
