"""Build the CL1077 report from template.md; every claim is checked here before it is written. Usage: python -B make_delivery.py <out .md (new)>"""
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
I = B + 'dense_n1zero118\\'; R = B + 'n0_entry\\records\\'; J = R + 'cl1077_fetch_01'; G = R + 'cl1147_progress_0425'; F = I + 'FACTS_CL1077_01.txt'; S = I + 'TOTALS_CL1077_01.txt'
D = r'T5\cl1077_release_dense_n1_zero_candidate_118\DISPATCH_CL1077_DENSE_N1_ZERO_118_r3.md'
assert hashlib.sha256(P(D).read_bytes()).hexdigest() == 'de7bf2f2da7af65c9b08fd5a368a5053bd84d0cbbe067412d7e37d6eefc553d6'
tot = lambda tag, s, f, w, m, h: out(tag, S, rf'^SEED {s} shards 12 of 12 windows 5858 rows 2996460 bitwise_equal_118_S0 2996460 gate_R failing_rows {f} failing_windows {w} top_differs 0 max_m {m} card_hours {h}$')
span = lambda tag, s, a, b: out(tag, F, rf'^SPAN {s} first start 2026-12-1{a}:\d\d\+08:00 last end 2026-12-1{b}:\d\d\+08:00$')
c = [sha('C01', D), sha('C02', J), sha('C03', B + r'dense_s0pre118\S0PRE_COMPARE_01.txt'),
     out('C04', J, r'^2026-12-14T04:18:56\+08:00 JOB_END lanes rc 0 0 shards done 36 of 36 free 37453516800 *$'), out('C05', F, r'^SHARDS 36 each started, ended, checked once; second attempts 0 run or check exits that are not 0 0$'),
     out('C06', J, r'^CHECK .*mode.: .pc., .windows.: 95, .rows.: 53723, .bitwise_equal.: 53723, '),
     tot('C10', 20261006, 3348, 3, r'5\.4738', r'10\.64'), tot('C11', 20261007, 8742, 7, r'3\.9133', r'10\.73'), tot('C12', 20261008, 12958, 13, r'7\.2251', r'10\.51'),
     out('C13', F, r'^WINDOWS 5858 with N1 draws 3247 without \(nobody outside\) 2611 draws 2996460$'),
     *(out(f'C1{i}', F, rf'^GATE_R {s} .* rows expected {r} .* N1 failing windows {w} rows {r} .* same windows and rows True$') for i, s, r, w in ((4, 20261006, 3348, 3), (5, 20261007, 8742, 7), (6, 20261008, 12958, 13))),
     out('C17', F, r'^RECEIPTS .* 36 of 36; bytes in all 29752688640$'), out('C18', F, r' negatives that failed as required 108 of 108$'), out('C19', F, r'^VERSIONS different lines 1 .* numpy 2\.2\.6 torch 2\.11\.0\+cu128 cuda 12\.8 cudnn 91900 '),
     out('C20', F, r'^CARDS .*RTX 4090 driver 615\.71\.09'), out('C21', F, r'^PROCESS_TABLE starts with an empty card 36 ends with an empty card 36 running: exactly one process 36$'), out('C22', F, r'^CARD_HOURS shards 31\.88 shortest 0\.851 longest 0\.939$'),
     span('C23', 20261006, '3T12:20', '3T22:59'), span('C24', 20261007, '3T12:20', '3T23:04'), span('C25', 20261008, '3T22:59', '4T04:18'), sha('C30', I + 'SHARD_RESULTS_CL1077.tsv'),
     *(sha(f'C{n}', f) for n, f in ((31, B + r'n0_entry\n0_ledger_r4.py'), (32, I + r'code\n1zero_job_02.sh'), (33, I + r'scripts\launch118_n1zero_02.sh'), (34, I + r'shards\SHARDS.json'), (35, I + r'code\check_n1zero.py'), (36, I + 'ACCEPTANCE_PLAN_N1ZERO118.md'),
                                    (37, I + 'PLAN_DIGESTS_N1ZERO_01.txt'), (38, I + 'PLAN_DIGESTS_N1ZERO_02.txt'), (39, I + r'tools\summarize_n1zero.py'), (40, I + r'tools\facts_n1zero.py'))),
     out('C41', J, r'^2026-12-13T12:12:46\+08:00 JOB_STOP dry run exit 1$'), out('C42', I + 'PC_ZERO_WINDOWS_01.txt', r'^12-11 rows: windows 53 in the list but without rows 42 those are exactly the windows without draws True '), out('C43', J, r'^2026-12-13T12:14:17\+08:00 DRYRUN_EXIT 0$'),
     out('C44', G, r'^37378412544$'), out('C45', G, r'^2026-12-14T04:20:05\+08:00 LANE_START gpu[01] ', 2), out('C46', G, r' START_CHECK_OK (?:densetnt)?(?:ndpnet)?$', 2),
     'N01 | nocode | 本会话这次的动作、自修说明和状态；如实列出', 'N02 | nocode | 由上面几行实测推出的判断']
tail = '```access\nREAD   | pc  | T5\\cl1077_release_dense_n1_zero_candidate_118\nREAD   | pc  | T5\\cl1076_gate_ndp_p2_and_dense_r4_s0_precheck\nREAD   | pc  | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\nWRITE  | pc  | ' + I + '*\nWRITE  | pc  | ' + R + '*\nWRITE  | pc  | ' + B + 'cl1147_118_abd\\*\n' \
       'WRITE  | 118 | /home/thsxw/dense_n1zero118_20261213\nREAD   | 118 | /home/thsxw/dense_s0pre118_20261213\nREAD   | 118 | /home/thsxw/cl1147_118_abd\n```\n\n```claims\n' + '\n'.join(c) + '\n```\n'
body = (H / 'template.md').read_bytes().decode(); assert '\r' not in body and body.count('@@TAIL@@') == 1
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used
body = body.replace('@@TAIL@@', tail)
Path(sys.argv[1]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
