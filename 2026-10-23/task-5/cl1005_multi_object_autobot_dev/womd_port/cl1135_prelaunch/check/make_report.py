# -*- coding: utf-8 -*-
"""Report text plus claims; line numbers are looked up, each snippet must be on exactly the line found first."""
import hashlib
import os
T5 = '../../../'
HERE = 'cl1005_multi_object_autobot_dev/womd_port/cl1135_prelaunch/'
claims, tags = [], {}


def rel(p):
    return p if p.startswith('cl') and os.path.exists(T5 + p) else HERE + p


def sha(tag, p):
    h = hashlib.sha256(open(T5 + rel(p), 'rb').read()).hexdigest()
    claims.append('%s | sha | T5\\%s | %s' % (tag, rel(p).replace('/', '\\'), h))
    tags[tag] = h


def line(tag, p, s):
    L = open(T5 + rel(p), encoding='utf-8').read().split('\n')
    i = [k for k, l in enumerate(L, 1) if s in l]
    assert i, (p, s)
    claims.append('%s | line | T5\\%s | %d | contains "%s"' % (tag, rel(p).replace('/', '\\'), i[0], s))


D = 'cl1135_owner_2334_rulings_and_multiobject_womd_sign/DISPATCH_CL1135_MULTIOBJ_WOMD_PREFLIGHT_B_AND_LAUNCHER.md'
C = 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/'
F = [('C20', 'code/launch_formal.sh', '起跑脚本（P-4 到 P-7）'), ('C21', 'code/make_release.py', '放行生成脚本（P-8）'), ('C22', 'code/shared_log_start.py', '总日志开始行（P-9）'), ('C23', 'code/shared_log_end.py', '总日志结束行（P-9）'),
     ('C24', 'code/preflight_b.py', '预检 b 第一版'), ('C25', 'code/preflight_b_r2.py', '预检 b 第二版'), ('C26', 'code/diag_p2.py', 'P-2 诊断，不作判定')]
G = [('C30', C + 'provider.py', 'provider.py'), ('C31', C + 'arms.py', 'arms.py'), ('C32', C + 'seed_main.py', 'seed_main.py'), ('C33', C + 'environment.py', 'environment.py')]
sha('C01', D); sha('C02', 'ACCEPTANCE_PLAN_CL1135.md'); sha('C03', 'ACCEPTANCE_PLAN_CL1135_ADD01.md')
line('C04', 'records/PLAN_SHA256.txt', '2026-12-13T23:59:16+08:00'); line('C05', 'records/PLAN_SHA256.txt', '2026-12-14T00:08:24+08:00')
line('C06', 'records/C_DEPLOY_01.txt', '2026-12-13T23:57:53+08:00 gpu0 free_mib=27778'); line('C07', 'records/H_RUN_B_R2_01.txt', '2026-12-14T00:08:25+08:00')
R = 'fetched/pre_b_r2.log'
line('C08', R, 'P1_registered_load_in_formal_order PASS'); line('C09', R, 'P1_must_fail PASS'); line('C10', R, 'P1_state_before_the_load PASS')
line('C11', R, '"stopped": "IndexError: index 0 is out of bounds for axis 0 with size 0", "selected": 202'); line('C12', R, 'P2_must_fail FAIL {"ran": false}'); line('C13', R, 'P3_no_access PASS')
line('C14', R, 'PREFLIGHT B FAIL'); line('C15', R, 'P3_guard_refuses PASS')
line('C16', 'fetched/diag_p2.log', "('ok', 'ok')\": 199, \"('stops', 'fails')\": 1"); line('C17', 'fetched/diag_p2.log', "('00020', 53, 'stops', 'fails'"); line('C18', 'records/J_EXCLUDED_02.txt', "9 ('IndexError', 'index 0 is out of bounds for axis 0 with size 0', 'common_utils.py', 'find_true_segments', 197")
line('C19', C + 'provider.py', "if row.get('cached') and valid.all():"); line('C27', 'fetched/diag_p2.log', '1 full scene  IndexError: index 0 is out of bounds for axis 0 with size 0'); line('C29', 'fetched/diag_p2.log', 'datasets/common_utils.py:197 <listcomp>'); line('C28', 'fetched/diag_p2.log', '1 history only IndexError: index 0 is out of bounds for axis 0 with size 0')
for t, p, _ in F + G:
    sha(t, p)
