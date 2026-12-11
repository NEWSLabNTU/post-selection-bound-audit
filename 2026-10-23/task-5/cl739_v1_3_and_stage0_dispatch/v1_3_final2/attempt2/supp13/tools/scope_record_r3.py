"""CL739 supp 13 check, properties 2, 3 and the ruling's item 4 (scope).
  scope: r3 == r2[0:2] + A + r2[2:6] + B + r2[6:136] + C + r2[136:]; A ends with '- 下面是 r2 的取代说明原文：';
         B == header + v1_3 lines 3-11, and r2 line 7 (which follows) == v1_3 line 12, so the v1_3 block is whole;
         nothing else differs.
  property 2: A holds the three sentences (unlock digest = package 07 copy digest; '仍是测试值' class superseded;
         07 changed before signing -> swap only the copy and rerun) and the line-reference table (90 rows; its content
         is checked by check_lineref_table.py); the facts stated in A are recomputed (tar digest and member count,
         the two changed files' digests, run_planted line counts, line of S07_TIMEOUT_S, SSH #3294 output, r2 digest).
  property 3: C equals the text rebuilt here from this script's own parse of fetch_final2/tests_supp11.log and
         faults.log.
usage: python -I -B scope_record_r3.py DISPATCH_DIR RECORD_R3"""
import hashlib
import os
import re
import sys
import tarfile

MINUS = '−'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def load(D):
    A2 = os.path.join(D, 'v1_3_final2', 'attempt2')
    env = {'A2': A2}
    env['r2'] = open(os.path.join(A2, 'FREEZE_RECORD_v1_3_r2.md'), encoding='utf-8').read().split('\n')
    env['r2sha'] = sha(open(os.path.join(A2, 'FREEZE_RECORD_v1_3_r2.md'), 'rb').read())
    env['v13'] = open(os.path.join(D, 'FREEZE_RECORD_v1_3.md'), encoding='utf-8').read().split('\n')
    env['v13sha'] = sha(open(os.path.join(D, 'FREEZE_RECORD_v1_3.md'), 'rb').read())
    for key, path in (('f2', os.path.join(A2, 'V1_3_PACKAGE_CL739_final2.tar')),
                      ('fin', os.path.join(D, 'V1_3_PACKAGE_CL739_final.tar'))):
        t = tarfile.open(path)
        env[key] = {m.name: t.extractfile(m).read() for m in t.getmembers() if m.isfile()}
        env[key + '_sha'] = sha(open(path, 'rb').read())
    env['ssh'] = open(os.path.join(D, '..', 'cl131_post_seed2_tools', 'phase_b', 'ssh_log', '3294_10.4.42.241',
                                   'stdout.txt'), encoding='utf-8').read()
    lg = os.path.join(A2, 'fetch_final2')
    env['tests'] = open(os.path.join(lg, 'tests_supp11.log'), encoding='utf-8').read()
    env['faults'] = open(os.path.join(lg, 'faults.log'), encoding='utf-8').read()
    return env


