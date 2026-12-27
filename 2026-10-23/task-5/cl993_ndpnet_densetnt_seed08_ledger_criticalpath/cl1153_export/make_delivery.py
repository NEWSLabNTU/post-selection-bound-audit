"""Build the CL1153+CL1156 delivery from template.md; every claim is checked here before it is written. Usage: python -B make_delivery.py <out .md (new)>"""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parent; T5 = CP.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'
P = lambda rel: T5 / rel[3:].replace('\\', '/')
def out(tag, rel, rx, n=1):
    assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, P(rel).read_text(encoding='utf-8', errors='replace'), re.M)); assert got == n, (tag, got)
    return f'{tag} | output | {rel} | regex {rx} | exactly {n}'
sha = lambda tag, rel: f'{tag} | sha | {rel} | {hashlib.sha256(P(rel).read_bytes()).hexdigest()}'
I = B + 'cl1153_export\\'; R = B + 'n0_entry\\records\\'; E = R + 'cl1153_watch_10.txt'; L = R + 'cl1156_final241_01.txt'; Y = R + 'cl1156_final133_01'
D = {6: '0b6793ba148d5e2427f713808c79aa84b73b4925d79c6be031c4ccbd14a7677d', 7: '35759b9cf8cd0a778278e41904bc58745686f57100cd3c38b45c2b6dced64f52', 8: '64e08baca44f15a277f37473fde84d9ed116755d5fbf7fbc5a95fdfec32c40e9'}
for s, d in D.items():   # the same digest in the export, the relay, the landing and the second reading
    for f, rx in ((E, rf'^VERIFY PASS .*"file_sha256": "{d}"'), (Y, rf'RELAYED densetnt_2026100{s}_first30.bin 9676711982 {d} '), (L, rf'LANDED densetnt_2026100{s}_first30.bin 9676711982 {d} '), (L, rf'CHECK densetnt_2026100{s}_first30.bin {d} OK$')):
        assert len(re.findall(rx, P(f).read_text(encoding='utf-8'), re.M)) == 1, (s, f)
