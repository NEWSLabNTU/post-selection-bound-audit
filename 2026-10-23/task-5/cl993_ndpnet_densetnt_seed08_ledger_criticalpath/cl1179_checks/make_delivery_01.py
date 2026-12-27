"""Build the CL1175/CL1179 start report; every claim is checked here first. Usage: make_delivery_01.py <out .md (new)>"""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parent; T5 = CP.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'; R = B + 'n0_entry\\records\\'; K = B + 'cl1179_checks\\'; L = 'T5\\cl131_post_seed2_tools\\phase_b\\ssh_log\\'; X = K + r'outputs\SPLIT_118_01.txt'
P = lambda rel: T5 / rel[3:].replace('\\', '/')
def out(tag, rel, rx, n=1):
    rx = rx.strip(); assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, P(rel).read_text(encoding='utf-8', errors='replace'), re.M)); assert got == n, (tag, got)
    return f'{tag} | output | {rel} | regex {rx} | exactly {n}'
digest = lambda rel: hashlib.sha256(P(rel).read_bytes()).hexdigest(); sha = lambda tag, rel: f'{tag} | sha | {rel} | {digest(rel)}'
S, A, W, Q = R + 'cl1179_state118_01', R + 'cl1175_armed_main_03', R + 'cl1148_wait_end_02', L + r'7806_10.4.42.243\stdout.txt'
sp = lambda tag, s, g, n, over, mx: out(tag, X, rf'^118p1_118p2_{s} {g} windows {n} bitwise_equal 0 first_choice_differs 0 over_1e-5 {over} over_1e-3 0 .* max_m {mx}e-05$')
c = [sha('C01', r'T5\cl1179_approval_118_ctrain_ndp_resume_04_by_sha\APPROVAL_CL1179_118_CTRAIN_NDP_RESUME_04_BY_SHA.md'), sha('C02', r'T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path\APPROVAL_CL1175_118_DENSE_MAIN_REWRITE_AND_CTRAIN_RESUME_BY_SHA.md'),
     out('C10', R + 'cl1148_resumed_full_04', r'^START 2026-12-14T12:37:26\+08:00$'), out('C11', R + 'cl1148_resumed_full_04', r'^2026-12-14T12:37:45\+08:00 STEP_EXIT start_check_ndpnet 0 '), out('C12', S, r'^ndpnet \d+ roots 20 of 100$', 3),
     out('C13', A, r'^2026-12-14T12:38:37\+08:00 SHARD_START 20261006_s0[01]_', 2), out('C14', A, r'^2026-12-14T12:38:37\+08:00 START_CHECK_OK gpu0$'), out('C15', W, r'^2026-12-14T12:37:14\+08:00 LANE_END gpu0 densetnt rc=0$'), out('C16', W, r'^densetnt \d+ roots 100$', 3),
     sha('C20', B + r'cl1153_export\DELIVERY_CL1153_CL1156_DENSETNT_DERIVED_20261214.md'), out('C21', S, r'fuse.sshfs /home/thsxw/labdrive_home$'),
     out('C30', X, r'^CAP windows 5858 at_cap 1385 percent 23\.6 most_neighbours_max 831 '), sp('C31', '06', 'at_cap', 1385, 39, r'1\.529'), sp('C32', '06', 'below_cap', 4473, 60, r'2\.161'), sp('C33', '07', 'at_cap', 1385, 39, r'1\.526'), sp('C34', '07', 'below_cap', 4473, 59, r'2\.289'),
     sp('C35', '08', 'at_cap', 1385, 38, r'1\.907'), sp('C36', '08', 'below_cap', 4473, 56, r'2\.607'), out('C37', R + 'cl1179_start_cpu_01', r'^KNOWN PASS observed '), out('C40', R + 'cl1179_read_cpu_01', r'REFERENCE rc=0 3 seeds; SEARCH NDPNet_map_encoder.py:143 calls 198 calls over the cap 48 '),
     out('C41', Q, r'^2026-12-14T12:48:36\+08:00 RUN_START a_20261007_p1_t1 '), out('C42', L + r'7794_10.4.42.243\stdout.txt', r'^2d76c56ab7caee4bb34e91ec1c8f1c464432f41df9c0a7f830d398cbc4140f96  '), out('C43', L + r'7804_10.4.42.243\stdout.txt', r'^2026-12-14T12:47:31\+08:00 AFTER_WAIT$'), out('C44', Q, r'^3715671, 27230 MiB$'),
     out('C50', R + 'cl1148_full_read_01', r'^2026-12-14T11:14:03\+08:00 STEP start_common start 1 free 42961580032$'), out('C51', S, r'^21329096704 /mnt/renegade$'), out('C52', R + 'cl1179_space_01', r'^820832439\s+/mnt/renegade/thsxw/cl1148_ctrain$'),
     'N01 | nocode | 本会话这次的动作和设定；如实列出', 'N02 | nocode | 由上面几行实测推出的判断和估计']
tail = '```access\nREAD   | pc  | T5\\cl1179_approval_118_ctrain_ndp_resume_04_by_sha\nREAD   | pc  | T5\\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path\nREAD   | pc  | ' + B[:-1] + '\nWRITE  | pc  | ' + B + '*\nWRITE  | pc  | ' + L + '*\nWRITE  | 118 | /home/thsxw/cl1148_ctrain\nWRITE  | 118 | /mnt/renegade/thsxw/cl1148_ctrain\nWRITE  | 118 | /home/thsxw/dense_main118_20261214\nREAD   | 118 | /home/thsxw/ndp_hours118_20261211\nREAD   | 118 | /mnt/renegade/thsxw\nREAD   | 243 | /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210\nWRITE  | 243 | /mnt/disk1/thsxw/cl1167_ndpnet_repeat243\n```\n\n```claims\n' + '\n'.join(c) + '\n```\n'
body = (H / 'template_01.md').read_bytes().decode(); assert '\r' not in body and body.count('@@TAIL@@') == 1
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used
body = body.replace('@@TAIL@@', tail); Path(sys.argv[1]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