def expected_C(env):
    t, f = env['tests'], env['faults']
    p = {}
    for name in ('hang', 'sigblock'):
        m = re.search(r"CHECK P33\.r5_" + name + r" observed=\{'ended_after_s': (?P<t>[\d.]+), 'sigint_ignored': True, "
                      r"'rc': (?P<rc>-?\d+), 'stage': '(?P<st>\w+)', 'done': (?P<d>True|False)\} "
                      r"expected=ends within (?P<lim>[\d.]+) s", t)
        p[name] = m.groupdict()
    new, old = '/home/thsxw/cl131/planted_signal_cl739/s12_final2b/code', '/home/thsxw/cl131/planted_signal_cl739/code_final'
    wr = {(a, b): (c, d) for a, b, c, d in re.findall(r'(?m)^(\S+) (error|stall) elapsed (\S+) expected bounded \S+ rc (-?\d+)$', f)}
    vis = {}
    for m in re.finditer(r'(?m)^(\S+) (DONE\.json|MANIFEST\.json) visible (True|False) expected \S+$', f):
        rest = f[m.end():]
        stop = re.search(r'(?m)^(\S+ (DONE|MANIFEST)\.json visible|ok$)', rest)
        seg = rest[:stop.start()] if stop else rest
        e = re.search(r'END \S+ try01 rc=(-?\d+) (\w+)', seg)
        vis[(m.group(1), m.group(2))] = (m.group(3), e.groups() if e else None)
    ran = re.search(r'(?m)^Ran (\d+) tests in [\d.]+s\n\n(OK)$', f)
    r = lambda x: x.replace('-', MINUS)
    h, s = p['hang'], p['sigblock']
    return [
        '   - final2 的证据（补充 12 第二次构建，241，取回 `v1_3_final2/attempt2/fetch_final2/`；下面的数由 '
        '`supp13/tools/make_record_r3.py` 从其中的 `tests_supp11.log` 与 `faults.log` 读出）：',
        '     - P33：`hang` 在 `section 3 start` 后 %s s 结束，`sigblock` 在 %s s 结束（界限 %s s），rc %s / %s，阶段 %s / %s，'
        '`DONE.json` 都在（%s / %s）。' % (h['t'], s['t'], h['lim'], r(h['rc']), r(s['rc']), h['st'], s['st'], h['d'], s['d']),
        '     - 看门狗写记录报错与写记录阻塞两种注入（都在屏蔽信号的忙循环下）：final2（`s12_final2b/code`）分别在 %s s、%s s 结束，'
        'rc %s / %s；最终包（`code_final`）两种都没有在 %s s 内结束（日志记 elapsed %s，rc %s / %s），必须失败照旧失败。'
        % (wr[(new, 'error')][0], wr[(new, 'stall')][0], r(wr[(new, 'error')][1]), r(wr[(new, 'stall')][1]), h['lim'],
           wr[(old, 'error')][0] if wr[(old, 'error')][0] == wr[(old, 'stall')][0] else 'MIXED',
           r(wr[(old, 'error')][1]), r(wr[(old, 'stall')][1])),
        '     - 两份文件发布中断（写出第一个字节后 SIGKILL）：final2 在 `DONE.json` 处中断时目标文件不可见（visible %s），'
        '驱动判 %s（rc %s）；在 `MANIFEST.json` 处中断时目标文件不可见（visible %s），驱动判 %s（rc %s）。'
        '最终包两处中断后目标文件都可见（visible %s / %s）。故障套件 %s 项，结果 %s。'
        % (vis[(new, 'DONE.json')][0], vis[(new, 'DONE.json')][1][1], r(vis[(new, 'DONE.json')][1][0]),
           vis[(new, 'MANIFEST.json')][0], vis[(new, 'MANIFEST.json')][1][1], r(vis[(new, 'MANIFEST.json')][1][0]),
           vis[(old, 'DONE.json')][0], vis[(old, 'MANIFEST.json')][0], ran.group(1), ran.group(2)),
    ]


