"""Verify REPORT_CL471_CL580_RELEASE_R5_STOP_20261123.md against the records.  Written and hashed before it is run; named files only.
A  every 64-hex in the report is the SHA of the first backticked path on that line
B  every backticked backslash path of this task exists; a line number or range (hyphen or en dash) after it is within the file
C  the figures below stand both in the report and in their record
Not compared: wording, inferences, the decisions and proposals."""
import collections
import hashlib
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent.parent
text = (H / 'REPORT_CL471_CL580_RELEASE_R5_STOP_20261123.md').read_text(encoding='utf-8')
count = collections.Counter()
bad = []


def resolve(p):
    rel = pathlib.PureWindowsPath(p).as_posix()
    return (H.parent if rel.startswith(('cl580_', 'cl582_')) else H) / rel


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
        m = re.fullmatch(r'((?:records|checks|remote|entry|cl580_\w+|cl582_\w+)\\[^ :]+)(?::(\d+)(?:[-–](\d+))?)?', t) \
            or re.fullmatch(r'(REPORT_[\w-]+\.md)(?::(\d+)(?:[-–](\d+))?)?', t)
        if m:
            f = resolve(m.group(1))
            ok = f.is_file()
            if ok and m.group(2):
                ok = int(m.group(3) or m.group(2)) <= len(f.read_bytes().split(b'\n'))
            check('B', ok, t)

FIG = [('5 项，0 不同（驱动 v1', 's20_release_r5_new_2.txt', 'RELEASE_R5_NEW items=5 differences=0'),
       ('切换 83', 's20_rehearsal_switch_1.txt', 'PACKAGE_REHEARSAL group=switch part=0/1 cases=83 of 83 differences=0'),
       ('其他 24', 's20_rehearsal_other_1.txt', 'PACKAGE_REHEARSAL group=other part=0/1 cases=24 of 24 differences=0'),
       ('6 项，0 不同', 's20_release_cycle_2.txt', 'RELEASE_CYCLE items=6 differences=0'),
       ('发射 61', 's20_chain6_launch_1.txt', 'CHAIN_REHEARSAL mode=launch items=61 differences=0'),
       ('第三颗 48', 's20_chain6_third_1.txt', 'CHAIN_REHEARSAL mode=third items=48 differences=0'),
       ('检查器拒绝 40', 's20_chain6_checker_refuses_1.txt', 'CHAIN_REHEARSAL mode=checker_refuses items=40 differences=0'),
       ('冻结失败 36', 's20_chain6_freeze_fails_1.txt', 'CHAIN_REHEARSAL mode=freeze_fails items=36 differences=0'),
       ('"the newest log line changed since read 1"', 's20_release_r5_new_2.txt', 'RELEASE_REFUSED the newest log line changed since read 1 (read 2)'),
       ('160 秒的延迟是替身造的', 's20_release_r5_new_2.txt', 'CASE2 first loop error 160 s after the waiting line'),
       ('30.0 秒时以 `-L` 的理由拒绝', 's20_release_r5_new_2.txt', "['RELEASE_REFUSED nvidia-smi -L failed or did not answer within 30 s'], 30.0)"),
       ('GNU coreutils 8.32', 's20_timeout_smi_142_1.txt', 'timeout (GNU coreutils) 8.32'),
       ('带 `nvidia-smi -L` 返回 0', 's20_timeout_smi_142_1.txt', 'TIMEOUT_SMI rc=0'),
       ('"failed, exit code 1"', 's20_exit_wake_notification.txt', 'failed with exit code 1'),
       ('测试 3 例，0 不同', 's20_test_preswitch_judge_v2_1.txt', 'JUDGE_V2_TEST cases=3 differences=0'),
       ('13:45 在 142 上新取', 's20_preswitch_look_142_1.txt', 'NOW 2026-11-23T13:45:27'),
       ('1058 处出处、1212 个片段、223 个事件名，0 不同', 's20_verify_final_tables_2.txt', 'FINAL_TABLES citations=1058 fragments=1212 events=223 differences=0'),
       ('代理的 v1 报 7 处不同', 's20_verify_final_tables_1.txt', 'events=223 differences=7'),
       ('14 项，0 不同', 's20_rederive_tables_1.txt', 'REDERIVE_TABLES items=14 differences=0'),
       ('停止级 1 条确认、记录 5 条确认', 's20_review_summary_1.txt', "SUMMARY findings=6 [('note/confirmed', 5), ('stop/confirmed', 1)]"),
       ('2 个代理、20 次调用，越界 0', 's20_workflow_scope_1.txt', 'AGENT_SCOPE agents=2 calls=20 outside=0 prompts_without_rule13=0'),
       ('59 次调用', 's20_agent_scope_1.txt', "'calls': 59"),
       ('51 次调用、51 处命中', 's20_scan_stdout.txt', 'tool calls scanned 51 hits 51'),
       ('Write 工具写入 15 处', 's20_scan_stdout.txt', 'file_tool_write unprotected 15'),
       ('重定向 36 处', 's20_scan_stdout.txt', 'redirect_truncate noclobber 36'),
       ('共 54 份', 's20_scan_stdout.txt', 'SCANNED transcripts=54 scanner_failures=0'),
       ('14:19:11', 's20_hold_look_142_1.txt', 'NOW 2026-11-23T14:19:11'),
       ('1,500,275,556,352 字节', 's20_hold_look_142_1.txt', 'AVAIL /home 1500275556352'),
       ('守护 1176095、打包守护 978136', 's20_hold_look_142_1.txt', 'daemon_pids [1176095 ]'),
       ('守护 1176095、打包守护 978136', 's20_hold_look_142_1.txt', 'repack_pids [978136 ]'),
       ('20 批打包、20 批中转', 's20_hold_look_142_1.txt', 'ok_markers 20'),
       ('GPU 0 此刻空闲（1 MiB', 's20_gpu_owner_142_1.txt', '0, 1 MiB'),
       ('14:12:41', 's20_local_status_1414.txt', 'newest=2026-11-23T14:12:41'),
       ('13:46:08', 's20_own_judgment_before_agents.time', '2026-11-23T13:46:08'),
       ('日志 136–140 号', 's20_timeout_smi_142_1.txt', '[ssh_log] #136 '),
       ('日志 136–140 号', 's20_gpu_owner_142_1.txt', '[ssh_log] #140 ')]
