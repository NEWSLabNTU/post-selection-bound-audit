# -*- coding: utf-8 -*-
"""Report body plus claims; a line number is that of the first line holding the snippet."""
import re
import hashlib
import sys
T5 = '../../../../'
L = 'cl1005_multi_object_autobot_dev/womd_port/cl1135_prelaunch/'
S = L + 's01/'
C = 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/'
claims, tags = [], {}


def sha(tag, p):
    h = hashlib.sha256(open(T5 + p, 'rb').read()).hexdigest()
    claims.append('%s | sha | T5\\%s | %s' % (tag, p.replace('/', '\\'), h))
    tags[tag] = h


def line(tag, p, s, nth=0):
    t = open(T5 + p, encoding='utf-8').read().split('\n')
    i = [k for k, x in enumerate(t, 1) if s in x]
    assert len(i) > nth and '|' not in s, (tag, p, s)
    claims.append('%s | line | T5\\%s | %d | contains "%s"' % (tag, p.replace('/', '\\'), i[nth], s))


sha('C01', 'cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135/SUPP01_CL1135_PROPERTIES_REPLACED_AFTER_REVIEW.md')
sha('C02', 'cl1145_ruling_cl1135_p2_stop_and_owner_sign_words/RULING_CL1145_P2_STOP_IDENTITY_CHECK_AND_R3.md')
sha('C03', 'cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135/SUPP01_CL1135_PROPERTIES_REPLACED_AFTER_REVIEW.md')
Q2, Q3, SRC, SRC2 = S + 'fetched/q/q2.log', S + 'fetched/q/q3.log', S + 'records/Q3_SOURCE.txt', S + 'records/Q3_SOURCE_2.txt'
for t, p, s in [('C10', Q2, 'Q-2 SAME'), ('C11', Q2, 'first start 2026-12-06T00:07:31+08:00'), ('C12', Q2, '1 cache and its index SAME'), ('C13', Q2, '2 list to scan SAME'), ('C14', Q2, '3 UniTraj source tree SAME'), ('C15', Q2, '4 Stage0 code SAME'),
                ('C16', Q2, '5 interpreter environment SAME'), ('C17', Q2, '98 entries then, 98 now, equal True'), ('C18', Q2, '20261006 {"scenes_looked_up": 5867, "scenes_in_census": 5867, "cached_and_all_30_frames_valid": 5858, "not_cached": 9'),
                ('C18b', Q2, '20261007 {"scenes_looked_up": 5867, "scenes_in_census": 5867, "cached_and_all_30_frames_valid": 5858, "not_cached": 9'), ('C18c', Q2, '20261008 {"scenes_looked_up": 5867, "scenes_in_census": 5867, "cached_and_all_30_frames_valid": 5858, "not_cached": 9'),
                ('C19', Q2, '"cached_windows_of_our_config_equal_the_native_scenes_then": true, "never_interrupted": true'), ('C1A', Q2, '"negatives_right": true'), ('C1B', Q2, 'newest ctime 2026-11-09T23:42:00+08:00'), ('C1C', Q2, 'newest ctime 2026-11-14T23:20:00+08:00'), ('C1D', Q2, 'newest ctime 2026-11-09T23:38:53+08:00'),
                ('C50', Q3, 'common_utils.py f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a same as read: True'), ('C51', Q3, 'base_dataset.py c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3 same as read: True'), ('C52', Q3, 'lines 22 of 22 hold'), ('C53', Q3, 'must fail, one file changed -> accepted: False'), ('C5H', Q3, 'random number use  common_utils.py:250'),
                ('C54', S + 'fetched/chain.log', 'find_true_segments:197 > <listcomp>:197'), ('C55', SRC, "polyline_index = polyline_dict.get('polyline_index', None)"), ('C56', SRC, 'polyline_segment = all_polylines[:, polyline_index[0]:polyline_index[1]]'), ('C57', SRC, "cur_info['polyline_index'] = (point_cnt, point_cnt + len(cur_polyline))"), ('C58', SRC, "map_feat = scenario['map_features']"),
                ('C59', SRC, 'cur_polyline = np.zeros((0, 7), dtype=np.float32)'), ('C5A', SRC2, 'new_distances = np.arange(0, max_distance, step)'), ('C5B', SRC2, 'polyline_pre[0] = polyline[0]'), ('C5C', SRC, 'in_range_mask = (abs(polyline_segment_x) < map_range)'), ('C5D', SRC, 'center_objects_list.append(obj_trajs_full[obj_idx, current_time_index])'), ('C5E', SRC, "ret['current_time_index'] = self.config['past_len'] - 1"),
                ('C5F', SRC, "if self.config['only_train_on_ego']:"), ('C5G', SRC, "'track_index': [ret['sdc_track_index']],")]:
    line(t, p, s)
