"""Verify REPORT_CL471_CL555_PACKAGE_STOP_20261123.md against the records.  Written and hashed before it is run; named files only.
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
text = (H / 'REPORT_CL471_CL555_PACKAGE_STOP_20261123.md').read_text(encoding='utf-8')
count = collections.Counter()
bad = []


def resolve(p):
    rel = pathlib.PureWindowsPath(p).as_posix()
    return (H.parent if rel.startswith('cl555_') else H) / rel


def rec(rel):
    return (H / rel).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')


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
        m = re.fullmatch(r'((?:records|checks|remote|entry|cl555_\w+)\\[^ :]+)(?::(\d+)(?:-(\d+))?)?', t) \
            or re.fullmatch(r'(REPORT_[\w-]+\.md)(?::(\d+)(?:-(\d+))?)?', t)
        if m:
            f = resolve(m.group(1))
            ok = f.is_file()
            if ok and m.group(2):
                ok = int(m.group(3) or m.group(2)) <= len(f.read_bytes().split(b'\n'))
            check('B', ok, t)
# section-2 style references written as `:100`, `:114` after a full path on the same line are checked through the full path only

R = 'records/'
FIG = [('切换 80', R + 's18_rehearsal_switch_1.txt', 'PACKAGE_REHEARSAL group=switch cases=80 differences=0'),
       ('解除 40', R + 's18_rehearsal_release_1.txt', 'PACKAGE_REHEARSAL group=release cases=40 differences=0'),
       ('其他 21', R + 's18_rehearsal_other_1.txt', 'PACKAGE_REHEARSAL group=other cases=21 differences=0'),
       ('68 个间隔，600–602 秒', R + 's18_condition_intervals_1.txt', 'INTERVALS a_neighbours n=68 min=600.0 max=602.0 over_720=0'),
       ('44 个，120–121 秒', R + 's18_condition_intervals_1.txt', 'INTERVALS b_other_lines_between n=44 min=120.0 max=121.0 over_720=0'),
       ('最大 602', R + 's18_condition_intervals_1.txt', 'CONDITION_INTERVALS max=602 over_720=0'),
       ('发射 52', R + 's18_chain_launch_1.txt', 'CHAIN_REHEARSAL mode=launch items=52 differences=0'),
       ('第三颗 39', R + 's18_chain_third_1.txt', 'CHAIN_REHEARSAL mode=third items=39 differences=0'),
       ('检查器拒绝 31', R + 's18_chain_checker_refuses_1.txt', 'CHAIN_REHEARSAL mode=checker_refuses items=31 differences=0'),
       ('冻结失败 27', R + 's18_chain_freeze_fails_1.txt', 'CHAIN_REHEARSAL mode=freeze_fails items=27 differences=0'),
       ('替身演练 10 项，0 不同', R + 's18_env_query_1.txt', 'ENV_QUERY_REHEARSAL items=10 differences=0'),
       ('13 项，0 不同', R + 's18_transport_2.txt', 'TRANSPORT items=13 differences=0'),
       ('163 项，0 不同', R + 's18_watch_drill_3.txt', 'WATCH_DRILL items=163 differences=0'),
       ('发射 58', R + 's18_chain4_launch_1.txt', 'CHAIN_REHEARSAL mode=launch items=58 differences=0'),
       ('第三颗 45', R + 's18_chain4_third_1.txt', 'CHAIN_REHEARSAL mode=third items=45 differences=0'),
       ('冻结失败 33', R + 's18_chain4_freeze_fails_1.txt', 'CHAIN_REHEARSAL mode=freeze_fails items=33 differences=0'),
       ('检查器拒绝 37 项，1 不同', R + 's18_chain4_checker_refuses_1.txt', 'CHAIN_REHEARSAL mode=checker_refuses items=37 differences=1'),
       ('32 项，0 不同', R + 's18_counts_3.txt', 'COUNT_REHEARSAL items=32 differences=0'),
       ('判定 v2：** 9 项，0 不同', R + 's18_uncertain_judge_2.txt', 'UNCERTAIN items=9 differences=0'),
       ('705,832 条，0 不同', R + 's18_prerelease_judge_20b.txt', "('20', '705832', '0')"),
       ('9 项，0 不同；705,832', R + 's18_prerelease_judge_20b.txt', 'UNCERTAIN items=9 differences=0'),
       ('161,133,680,655 字节', R + 's18_prerelease_judge_20b.txt', 'H5_BYTES batches=20 total=161133680655'),
       ('在两项计数上失败', R + 's18_prerelease_judge_on_16_batches.txt', 'UNCERTAIN items=9 differences=2'),
       ('共 49 条', R + 's18_review_summary_2.txt', 'SUMMARY findings=49'),
       ('重 8 条确认', R + 's18_review_summary_2.txt', "('major/confirmed', 8)"),
       ('1 条被反驳', R + 's18_review_summary_2.txt', "('major/refuted', 1)"),
       ('轻 20 条确认', R + 's18_review_summary_2.txt', "('minor/confirmed', 20)"),
       ('2 条不确定', R + 's18_review_summary_2.txt', "('minor/uncertain', 2)"),
       ('记录 15 条确认', R + 's18_review_summary_2.txt', "('note/confirmed', 15)"),
       ('3 条不确定', R + 's18_review_summary_2.txt', "('note/uncertain', 3)"),
       ('300 次全错', R + 's18_sigpipe_diag_1.txt', 'SIGPIPE_DIAG environ=large bytes=9333 runs=300 check_failed=300'),
       ('约 1.4 KiB 时 0 次', R + 's18_sigpipe_diag_1.txt', 'SIGPIPE_DIAG environ=small bytes=1428 runs=300 check_failed=0'),
       ('517 字节', R + 's18_env_size_142_1.txt', 'environ_bytes=517'),
       ('r3 返回 `RELEASED`', R + 's18_release_loop_error_demo_1.txt', 'DEMO_RESULT finding_RELEASE_R3_1_shown=True'),
       ('此刻不存在', R + 's18_env_size_142_1.txt', "FORMAL_TMP stat: cannot statx '/tmp3/thsxw_wf/formal_tmp': No such file or directory"),
       ('| D_SUMS | 3600 |', R + 's18_rederive_agents_1.txt', 'OK   E D_SUMS recomputed 3600 = alarm constant'),
       ('| D_FREEZE | 3600 |', R + 's18_rederive_agents_1.txt', 'OK   E D_FREEZE recomputed 3600 = alarm constant'),
       ('| D_LAUNCH | 4200 |', R + 's18_rederive_agents_1.txt', 'OK   E D_LAUNCH recomputed 4200 = alarm constant'),
       ('| D_FIRST_STEP | 4800 |', R + 's18_rederive_agents_1.txt', 'OK   E D_FIRST_STEP recomputed 4800 = alarm constant'),
       ('| D_STALL | 1200 |', R + 's18_rederive_agents_1.txt', 'OK   E D_STALL recomputed 1200 = alarm constant'),
       ('| D_STATE | 1440 |', R + 's18_rederive_agents_1.txt', 'OK   E D_STATE recomputed 1440 = alarm constant'),
       ('2 × 1,398.6', R + 's18_rederive_agents_1.txt', 'hash_s=1398.6'),
       ('46.2）', R + 's18_rederive_agents_1.txt', 'start_gap_s=46.15'),
       ('最大间隔 8.0 秒', R + 's18_measure_142_1.txt', 'max_inner_gap_s=8.010'),
       ('46 项 2 不同', R + 's18_rederive_agents_1.txt', 'REDERIVE items=46 differences=2'),
       ('10 个代理、158 次调用，越界 0', R + 's18_workflow_scope_1.txt', 'AGENT_SCOPE agents=10 calls=158 outside=0 prompts_without_rule13=0'),
       ('182 次调用', R + 's18_agent_scope_1.txt', "'calls': 182"),
       ('155 次调用、116 处命中', R + 's18_scan_stdout.txt', 'tool calls scanned 155 hits 116'),
       ('Write 工具写入 14 处', R + 's18_scan_stdout.txt', 'file_tool_write unprotected 14'),
       ('重定向 102 处', R + 's18_scan_stdout.txt', 'redirect_truncate noclobber 102'),
       ('共 39 份', R + 's18_scan_stdout.txt', 'SCANNED transcripts=39 scanner_failures=0'),
       ('360,609,886,208 字节', R + 's18_hold_look_142_3.txt', 'AVAIL /home 360609886208'),
       ('3,573,450,977,280 字节', R + 's18_hold_look_142_3.txt', 'AVAIL /tmp3 3573450977280'),
       ('20 批打包、20 批中转', R + 's18_hold_look_142_3.txt', 'ok_markers 20'),
       ('守护 1176095、打包守护 978136', R + 's18_hold_look_142_3.txt', 'repack_pids [978136 ]'),
       ('10:51:19', R + 's18_local_status_1103.txt', 'newest=2026-11-23T10:51:19'),
       ('410 处出处、426 个片段，2 处不同', R + 's18_verify_tables_1.txt', 'TABLES citations=410 fragments=426 differences=2'),
       ('147 处出处、195 个片段，0 不同', R + 's18_verify_prereqs_1.txt', 'PREREQS citations=147 fragments=195 differences=0'),
       ('09:55:58', R + 's18_own_judgment.sha256', '6a3177371b12714e30a119aff25f8c820734f5721916c7e977c591b70ba4ed2c'),
       ('10:06:19', R + 's18_own_judgment_prereqs.sha256.time', '2026-11-23T10:06:19'),
       ('10:35:50', R + 's18_own_judgment_before_review.time', '2026-11-23T10:35:50'),
       ('11:01:22', R + 's18_hold_look_142_3.txt', 'NOW 2026-11-23T11:01:22'),
       ('日志 121–129 号', R + 's18_hold_look_142_3.txt', '[ssh_log] #129 '),
       ('日志 121–129 号', R + 's18_hold_look_142_1.txt', '[ssh_log] #121 ')]
for shown, rel, want in FIG:
    check('C', shown in text and want in rec(rel), shown)

# computed figures
m = re.search(r'HASH_1GIB start=([\d.]+) end=([\d.]+)', rec(R + 's18_measure_hash_142_2.txt'))
check('C', '9.32 秒' in text and round(float(m.group(2)) - float(m.group(1)), 2) == 9.32, '1 GiB 用 9.32 秒')
c = collections.Counter(x.split()[1] for x in rec(R + 's18_agent_scope_classify_1b.txt').splitlines() if x.startswith('CLASS '))
check('C', '12 次读的是提示里别处点了名的文件，2 次读代理自己的草稿，4 次读' in text
      and c == {'named_in_prompt': 12, 'written_by_this_agent': 2, 'neither': 4}, 'classification 12/2/4 %s' % dict(c))
gone = 624501862400 - 360609886208
check('C', '少约 264 GB' in text and 263.5e9 <= gone < 264.5e9, 'home fell %d' % gone)
scan = rec(R + 's18_scan_stdout.txt')
w = sum(int(x) for x in re.findall(r'file_tool_write unprotected (\d+)', scan.split('##### agent-a91b37e87e1e08623')[1].split('##### agent-a06e82cb88909e38e')[0]))
check('C', '写入 12 处，重定向 13 处' in text and w == 12, 'agent writes %d' % w)
check('C', '38 份代理记录' in text and scan.count('\n##### agent-') == 38, 'agent transcripts %d' % scan.count('\n##### agent-'))
print('VERIFY A=%d B=%d C=%d differences=%d %s' % (count['A'], count['B'], count['C'], len(bad), bad))
sys.exit(1 if bad else 0)