for shown, rel, want in FIG:
    check('C', shown in text and want in rec(rel), shown)

parts = [re.search(r'cases=(\d+) of 46 differences=(\d+)', rec('s20_rehearsal_release_p%d_1.txt' % p)) for p in range(6)]
check('C', '解除 46' in text and all(parts) and sum(int(m.group(1)) for m in parts) == 46 and all(m.group(2) == '0' for m in parts), 'release parts 46/0')
sends = re.findall(r'^CASE2 send at .* rc=(\d+) .* hold_kept=(\w+)$', rec('s20_release_r5_new_2.txt'), re.M)
check('C', '17 次发送全被拒、拦截还在' in text and len(sends) == 17 and all(s == ('3', 'True') for s in sends), 'case 2 sends %d' % len(sends))
cx = re.findall(r'^PID \d+ state=S (.*)$', rec('s20_ctxt_switch_142_1.txt'), re.M)
check('C', '睡眠时 6 秒内不变' in text and len(cx) == 3 and len(set(cx)) == 1 and 'voluntary_ctxt_switches' in cx[0], 'ctxt %s' % cx[:1])
cls = collections.Counter(x.split()[1] for x in rec('s20_agent_scope_classify_1.txt').splitlines() if x.startswith('CLASS '))
check('C', '11 次都是提示里点名的文件' in text and cls == {'named_in_prompt_or_message': 11}, 'classification %s' % dict(cls))
scan = rec('s20_scan_stdout.txt')
sec = scan.split('##### agent-a4594c02efbbd063c')[1].split('#####')[0]
w = sum(int(x) for x in re.findall(r'file_tool_write unprotected (\d+)', sec))
r = sum(int(x) for x in re.findall(r'redirect_truncate unprotected (\d+)', sec))
check('C', '写入 4 处，重定向 2 处' in text and (w, r) == (4, 2), 'agent writes/redirects %d/%d' % (w, r))
check('C', '53 份代理记录' in text and scan.count('\n##### agent-') == 53, 'agent transcripts %d' % scan.count('\n##### agent-'))
print('VERIFY A=%d B=%d C=%d differences=%d %s' % (count['A'], count['B'], count['C'], len(bad), bad))
sys.exit(1 if bad else 0)
