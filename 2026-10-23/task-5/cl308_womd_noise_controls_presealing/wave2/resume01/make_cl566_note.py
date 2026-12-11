# -*- coding: utf-8 -*-
"""Status record for ruling CL566 section 3 (saved partition-review script) and the 12:02 watcher event.

Built from saved files only; no digest or quoted line is copied by hand.
usage: make_cl566_note.py WORKFLOW_OUTPUT JOURNAL WATCH_TASK_OUTPUT
  WORKFLOW_OUTPUT  the Workflow tool's task output file (JSON) of run wf_30f3d899-ea9
  JOURNAL          that run's journal.jsonl
  WATCH_TASK_OUTPUT the background task output of the watcher re-armed after the event (its first line = instance)
Copies the first two into records/ as new files, then writes records/STATUS_W2_CL566_REVIEW_SCRIPT.md (exclusive).
"""
import datetime
import hashlib
import json
import pathlib
import re
import sys

if len(sys.argv) != 4:
    sys.exit('usage')
W = pathlib.Path(__file__).resolve().parent.parent
R = W / 'records'
X = W / 'resume01'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def text(p):
    return p.read_text(encoding='utf-8', errors='replace').replace('\r', '')


def newfile(name, data):
    p = R / name
    with open(p, 'xb') as f:
        f.write(data)
    return p


def ref(p):
    return '`%s`（`%s`）' % (p.relative_to(W).as_posix(), sha(p))


def grab(p, pattern):
    m = re.findall(pattern, text(p), re.M)
    return m[-1] if m else '（未找到）'


wf = newfile('CL566_REVIEW_WORKFLOW_RESULT.json', pathlib.Path(sys.argv[1]).read_bytes())
jn = newfile('CL566_REVIEW_WORKFLOW_JOURNAL.jsonl', pathlib.Path(sys.argv[2]).read_bytes())
inst = text(pathlib.Path(sys.argv[3])).split('\n')[0]

finds, verds = {}, {}
for line in text(jn).split('\n'):
    if not line.strip():
        continue
    r = json.loads(line)
    v = r.get('result') if r.get('type') == 'result' else None
    if isinstance(v, dict):
        for f in v.get('findings') or []:
            finds[f['id']] = f
        for x in v.get('verdicts') or []:
            verds[x['id']] = x
lens_n = dict((L['lens'], len(L['findings'] or [])) for L in json.loads(text(wf))['result'])

HANDLED = {'failure-safety-1': 'a', 'rule-compliance-1': 'a', 'failure-safety-2': 'b', 'rule-compliance-2': 'b',
           'failure-safety-3': 'c', 'failure-safety-5': 'd', 'rule-compliance-4': 'd', 'rule-compliance-3': 'e',
           'failure-safety-4': 'f', 'failure-safety-6': 'f', 'failure-safety-7': 'f'}

s1 = X / 'review_partition.sh'
s2 = X / 'review_partition_02.sh'
pre = R / 'REVIEW_PARTITION_02_PRE_RUN.sha256'
h1 = R / 'REVIEW_PARTITION_REHEARSAL_OUTPUT.txt'
h2 = R / 'REVIEW_PARTITION_REHEARSAL_02_OUTPUT.txt'
logs = sorted(R.glob('REVIEW_PARTITION_*_RUN_LOG_*.txt'))
scan = R / 'AGENT_SCAN_CL566_wf_30f3d899-ea9_OUTPUT.txt'
ev = R / 'watch_w2b' / 'W2B_WATCH_20261123_115741.txt'
evt = text(ev)
after = [R / 'watch_w2b' / n for n in ('W2B_WATCH_20261123_120417.txt', 'W2B_WATCH_20261123_121357.txt')]

