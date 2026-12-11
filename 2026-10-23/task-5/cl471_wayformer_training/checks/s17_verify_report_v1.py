"""Verify REPORT_CL471_PACKAGE_DEFECTS_STOP_20261123.md against the records.  Written and hashed before it is run; named files only.
A  every 64-hex in the report is the SHA of the first backticked path on that line
B  every backticked backslash path of this task exists; a line number after it is within the file
C  the figures below stand both in the report and in their record
D  section 4 holds each of the workflow's 75 finding ids exactly once, and no other
Not compared: wording, inferences, the decisions."""
import collections
import hashlib
import json
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent.parent
text = (H / 'REPORT_CL471_PACKAGE_DEFECTS_STOP_20261123.md').read_text(encoding='utf-8')
count = collections.Counter()
bad = []


def resolve(p):
    rel = pathlib.PureWindowsPath(p).as_posix()
    return (H.parent if rel.startswith(('cl548_', 'cl465_')) else H) / rel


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
        m = re.fullmatch(r'((?:records|checks|remote|entry|cl548_\w+|cl465_\w+)\\[^ :]+)(?::(\d+)(?:-(\d+))?)?', t) \
            or re.fullmatch(r'((?:REPORT|RULINGS)_[\w-]+\.md)(?::(\d+)(?:-(\d+))?)?', t)
        if m:
            f = resolve(m.group(1))
            ok = f.is_file()
            if ok and m.group(2):
                ok = int(m.group(3) or m.group(2)) <= len(f.read_bytes().split(b'\n'))
            check('B', ok, t)

R = 'records/s17_'
FIG = [('演练 5 项，0 不同', R + 'round_age_drill_1.txt', 'items=5 differences=0'),
       ('pid 30544', 'records/s16_round_age_alarm_winpid_1.txt', 'WINPID 30544'),
       ('02:02:15', 'records/s16_round_age_alarm_winpid_1.txt', 'STARTED 2026-11-23T02:02:15'),
       ('本机注入故障复现 4 项，0 不同', R + 'tmp_full_local_1.txt', 'items=4 differences=0'),
       ('27 项，0 不同', R + 'rederive_2.txt', 'items=27 differences=0'),
       ('66 条确认、1 条被反驳、8 条不确定', R + 'workflow_summary.txt', 'findings=75 confirmed=66 refuted=1 uncertain=8'),
       ('39 项，0 不同', R + 'package_facts_judge_1.txt', 'items=39 differences=0'),
       ('28 项，0 不同', R + 'package_evidence_1.txt', 'items=28 differences=0'),
       ('5 项，0 不同；日志额度最多用 86.2%', R + 'budget_projection_1.txt', 'share=0.8620'),
       ('3 项，0 不同', R + 'prereq1_plan.txt', 'items=3 differences=0'),
       ('**9 项，1 不同**', R + 'uncertain_judge_1.txt', 'items=9 differences=1'),
       ('实际读了 40 个、0 个不同', R + 'uncertain_142_1.txt', 'BOUND files=40 differ=0'),
       ('不同路径是 40', R + 'uncertain_diag.txt', 'ENTRIES 42 DISTINCT_PATHS 40'),
       ('556,870 条，0 不同', R + 'prefreeze_142_2.txt', 'records=556870 of 705832 differences=0'),
       ('55342460928', 'records/s15_root_space_142_1.txt', '55342460928'),
       ('49955512320', R + 'package_facts_142_1.txt', 'AVAIL / 49955512320'),
       ('49108840448', R + 'worker_tmp_142_1.txt', 'AVAIL / 49108840448'),
       ('55282851840', R + 'uncertain_142_1.txt', 'ROOT avail=55282851840'),
       ('8 个代理、343 次调用、越界 0', R + 'agent_scope_2.txt', 'agents=8 calls=343 outside=0 prompts_without_rule13=0'),
       ('105 次调用、73 处命中', R + 'scan_stdout.txt', 'tool calls scanned 105 hits 73'),
       ('写入 24 处', R + 'scan_stdout.txt', 'file_tool_write unprotected 24'),
       ('重定向 49 处', R + 'scan_stdout.txt', 'redirect_truncate noclobber 49'),
       ('624501862400', R + 'hold_look_142_1.txt', 'AVAIL /home 624501862400'),
       ('16 批打包、16 批中转', R + 'hold_look_142_1.txt', 'ok_markers 16'),
       ('02:28:08', R + 'local_status_023551.txt', 'newest=2026-11-23T02:28:08'),
       ('9.0 分钟', R + 'local_status_023551.txt', 'log_age_min=9.0'),
       ('115–120 号', R + 'hold_look_142_1.txt', '[ssh_log] #120 ')]
for shown, rec, want in FIG:
    check('C', shown in text and want in (H / rec).read_text(encoding='utf-8', errors='replace'), shown)

doc = json.loads((H / 'records/s17_crosscheck_1/result.json').read_text(encoding='utf-8'))
ids = [f['id'] for r in doc['results'] for f in r['found']['findings']]
column = []
part = text[text.index('## 4 '):text.index('## 5 ')]
for line in part.split('\n'):
    cells = line.split('|')
    if len(cells) >= 5:
        column += re.findall(r'(?<![A-Za-z0-9])(P\d{1,2}|F\d\d|A\d{1,2}|W\d\d)(?![A-Za-z0-9])', cells[2])
check('D', sorted(column) == sorted(ids) and len(ids) == 75,
      'ids=%d listed=%d missing=%s extra=%s' % (len(ids), len(column), sorted(set(ids) - set(column)),
                                                 sorted((collections.Counter(column) - collections.Counter(ids)).items())))
print('VERIFY A=%d B=%d C=%d D=%d differences=%d %s' % (count['A'], count['B'], count['C'], count['D'], len(bad), bad))
sys.exit(1 if bad else 0)