def run(r3, env):
    out, fails = [], []

    def check(name, obs, exp):
        ok = obs == exp
        out.append('CHECK %s observed=%r expected=%r %s' % (name, obs if len(repr(obs)) < 300 else repr(obs)[:300] + '...',
                                                            exp if len(repr(exp)) < 300 else repr(exp)[:300] + '...',
                                                            'PASS' if ok else 'FAIL'))
        if not ok:
            fails.append(name)

    r2, v13 = env['r2'], env['v13']
    check('head_r2_lines_1_2', r3[0:2], r2[0:2])
    marker = '- 下面是 r2 的取代说明原文：'
    hits = [i for i, x in enumerate(r3) if x == marker]
    check('A_end_marker_once', len(hits), 1)
    if len(hits) != 1:
        return fails, out
    iA = hits[0]
    A = r3[2:iA + 1]
    check('r2_lines_3_6_follow_A', r3[iA + 1:iA + 5], r2[2:6])
    B = ['- 下面是 v1_3 版（`FREEZE_RECORD_v1_3.md` %s…）的取代说明原文：' % env['v13sha'][:8]] + v13[2:11]
    j = iA + 5
    check('B_header_and_v1_3_lines_3_11', r3[j:j + len(B)], B)
    j += len(B)
    check('r2_line_7_equals_v1_3_line_12', r2[6], v13[11])
    check('r2_lines_7_136_follow_B', r3[j:j + 130], r2[6:136])
    k = len(r3) - len(r2[136:])
    check('r2_lines_137_end_at_tail', r3[k:], r2[136:])
    C = r3[j + 130:k]
    check('C_equals_text_from_logs', C, expected_C(env))
    check('total_lines', len(r3), len(r2) + len(A) + len(B) + len(C))
    # property 2: three sentences and facts in A
    a07 = sha(env['f2']['inputs/addendum07_bound.md'])
    s1 = [x for x in A if '解锁里的 `addendum07_sha256` 必须等于' in x]
    check('sentence1_present', len(s1), 1)
    check('sentence1_digest_is_package_copy', bool(s1) and s1[0].endswith('必须等于它的摘要 %s。' % a07), True)
    check('sentence2_present', A.count('  - 下面各版原文里“仍是测试值”“冻结时把该文件换成冻结版 07”一类句子不改，由本条取代。'), 1)
    s3 = [x for x in A if '07 在签字前再改' in x and '只换包内这一份副本' in x and '重跑相关检查' in x]
    check('sentence3_present', len(s3), 1)
    At = '\n'.join(A)
    m = re.search(r'SHA-256 ([0-9a-f]{64})，(\d+) 个文件', At)
    check('fact_final2_tar', m.groups() if m else None, (env['f2_sha'], str(len(env['f2']))))
    m = re.search(r'与最终包（([0-9a-f]{8})…）', At)
    check('fact_final_tar', m.group(1) if m else None, env['fin_sha'][:8])
    for fn, what in (('s07_watchdog.py', '超时处置'), ('run_planted.py', '两份 05 文件的发布方式')):
        m = re.search(r'`cl162/%s`（([0-9a-f]{8}) → ([0-9a-f]{8})，%s）' % (re.escape(fn), what), At)
        check('fact_digests_' + fn, m.groups() if m else None,
              (sha(env['fin']['cl162/' + fn])[:8], sha(env['f2']['cl162/' + fn])[:8]))
    diffs = sorted(n for n in env['f2'] if env['f2'][n] != env['fin'].get(n))
    check('fact_only_two_files_differ', diffs, ['cl162/run_planted.py', 'cl162/s07_watchdog.py'])
    nf = len(env['fin']['cl162/run_planted.py'].decode('utf-8').splitlines())
    n2 = len(env['f2']['cl162/run_planted.py'].decode('utf-8').splitlines())
    m = re.search(r'final2 的 `run_planted.py` 有 (\d+) 行，比最终包多 (\d+) 行', At)
    check('fact_line_counts', m.groups() if m else None, (str(n2), str(n2 - nf)))
    s07 = [i + 1 for i, x in enumerate(env['f2']['cl162/run_planted.py'].decode('utf-8').split('\n'))
           if x.startswith('S07_TIMEOUT_S = 3600')]
    m = re.search(r'final2 里 `S07_TIMEOUT_S = 3600` 在 `run_planted.py` 第 (\d+) 行', At)
    check('fact_S07_line', m.group(1) if m else None, str(s07[0]) if len(s07) == 1 else None)
    m = re.search(r'SSH #3294，(\S+?)）：本账号下命令行含 `s07_watchdog` 的进程为 (\d+)', At)
    obs = m.groups() if m else None
    ssh_ok = (re.search(r'(?m)^s07_watchdog_processes (\d+)$', env['ssh']).group(1),)
    check('fact_ssh_3294', (obs[0] in env['ssh'], obs[1]) if obs else None, (True, ssh_ok[0]))
    m = re.search(r'`FREEZE_RECORD_v1_3_r2.md` ([0-9a-f]{8})…', At)
    check('fact_r2_sha8', m.group(1) if m else None, env['r2sha'][:8])
    rows = [x for x in A if x.startswith('| ') and not x.startswith('| 行 |')]
    check('table_rows_in_A', len(rows), 90)
    return fails, out


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    D, rec = sys.argv[1:3]
    fails, out = run(open(rec, encoding='utf-8').read().split('\n'), load(D))
    print('\n'.join(out))
    print('failed checks: %d %s' % (len(fails), fails))
    print('RESULT=%s' % ('PASS' if not fails else 'FAIL'))
    sys.exit(1 if fails else 0)
