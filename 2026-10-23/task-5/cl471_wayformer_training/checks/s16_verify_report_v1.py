"""Verify REPORT_CL471_R5_STOP_20261123.md against the records.  Written and hashed before it is run; named files only.
A  every 64-hex in the report is the SHA of the first backticked path on that line
B  every backticked backslash path in the report exists; a line number after it is within the file
C  the figures below stand both in the report and in their record
Not compared: wording, inferences, the candidates' behaviour."""
import hashlib
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent.parent
REPORT = H / 'REPORT_CL471_R5_STOP_20261123.md'
text = REPORT.read_text(encoding='utf-8')
count = {'A': 0, 'B': 0, 'C': 0}
bad = []


def resolve(p):
    rel = pathlib.PureWindowsPath(p).as_posix()
    return (H.parent if rel.startswith('cl543_') else H) / rel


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
        m = re.fullmatch(r'((?:records|checks|remote|cl543_\w+)\\[^ :]+)(?::(\d+)(?:-(\d+))?)?', t) or re.fullmatch(r'(REPORT_\w+\.md)(?::(\d+)(?:-(\d+))?)?', t)
        if m:
            f = resolve(m.group(1))
            ok = f.is_file()
            if ok and m.group(2):
                ok = int(m.group(3) or m.group(2)) <= len(f.read_bytes().split(b'\n'))
            check('B', ok, t)

R = 'records/s16_'
FIG = [('32 项，0 不同', R + 'counts_2.txt', 'COUNT_REHEARSAL items=32 differences=0'),
       ('71 项，0 不同', R + 'watch_drill_2.txt', 'WATCH_DRILL items=71 differences=0'),
       ('25 项，0 不同', R + 'chain_freeze_fails_2.txt', 'items=25 differences=0'),
       ('8 项，3 不同', R + 'end_watcher_rehearsal_1.txt', 'items=8 differences=3'),
       ('01:47:05', R + 'end_watcher_rehearsal_1.txt', 'ENDED pid=44120 winpid=34788 descendants=1 2026-11-23T01:47:05'),
       ('No such process', R + 'end_watcher_rehearsal_1.txt', '(44121) - No such process'),
       ('27838', R + 'local_facts.txt', 'PID msys=27838 absent'),
       ('serveraliveinterval 0', R + 'local_facts.txt', 'SSH142 serveraliveinterval 0'),
       ('tcpkeepalive yes', R + 'local_facts.txt', 'SSH142 tcpkeepalive yes'),
       ('01:07:01', R + 'taskstop_calls.txt', '2026-11-22T17:07:01'),
       ('01:39:42', R + 'taskstop_calls.txt', '2026-11-22T17:39:42'),
       ('512877789184', R + 'hold_look_142_1.txt', 'AVAIL /home 512877789184'),
       ('3833388048384', R + 'hold_look_142_1.txt', 'AVAIL /tmp3 3833388048384'),
       ('`.ok` 16', R + 'hold_look_142_1.txt', 'ok_markers 16'),
       ('`.verified` 16', R + 'hold_look_142_1.txt', 'verified_markers 16'),
       ('1176095', R + 'hold_look_142_1.txt', 'daemon_pids [1176095 ]'),
       ('978136', R + 'hold_look_142_1.txt', 'repack_pids [978136 ]'),
       ('01:37:53、01:47:56', R + 'report_facts.txt', '01:37:53+08:00,2026-11-23T01:47:56'),
       ('01:37:08、01:47:12', R + 'report_facts.txt', '01:37:08+08:00,2026-11-23T01:47:12'),
       ('6.0 分钟', R + 'local_processes_015036.txt', 'age_min=6.0'),
       ('17 份', R + 'agent_review_requirement_v2.txt', 'files=17'),
       ('20 行', R + 'agent_review_requirement_v2.txt', 'lines=20'),
       ('51 次调用、58 处命中', R + 'scan_stdout.txt', 'tool calls scanned 51 hits 58'),
       ('文件写入 21 处', R + 'scan_stdout.txt', 'file_tool_write unprotected 21'),
       ('重定向 35 处', R + 'scan_stdout.txt', 'redirect_truncate noclobber 35'),
       ('停进程 1 处', R + 'scan_stdout.txt', 'process_stop unprotected 1'),
       (':273` → `:236-246`', R + 'report_facts.txt', 'remote/migrate_v3_2_r2.sh:236-246'),
       (':273` → `:235-245`', R + 'report_facts.txt', 'remote/stop_v3_1_r2.sh:235-245'),
       (':271` → `:256-261`', R + 'report_facts.txt', 'remote/start_v3_2_r2.sh:256-261'),
       ('release_hold_r2.sh:333', R + 'report_facts.txt', 'remote/release_hold_r2.sh:333'),
       ('`:32-35`', R + 'report_facts.txt', 'checks/s09_log_alarm_v1.py:32-35'),
       (':182-184', R + 'report_facts.txt', 'checks/s13_watch_alarm_v2_1.py:182-184')]
for shown, rec, want in FIG:
    check('C', shown in text and want in (H / rec).read_text(encoding='utf-8', errors='replace'), shown)

print('VERIFY A=%d B=%d C=%d differences=%d %s' % (count['A'], count['B'], count['C'], len(bad), bad))
sys.exit(1 if bad else 0)