for t, (_, p, n) in zip(('C34', 'C35', 'C36', 'C37'), G):
    line(t, 'records/B_SURVEY_01.txt', tags[_])
line('C40', 'records/P4_TEXT_01_UTF8.txt', 'CHECK_LAUNCHER_TEXT PASS'); line('C41', 'records/P4_TEXT_MUST_FAIL_02_UTF8.txt', 'CHECK_LAUNCHER_TEXT FAIL'); line('C42', 'fetched/chain.log', 'NOT STARTED: three arguments are needed')
line('C43', 'fetched/chain.log', 'NOT STARTED: run folder exists'); line('C44', 'fetched/chain.log', 'the gate is 40000 MiB'); line('C45', 'fetched/chain.log', 'start rc=0'); line('C46', 'fetched/launch/END_FACTS.json', '"exit_code": 0')
line('C47', 'fetched/launch/DURING.txt', 'free_mib=20445'); line('C48', 'fetched/launch/DURING.txt', 'user=thsxw used_mib=4416'); line('C49', 'fetched/chain.log', 'CHECK_RELEASE PASS'); line('C50', 'records/P9_LOG_TEST_01_UTF8.txt', 'TEST_SHARED_LOG PASS')
line('C51', 'records/CHECK_REHEARSAL_02_UTF8.txt', "CHECK_REHEARSAL FAIL: ['P-1..3 preflight verdict', '  P2_must_fail: false items', '  P2_training_scenes: false items']"); line('C52', 'records/DESTRUCTIVE_SCAN_01.txt', 'files scanned')
line('C53', 'cl1135_owner_2334_rulings_and_multiobject_womd_sign/CLAIMS_DISPATCH_CL1135_MULTIOBJ_WOMD_PREFLIGHT_B_AND_LAUNCHER.txt', 'RESULT: PASS')
line('C54', 'records/DIFF_preflight_b_r2.txt', '+++ preflight_b_r2.py'); line('C55', 'records/G_DIAG_01.txt', '/mnt/evo/thsxw/womd_train -> /home/thsxw/cl829_evo_relocated_20261202/womd_train link'); line('C56', 'fetched/pre_b_r2.rc', 'preflight_b_r2 rc=0'); line('C57', 'cl436_womd_reader_implementation/REPORT_CL436_SUPPLEMENT_03.md', '00008')
line('C58', 'fetched/launch/EXIT', '0'); line('C59', 'records/K_CALLER_01.txt', '"unitraj_root"'); line('C60', 'fetched/chain.log', 'process: 3060725 thsxw     19')
body = open('check/REPORT_BODY.md', encoding='utf-8').read().replace('\r\n', '\n')
body = body.replace('@@SCRIPTS@@', '\n'.join('| %s | `%s` | `%s` | [%s] |' % (n, p, tags[t], t) for t, p, n in F))
body = body.replace('@@DEPLOYED@@', '\n'.join('| `%s` | `%s` | [%s][%s] |' % (n, tags[t], t, u) for (t, p, n), u in zip(G, ('C34', 'C35', 'C36', 'C37'))))
body = body.replace('@@PLAN@@', tags['C02']).replace('@@ADD@@', tags['C03'])
import sys
open(sys.argv[1], 'x', encoding='utf-8', newline='\n').write(body + '\n```claims\n' + '\n'.join(claims) + '\nN01 | nocode | 执行方的陈述、范围说明、建议与没有查到的事项\n```\n')
