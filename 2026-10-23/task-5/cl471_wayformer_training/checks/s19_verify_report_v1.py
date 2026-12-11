"""Verify REPORT_CL471_CL565_PACKAGE_STOP_20261123.md against the records.  Written and hashed before it is run; named files only.
A  every 64-hex in the report is the SHA of the first backticked path on that line
B  every backticked backslash path of this task exists; a line number after it is within the file
C  the figures below stand both in the report and in their record
Not compared: wording, inferences, the decisions and proposals."""
import collections
import hashlib
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent.parent
text = (H / 'REPORT_CL471_CL565_PACKAGE_STOP_20261123.md').read_text(encoding='utf-8')
count = collections.Counter()
bad = []


def resolve(p):
    rel = pathlib.PureWindowsPath(p).as_posix()
    return (H.parent if rel.startswith(('cl565_', 'cl570_')) else H) / rel


def rec(rel):
    return (H / 'records' / rel).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')


def check(kind, ok, what):
    count[kind] += 1
    print('%s %s %s' % ('OK' if ok else 'DIFF', kind, what))
    if not ok:
        bad.append(what)


for line in text.split('\n'):
    ticks = re.findall(r'`([^`]+)`', line)
    for h in [t for t in ticks if re.fullmatch(r'[0-9a-f]{64}', t)]:
        f = resolve(ticks[0])
        check('A', f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest() == h, ticks[0])
    for t in ticks:
        m = re.fullmatch(r'((?:records|checks|remote|entry|cl565_\w+|cl570_\w+)\\[^ :]+)(?::(\d+)(?:-(\d+))?)?', t) \
            or re.fullmatch(r'(REPORT_[\w-]+\.md)(?::(\d+)(?:-(\d+))?)?', t)
        if m:
            f = resolve(m.group(1))
            ok = f.is_file()
            if ok and m.group(2):
                ok = int(m.group(3) or m.group(2)) <= len(f.read_bytes().split(b'\n'))
            check('B', ok, t)

FIG = [('切换 83', 's19_rehearsal_switch_1.txt', 'PACKAGE_REHEARSAL group=switch part=0/1 cases=83 of 83 differences=0'),
       ('其他 24', 's19_rehearsal_other_1.txt', 'PACKAGE_REHEARSAL group=other part=0/1 cases=24 of 24 differences=0'),
       ('6 项，0 不同；30 次解除全被拒', 's19_release_cycle_1.txt', 'RELEASE_CYCLE items=6 differences=0'),
       ('30 次解除全被拒', 's19_release_cycle_1.txt', 'observed 30 sends; rc [3]'),
       ('实测延迟 60、61、60 秒', 's19_release_cycle_1.txt', 'DELAYS loop error after the waiting line before it (s): [60.0, 61.0, 60.0]'),
       ('14 项，0 不同', 's19_transport_3.txt', 'TRANSPORT items=14 differences=0'),
       ('10 项，0 不同', 's19_env_query_2.txt', 'ENV_QUERY_REHEARSAL items=10 differences=0'),
       ('7 项，0 不同', 's19_preswitch_judge_1.txt', 'PRESWITCH items=7 differences=0'),
       ('13:27:09 返回 `RELEASED`', 's19_release_race_demo_1.txt', 'HOLD_CL522.released 2026-11-23T13:27:09'),
       ('13:27:08 的 loop error', 's19_release_race_demo_1.txt', '2026-11-23T13:27:08+0800 loop error TimeoutExpired'),
       ('43 项 0 不同', 's19_rederive_agents_2.txt', 'REDERIVE items=43 differences=0'),
       ('每卡一行、按序号、rc 0', 's19_ecc_query_142_2.txt', '0, 0, 0, Enabled\n1, 0, 0, Enabled\nrc=0'),
       ('D_RESTART = D_LAUNCH = 4200 秒', 's19_rederive_agents_2.txt', 'OK   E D_RESTART recomputed 4200 = alarm v3.1 constant'),
       ('4200 + 600 = 4800 秒', 's19_rederive_agents_2.txt', 'OK   E D_THIRD recomputed 4800 = alarm v3.1 constant'),
       ('212 项，0 不同', 's19_watch_drill_4.txt', 'WATCH_DRILL items=212 differences=0'),
       ('发射 61', 's19_chain5_launch_1.txt', 'CHAIN_REHEARSAL mode=launch items=61 differences=0'),
       ('第三颗 48', 's19_chain5_third_1.txt', 'CHAIN_REHEARSAL mode=third items=48 differences=0'),
       ('检查器拒绝 40', 's19_chain5_checker_refuses_1.txt', 'CHAIN_REHEARSAL mode=checker_refuses items=40 differences=0'),
       ('冻结失败 36', 's19_chain5_freeze_fails_1.txt', 'CHAIN_REHEARSAL mode=freeze_fails items=36 differences=0'),
       ('32 项，0 不同', 's19_counts_4.txt', 'COUNT_REHEARSAL items=32 differences=0'),
       ('`ad0662e95a45e71b`', 's19_chain5_launch_1.txt', "['ad0662e95a45e71b', 'ad0662e95a45e71b', 'ad0662e95a45e71b', 'ad0662e95a45e71b']"),
       ('`no_run_left`', 's19_chain5_third_1.txt', "'no_run_left'"),
       ('重推 v2b：46 项，0 不同', 's18_rederive_agents_2b.txt', 'REDERIVE items=46 differences=0'),
       ('880 处出处、985 个片段，0 不同', 's19_verify_final_tables_1.txt', 'FINAL_TABLES citations=880 fragments=985 differences=0'),
       ('共 42 条', 's19_review_summary_1.txt', 'SUMMARY findings=42'),
       ('重 3 条确认', 's19_review_summary_1.txt', "('major/confirmed', 3)"),
       ('轻 15 条确认', 's19_review_summary_1.txt', "('minor/confirmed', 15)"),
       ('记录 19 条确认', 's19_review_summary_1.txt', "('note/confirmed', 19)"),
       ('5 条不确定', 's19_review_summary_1.txt', "('note/uncertain', 5)"),
       ('preswitch_2.txt.judge`（1 不同）', 's19_rehearsal_other_1/preswitch_2.txt.judge', 'PRESWITCH items=7 differences=1'),
       ('preswitch_3.txt.judge`（5 不同）', 's19_rehearsal_other_1/preswitch_3.txt.judge', 'PRESWITCH items=7 differences=5'),
       ('10 个代理、188 次调用，越界 0', 's19_workflow_scope_1.txt', 'AGENT_SCOPE agents=10 calls=188 outside=0 prompts_without_rule13=0'),
       ('142 次调用', 's19_agent_scope_1.txt', "'calls': 142"),
       ('83 次调用、79 处命中', 's19_scan_stdout.txt', 'tool calls scanned 83 hits 79'),
       ('Write 工具写入 25 处', 's19_scan_stdout.txt', 'file_tool_write unprotected 25'),
       ('重定向 54 处', 's19_scan_stdout.txt', 'redirect_truncate noclobber 54'),
       ('共 51 份', 's19_scan_stdout.txt', 'SCANNED transcripts=51 scanner_failures=0'),
       ('13:27:44', 's19_hold_look_142_2.txt', 'NOW 2026-11-23T13:27:44'),
       ('1,592,846,487,552 字节', 's19_hold_look_142_2.txt', 'AVAIL /home 1592846487552'),
       ('4,450 MiB', 's19_gpu_owner_142_2.txt', '0, 4450 MiB'),
       ('守护 1176095、打包守护 978136', 's19_hold_look_142_2.txt', 'repack_pids [978136 ]'),
       ('守护 1176095、打包守护 978136', 's19_hold_look_142_2.txt', 'daemon_pids [1176095 ]'),
       ('20 批打包、20 批中转', 's19_hold_look_142_2.txt', 'ok_markers 20'),
       ('13:22:27', 's19_local_status_1328.txt', 'newest=2026-11-23T13:22:27'),
       ('12:06:14', 's19_own_judgment_before_agents.time', '2026-11-23T12:06:14'),
       ('12:31:52', 's19_own_judgment_addendum_cl570.time', '2026-11-23T12:31:52'),
       ('12:58:21', 's19_own_judgment_before_review.time', '2026-11-23T12:58:21'),
       ('日志 130–135 号', 's19_preswitch_look_142_1.txt', '[ssh_log] #130 '),
       ('日志 130–135 号', 's19_hold_look_142_2.txt', '[ssh_log] #135 '),
       ('43 项 1 不同', 's19_rederive_agents_1.txt', 'REDERIVE items=43 differences=1')]