c = [r'C01 | sha | T5\cl1153_dispatch_densetnt_derived_export_on_133\DISPATCH_CL1153_DENSETNT_DERIVED_EXPORT_ON_133.md | f34786b89d3c2dd3aa7c24350d80309bb2a1891afb37484dc93681a225149e11', r'C02 | sha | T5\cl1155_supp01_cl1153_densetnt_scores_are_log_scores\SUPP01_CL1153_DENSETNT_SCORES_ARE_LOG_SCORES.md | 28efcfa13a83dceda021bb6851ecdde9be5fcaab697d29734e60cb4a1d1cae3f',
     r'C03 | sha | T5\cl1156_release_densetnt_derived_transfer_133_nas_241\RELEASE_CL1156_DENSETNT_DERIVED_TRANSFER_133_NAS_241.md | da5a176dc06036217fe75e64bb96f30f1d7913e4f5726414eb0fd80874e267e6', sha('C04', E), sha('C05', L),
     out('C10', L, r' LANDED densetnt_2026100[678]_\S+ \d+ [0-9a-f]{64} .* COPIED$', 15), out('C11', L, r' CHECK densetnt_2026100[678]_\S+ [0-9a-f]{64} OK$', 15), out('C12', L, r'^2026-12-14T01:47:38\+0800 FINAL \S+/LANDED_CL1156\.json 10abe84c8837c1d7c967e6b63e3839b195174c85f1b4372cd567b8af2ea38006 files 15$'),
     out('C13', E, r'^VERIFY PASS .*windows.: 5858, .rows.: 3299254, .file_bytes.: 9676711982, ', 3),
     *(out(f'C2{i}', L, rf' LANDED densetnt_2026100{s}_first30\.bin 9676711982 {D[s]} ') for i, s in enumerate(D)),
     out('C30', E, r'^2026-12-14T01:05:15\+08:00 JOB_START pid 3354325 free 58209423360 '), out('C31', E, r'^2026-12-14T01:27:40\+08:00 JOB_END all three done rc=0 free 29111455744$'), out('C32', L, r'^2026-12-14T01:31:10\+08:00 STEP must_fail free 1859979145216$'),
     out('C33', L, r'^2026-12-14T01:47:38\+08:00 JOB_END landed, checked, marked rc=0 free 1830316756992$'), out('C34', Y, r'^2026-12-14T01:31:00\+08:00 JOB_START pid 3362299 share free 17863856304128$'), out('C35', Y, r'^2026-12-14T01:37:54\+08:00 JOB_END relay rc=0$'),
     out('C36', Y, r' RELAYED densetnt_2026100[678]_first30\.bin .* MB_per_s (?:76\.6)?(?:64\.3)?(?:78\.9)? resumed_from 0 COPIED$', 3), out('C37', L, r' LANDED .*_first30\.bin .* share_read_s (?:165\.4)?(?:154\.7)?(?:148\.1)? share_MB_per_s (?:58\.5)?(?:62\.5)?(?:65\.3)? copy_s ', 3),
     out('C40', E, r'^PASS T[1234]b? .* exit 1 expected 1 ', 6), out('C41', E, r'^PASS T5[bc]? .* exit 3 expected 3 .*EXPORT_REFUSED', 3), out('C42', L, r'^PASS T1b? X-1 ', 2), out('C43', L, r'^PASS T2 X-2 reading one byte below the floor: nothing written '), out('C44', L, r'^PASS T3 X-3 another file of the same name and size: stops, left as it was, no marker '),
     out('C45', L, r'^PASS T4b? X-4 ', 2), out('C46', L, r'^PASS T5 X-5 one seed not landed: no marker '), out('C47', E, r'^PASS T\d', 10), out('C48', L, r'^PASS T\d', 13),
     *(sha(f'C{n}', I + f) for n, f in ((50, 'ACCEPTANCE_PLAN_CL1153.md'), (51, 'PLAN_DIGESTS_CL1153_01.txt'), (52, r'code\export_first30.py'), (53, r'code\verify_first30.py'), (54, r'code\must_fail.py'), (55, r'code\export_job.sh'), (56, r'code\config_133.json'), (57, 'ACCEPTANCE_PLAN_CL1156.md'), (58, 'PLAN_DIGESTS_CL1156_01.txt'),
                                        (59, r'code_cl1156\copy_verified.py'), (60, r'code_cl1156\must_fail_cl1156.py'), (61, r'code_cl1156\relay_job.sh'), (62, r'code_cl1156\land_job.sh'), (63, r'code_cl1156\config_cl1156.json'))),
     'N01 | nocode | 本会话这次的动作、自修清单和各行的说明；如实列出', 'N02 | nocode | 由实测数推出的判断和提醒，不是测量结果']
W = r'T5\cl131_post_seed2_tools\phase_b' + '\\'
tail = '```access\nREAD   | pc  | T5\\cl1153_dispatch_densetnt_derived_export_on_133\nREAD   | pc  | T5\\cl1155_supp01_cl1153_densetnt_scores_are_log_scores\nREAD   | pc  | T5\\cl1156_release_densetnt_derived_transfer_133_nas_241\nREAD   | pc  | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\nWRITE  | pc  | ' + I + '*\nWRITE  | pc  | ' + R + '*\nREAD   | pc  | ' + W + 'ssh_log.py\nWRITE  | pc  | ' + W + 'ssh_log\\*\n' \
       'WRITE  | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/cl1153_recv_export\nWRITE  | 133 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay\nREAD   | 241 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay\nWRITE  | 241 | /home/thsxw/womd_recv_v1\n```\n\n```claims\n' + '\n'.join(c) + '\n```\n'
body = (H / 'template.md').read_bytes().decode(); assert '\r' not in body and body.count('@@TAIL@@') == 1
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used
body = body.replace('@@TAIL@@', tail)
Path(sys.argv[1]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