CH = S + 'fetched/chain.log'
line('C5I', CH, 'scenes whose arguments are identical, full against history-only: 972'); line('C5J', CH, "2 ('full IndexError: index 0 is out of bounds for axis 0 with size 0', 'history-only IndexError"); line('C5K', CH, 'chosen 200 spare 2 excluded before the choice was full 1')
line('C5L', S + 'records/PREFLIGHT_SHOWN.txt', "'scenario_id': '904fb7425ad2cbd3'")
for t, c in (('C20', 'positive'), ('C2A', 'neg_load'), ('C2B', 'neg_mask'), ('C2C', 'neg_guard')):
    line(t, CH, 'PREFLIGHT B %s PASS' % c)
PP, NL, NM, NG = [S + 'fetched/pre_%s.log' % c for c in ('positive', 'neg_load', 'neg_mask', 'neg_guard')]
line('C21', PP, 'P2_training_scenes PASS'); line('C22', L + 'fetched/pre_b_r2.log', '"stopped": "IndexError: index 0 is out of bounds for axis 0 with size 0"'); line('C23', PP, 'P1_registered_load_in_formal_order PASS'); line('C24', S + 'records/PREFLIGHT_SHOWN.txt', 'window_candidates_stage0_v2 ', 0) if False else None
line('C24', NL, 'P1_must_fail PASS'); line('C25', S + 'records/PREFLIGHT_SHOWN.txt', 'unitraj.datasets.base_dataset'); line('C26', NM, 'P2_must_fail PASS'); line('C27', PP, 'P3_no_access PASS'); line('C28', NG, 'P3_must_fail PASS'); line('C29', S + 'records/PREFLIGHT_SHOWN.txt', 'real mode is not approved here')
line('C1E', S + 'records/PREFLIGHT_SHOWN.txt', '/home/thsxw/cl133/src/MetaDrive/metadrive/__init__.py'); line('C1F', S + 'records/PREFLIGHT_SHOWN.txt', 'scenarionet/__init__.py')
SL = 'cl131_post_seed2_tools/phase_b/ssh_log/7502_10.4.42.241/stdout.txt'
line('C1G', SL, 'XDG_CACHE_HOME'); line('C1H', SL, 'export PYTHONPATH=')
ENV = S + 'fetched_env/v4_env.sh'
CK, C2 = S + 'records/CHECK_S02.txt', S + 'fetched_s02/chain.log'
line('C30', CK, 'CHECK_S01 51 items, 0 different PASS'); line('C40', CH, 'start rc=4'); line('C41', C2, 'start rc=0')
FE = S + 'records/R6_FETCH_S02.txt'
line('C42', FE, "womd/formal*': No such file or directory"); line('C43', FE, 'c870ea671892d7ed1a2df2c4b809cb251d54ce3715c436e1d327d080ef3cec73  deploy.tar'); line('C9C', FE, '071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77  ../cfg_v4/config_real.json')
P4 = S + 'records/P4_STATIC_r2.txt'
line('C60', P4, 'number of tokens'); line('C61', P4, 'lines in which the callers differ'); line('C62', CK, 'P-4 reasons'); line('C63', C2, 'at_the_gate'); line('C64', CK, 'P-5, P-7 unit cases'); line('C65', CK, 'P-5 second start refused'); line('C66', CK, 'P-6 check of the evidence'); line('C67', CK, 'P-6, P-7 evidence cases')
line('C68', CK, 'P-6, P-7 exit status in three places'); line('C69', C2, 'pid_of_the_shell'); line('C6A', CK, 'P-7 a process that leaves at once: not confirmed'); line('C6B', C2, 'RELEASE ACCEPTED, locators 5867'); line('C6C', CK, 'P-8 reasons'); line('C6D', S + 'records/P9_CASES_r2.txt', 'TEST_SHARED_LOG cases 18 checks PASS'); line('C6E', S + 'records/P9_REHEARSE_r2.txt', 'TEST_SHARED_LOG rehearse 2 checks PASS'); line('C6F', S + 'records/P9_CLOSE_r2.txt', 'TEST_SHARED_LOG close 5 checks PASS')
line('C6G', S + 'fetched_s02/ev/DURING.txt', 'user=thsxw used_mib=4416'); line('C6H', CK, 'smallest 16943 MiB; failed samples 0'); line('C6I', S + 'fetched_s02/ev/GATE.txt', 'evo_bytes=158110109696')
sha('C70', S + 'stage_r2/check_release.py')
A = [('C71', 'call_formal.sh', '正式起跑'), ('C72', 'wmo_start_common.sh', '门、采证、监视的公共文件'), ('C73', 'wmo_evidence.py', '退出后的四件事与采证检查'), ('C74', 'make_release.py', '放行生成（签字摘要未填）')]
B = [('C75', 'call_rehearsal.sh', '演练起跑'), ('C76', 'fill_ruling_sha.py', '填签字摘要'), ('C77', 'verify_release.py', '放行核验'), ('C78', 'shared_log.py', '总日志开始行、读回、结束行，在 PC 上跑')]
for t, n, _ in A + B:
    sha(t, S + 'stage_r2/' + n)