L = [
    '# CL477 第二波：CL566 第 3 节，分区复核命令存成脚本；12:02 的看门事件',
    '',
    '写前读钟：%s（+08:00）。本记录不批准、不启动任何东西；241 上的链照旧。' % datetime.datetime.now().strftime('%Y-%m-%d %H:%M'),
    '',
    '## 1 脚本（CL566 第 3 节：路径与摘要）',
    '',
    '- 用的是 %s。调用：`bash resume01/review_partition_02.sh METHOD A`（只接受 N1b 1–3、N2 0–1），直接调用、不接管道，'
    '超时 600000 ms，读它自己的退出码。' % ref(s2),
    '- 它先查：本分区的一次性输出都不在；四份冻结清单 `--strict` 通过且行数对；上一分区的状态记录在；存下的看门读数里有 '
    '`rc pos_20261008_<分区> 0` 与该阶段的 `end rc=0`。都满足才发出唯一一次取回，然后核对、状态记录、余量表，各经 '
    '`run_check2.sh`，第一处非零即停。核对若没通过，或守卫那一行不是恰好一次 PASS，按 CL557 把 RAW 与核对输出排除在交付之外。'
    '不运行暂停那一行；没有跳过或重做取回的模式。',
    '- 冻结清单 %s：' % ref(pre),
    '',
    '```',
] + text(pre).strip().split('\n') + [
    '```',
    '',
    '- 第一版 %s 保留不改，没有在真实分区上运行过（只在演练里跑过 `--window`）。被它取代的原因写在第二版文首（a–f）。' % ref(s1),
    '',
    '## 2 演练（不发送）',
    '',
    '| 输出 | 结果 |',
    '|---|---|',
    '| %s | %s |' % (ref(h1), grab(h1, r'^(rehearsal cases different \d+)$')),
    '| %s | %s |' % (ref(h2), grab(h2, r'^(rehearsal cases different \d+)$')),
    '',
    '五个已复核分区的窗口与各自核对输出里 `values: stage A to B` 一行相同；坏参数一律拒绝；N1b_2 与 N2_1 在第 0 步之后因上一分区'
    '没有状态记录停在 93。演练留下的每次尝试日志：',
    '',
] + ['- %s' % ref(p) for p in logs] + [
    '',
    '## 3 只读审查工作流（3 个视角，各 1 个反驳者）',
    '',
    '原始结果 %s；逐代理结果 %s。各视角发现数：%s。' % (ref(wf), ref(jn), json.dumps(lens_n, ensure_ascii=False)),
    '',
    '| 编号 | 类别 | 反驳者 | 第二版的处理 |',
    '|---|---|---|---|',
]
for k in sorted(finds):
    v = verds.get(k)
    L.append('| %s | %s | %s | %s |' % (k, finds[k]['severity'], '成立' if v and v['real'] else ('驳回' if v else '未审'),
                                      HANDLED.get(k, '不改')))
L += [
    '',
    '代理调用扫描：%s，%s。' % (ref(scan), grab(scan, r'^(transcripts \d+ calls .*)$')),
    '每个代理的提示都原样带上纪律第 13 条，只准用 Read 读点名的 21 个文件。',
    '',
    '## 4 12:02 的看门事件',
    '',
    '- 读数 %s；%s；`%s`。' % (ref(ev), grab(ev, r'^(\[ssh_log\] #\d+ host=\S+ rc=\d+)$'), grab(ev, r'^(EVENT .*)$')),
    '- 该进程在这份读数里的两处：首次采样 `%s`，末次 `%s`（pid:属主:MiB:类别）。'
    % tuple((re.findall(r'3288901:[a-z0-9]+:\d+:[a-z]+', evt) + ['（未找到）', '（未找到）'])[:2]),
    '- 类别 `unreadable` 的意思（看门模板第 72–75 行）：`/proc/<pid>/cmdline` 读出为空，而 `/proc/<pid>` 目录还在。'
    'ps 给出的属主不是本账户 thsxw。看门脚本按命令行认 CL417（`cl417.*train_entry`），命令行为空时无从这样认。',
    '- 按复工第 6、7 条（别的用户占 GPU 0：记下，不做任何事），对 241 没有任何动作。重新布置看门，把这一键记为已见：`%s`。'
    % inst,
    '- 之后两份读数里 GPU 0 上已没有 3288901：%s。' % '；'.join(
        '%s 中出现 %d 次' % (ref(p), text(p).count('3288901:')) for p in after),
    '- 看门没有覆盖到的时段：事件那一轮结束（`now %s`）到重新布置后的第一次采样（`occ %s`）。241 自己的守卫不受影响。'
    % (grab(ev, r'^now (\S+)$'), grab(after[0], r'^occ (\S+) ')),
    '',
    '## 5 未核',
    '',
    '- 3288901 命令行为空的原因（推断是那个进程正在退出，未核）。',
    '- 第二版在真实分区上的运行：第一次是 N1b_1 结束之后。',
    '- 扫描数的 Read 次数与工具报告的 120 次工具调用不同；扫描逐行计 transcript 里的调用记录，差异原因未查。',
    '',
]
out = R / 'STATUS_W2_CL566_REVIEW_SCRIPT.md'
with open(out, 'xb') as f:
    f.write('\n'.join(L).encode('utf-8'))
for p in (wf, jn, out):
    print(p.name, sha(p))
print('\n'.join(L))