for shown, rel, want in FIG:
    check('C', shown in text and want in rec(rel), shown)

parts = [re.search(r'cases=(\d+) of 46 differences=(\d+)', rec('s19_rehearsal_release_p%d_1.txt' % p)) for p in range(6)]
check('C', '解除 46' in text and all(parts) and sum(int(m.group(1)) for m in parts) == 46 and all(m.group(2) == '0' for m in parts), 'release parts 46/0')
cyc = rec('s19_release_cycle_1.txt')
check('C', '18 次最新一行是 loop error、12 次条件行太新' in text and cyc.count('the newest log line is not a waiting line') == 18
      and len(re.findall(r'^SEND .*the newest log line is only', cyc, re.M)) == 12, 'cycle refusals 18/12')
cls = collections.Counter(x.split()[1] for x in rec('s19_agent_scope_classify_1.txt').splitlines() if x.startswith('CLASS '))
check('C', '11 次是提示里点名的文件，3 次是代理自己写的，7 次' in text and cls == {'named_in_prompt_or_message': 11, 'written_by_this_agent': 3, 'neither': 7},
      'classification %s' % dict(cls))
scan = rec('s19_scan_stdout.txt')
sec = lambda a: scan.split('##### agent-%s' % a)[1].split('#####')[0]
w = sum(int(x) for a in ('a79185023baa6f518', 'aeff1c3a23f1b0192') for x in re.findall(r'file_tool_write unprotected (\d+)', sec(a)))
r = sum(int(x) for a in ('a79185023baa6f518', 'aeff1c3a23f1b0192') for x in re.findall(r'redirect_truncate unprotected (\d+)', sec(a)))
check('C', '写入 9 处，重定向 9 处' in text and (w, r) == (9, 9), 'agent writes/redirects %d/%d' % (w, r))
check('C', '50 份代理记录' in text and scan.count('\n##### agent-') == 50, 'agent transcripts %d' % scan.count('\n##### agent-'))
print('VERIFY A=%d B=%d C=%d differences=%d %s' % (count['A'], count['B'], count['C'], len(bad), bad))
sys.exit(1 if bad else 0)
