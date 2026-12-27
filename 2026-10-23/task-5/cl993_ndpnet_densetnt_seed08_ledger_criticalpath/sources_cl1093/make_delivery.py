"""Build the CL1093 delivery from template.md; every claim is checked here before it is written. Usage: python -B make_delivery.py <out .md (new)>"""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parent; T5 = CP.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'; Q = B + 'sources_cl1093\\'; PREP = r'T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger' + '\\'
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
K = Q + r'outputs\CHECK_SOURCES_01.txt'; R = B + r'n0_entry\records\cl1093_sources133_01.txt'
c = [r'C01 | sha | T5\cl1093_gate_cl1092_return_and_sources_digest_133\GATE_CL1093_CL1092_RETURN_AND_SOURCES_DIGEST_133.md | 7bd2da8dc5da1504fd19f465d8df8b62ced490b8e039d5e2b574b147763fad3b',
     out('C02', K, r'^RESULT PASS$'), out('C03', K, r'^PASS S1 digests equal to the manifest .* observed \[\] '), out('C04', K, r'^PASS S1 files of the manifest that are missing .* observed \[\] '),
     out('C05', K, r'^PASS S2 newest modification time of a file .* observed 2026-12-05T02:14:16\+08:00 '), line('C06', PREP + r'dense06_terminal_sample\retry_r2\full_launch.txt', '2026-12-06T14:58:52.859401+08:00'),
     line('C07', B + r'dense07_concurrency\records\server_09_launch.txt', '2026-12-07T21:15:13.546395+08:00'), line('C08', B + r'n0_entry\records\dense08_final_133_01.txt', '2026-12-13T01:42:57.787313+08:00'),
     out('C09', K, r'^PASS S1 extra files of a recorded kind .* observed \[\] '), out('C10', K, r'^PASS S1 extra files of other kinds, beyond the two build leftovers .* observed \[\] '), out('C11', K, r'^PASS S2 files not older than the 06 launch .* observed \[\] '),
     out('C12', K, r'^PASS S3 lines of the script that could write .* observed \[\] '), out('C13', K, r'^PASS E1 environment digests in the manifest .* observed 26 .* expected 26$'), line('C14', PREP + r'prep133\manifest.sh', "p.suffix in ['.py','.pyx','.yaml','.so','.pb','.sh']"),
     out('C15', K, r'^   densetnt/formal/native/utils_cython\.c 1275641 bytes 2026-12-05T02:14:13'), out('C16', K, r'^   densetnt/formal/native/build/temp\.linux-x86_64-3\.10/utils_cython\.o 2665120 bytes 2026-12-05T02:14:16'),
     line('C17', PREP + r'prep133\setup_compatible.txt', 'creating build/temp.linux-x86_64-3.10'), sha('C18', Q + 'ACCEPTANCE_PLAN_CL1093.md'),
     out('C19', K, r'^PASS X1 newest inode change time, files and folders .* observed 2026-12-05T02:14:16\+08:00 '), out('C20', K, r'^PASS X2 newest folder modification time .* observed 2026-12-05T02:14:16\+08:00 '),
     out('C21', K, r'^PASS X3 numpy folder: newest modification and change time .* observed \[1406, .2026-12-05T16:22:45\+08:00., .2026-12-05T16:22:45\+08:00.\] '), line('C22', R, 'NOW 2026-12-13T14:33:23+08:00'),
     line('C23', Q + 'PLAN_DIGESTS_CL1093_01.txt', '2026-12-13T14:33:15+08:00'), out('C24', K, r'^CONTROL .* as required$', 10), sha('C25', R), sha('C26', K), sha('C27', Q + r'scripts\sources133_01.sh'), sha('C28', Q + r'tools\check_sources.py'),
     'N01 | nocode | 本会话这次的动作：133 上一次只读调用，其余在本机', 'N02 | nocode | 推断、局限与建议，依据写在同一条或相邻的条里']
tail = '```access\nREAD   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/sources\nREAD   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/runtime/dense06_np1264\n' \
       'READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/venv/lib/python3.10/site-packages\nREAD   | pc  | T5\\cl1093_gate_cl1092_return_and_sources_digest_133\n' \
       'READ   | pc  | T5\\cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\nWRITE  | pc  | ' + B + '*\n```\n\n```claims\n' + '\n'.join(sorted(c)) + '\n```'
body = (H / 'template.md').read_bytes().decode(); assert '\r' not in body and body.count('@@TAIL@@') == 1
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used
body = body.replace('@@TAIL@@', tail)
Path(sys.argv[1]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