for t, n in (('C7A', 'preflight_b_r3.py'), ('C7B', 'select_training_scenes.py')):
    sha(t, S + 'stage/' + n)
sha('C7C', S + 'src/q2_identity.py'); sha('C7D', S + 'src/q3_source_check.py')
line('C80', CH, 'digests of what is deployed')
DEP = [('C81', 'env.sh', 'a5f698b3da720bc8fca7e2fa6fe30019059bb1843de807a2eb4d0faa5a239425'), ('C82', 'provider.py', 'b4e841c76a2fa20f2877af1753481f35ee8bc0fefade4d7c5fdf661c72728dfc'), ('C83', 'arms.py', 'acdae238b5a855b1fe33fb16c459f98e7734fc0885dc76a437516819662f8bb7'), ('C84', 'seed_main.py', 'c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a'), ('C85', 'environment.py', 'de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1'), ('C86', 'preflight.py', '91487a8bd37d53ef1d8faed6cf36fa33e1dfa8e227dba539efeeded43a66ff7f')]
for t, n, h in DEP:
    line(t, CH, h)
    sha(t + 'p', C + n if n != 'env.sh' else ENV)
    assert tags[t + 'p'] == h, n
PL = [('C90', 'ACCEPTANCE_PLAN_CL1145_Q2_Q3.md'), ('C91', 'ACCEPTANCE_PLAN_CL1142_P1_P9.md'), ('C92', 'ACCEPTANCE_PLAN_CL1142_P1_P9_ADD01.md')]
when = {}
for x in open(T5 + S + 'records/PLAN_SHA_S01.txt', encoding='utf-8'):
    f = x.split()
    when[f[2]] = (f[0][:19].replace('T', ' '), f[1])
for t, n in PL:
    sha(t, L + n)
    assert when[n][1] == tags[t], n
sha('C93', S + 'records/STAGE_SHA256.txt'); sha('C94', S + 'records/STAGE_R2_SHA256.txt'); sha('C95', S + 'records/r2_DIFF_call_formal.sh__call_rehearsal.sh.txt')
line('C96', C + 'environment.py', 'libc.prctl(PR_SET_DUMPABLE, 0, 0, 0, 0)'); line('C97', S + 'records/R_DIAG_EXE.txt', 'Permission denied'); sha('C98', S + 'records/DIFF_r1_r2.txt'); line('C99', S + 'records/CHECK_S01.txt', 'P-1..3 positive: check groups'); line('C9A', S + 'records/PLAN_SHA_S01.txt', 'check/check_s02_b.py'); line('C9B', S + 'records/DESTRUCTIVE_SCAN_S2.txt', 'files scanned 96 hits 0')
body = open('check/REPORT_BODY_S.md', encoding='utf-8').read()
tab = lambda rows: '| 文件 | 用途 | SHA-256 | 出处 |\n|---|---|---|---|\n' + '\n'.join('| `%s` | %s | `%s` | [%s] |' % (n, w, tags[t], t) for t, n, w in rows)
body = body.replace('@@APPROVE@@', tab(A) + '\n\n配套的 [N01]：\n\n' + tab(B + [('C7A', 'preflight_b_r3.py', '预检 b 第三版，在 `s01/stage/`'), ('C7B', 'select_training_scenes.py', '选训练场景，在 `s01/stage/`'), ('C7C', 'q2_identity.py', '六样身份，在 `s01/src/`'), ('C7D', 'q3_source_check.py', '源码身份，在 `s01/src/`')]))
body = body.replace('@@DEPLOYED@@', '| 文件 | SHA-256 | 出处 |\n|---|---|---|\n' + '\n'.join('| `%s` | `%s` | [%s][%sp] |' % (n, h, t, t) for t, n, h in DEP))
body = body.replace('@@PLANS@@', '| 文件 | 登记时刻 | SHA-256 | 出处 |\n|---|---|---|---|\n' + '\n'.join('| `%s` | %s | `%s` | [%s] |' % (n, when[n][0], tags[t], t) for t, n in PL))
assert '@@' not in body
new = {}                                              # the gate reads tags made of digits only
for c in claims:
    new[c.split(' ')[0]] = 'C%02d' % (len(new) + 1)
claims = [new[c.split(' ')[0]] + c[len(c.split(' ')[0]):] for c in claims]
used = set(re.findall(r'\[(C\w+)\]', body))
print('tags without claim', used - set(new), '; claims without tag', set(new) - used)
body = re.sub(r'\[(C\w+)\]', lambda m: '[%s]' % new[m.group(1)], body)
text = body + '\n```claims\n' + '\n'.join(claims) + '\nN01 | nocode | 执行方的陈述、读源码得出的结论、范围说明、建议与没有查到的事项\n```\n'
open(sys.argv[1], 'x', encoding='utf-8', newline='\n').write(text)
print(hashlib.sha256(text.encode()).hexdigest(), len(claims))
