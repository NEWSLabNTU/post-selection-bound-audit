# -*- coding: utf-8 -*-
"""Rule-13 stop record: one out-of-scope tool call by an agent of the read-only report cross-check wf_26bd07ab-d6e.

Lists the call (tool, input, time), its scope, and what appeared in its output, all read from saved files: the agent
scan output, and the agent's own transcript (named by the scan).  Also states where the final report stands, so the
reviewer can rule.  Copies the workflow's three files into records/.  Every value is computed first; then all files are
written as new files (exclusive create).
usage: make_rule13_record_2346.py WORKFLOW_OUTPUT JOURNAL WORKFLOW_SCRIPT TRANSCRIPT_DIR
"""
import datetime
import hashlib
import json
import pathlib
import re
import sys

if len(sys.argv) != 5:
    sys.exit('usage')
W = pathlib.Path(__file__).resolve().parent.parent
C = W.parent
T5 = C.parent
R = W / 'records'
RUN = 'wf_26bd07ab-d6e'
SCAN = R / 'AGENT_SCAN_REPORT_XCHECK_OUTPUT.txt'
DRAFT = R / 'REPORT_CL308_WAVE2_DRAFT.md'
RULE13_SRC = T5 / 'cl527_check_discipline_v3' / 'DISPATCH_CHECK_DISCIPLINE_v3.md'


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def text(p):
    return pathlib.Path(p).read_text(encoding='utf-8', errors='replace').replace('\r', '')


def rel(p):
    p = pathlib.Path(p).resolve()
    if C in p.parents:
        return p.relative_to(C).as_posix()
    return str(p)


def ref(p):
    return '`%s`（`%s`）' % (rel(p), sha(p))


def one(p, pattern):
    m = [x for x in text(p).split('\n') if re.search(pattern, x)]
    if len(m) != 1:
        sys.exit('STOP: %s: %d lines match %r' % (pathlib.Path(p).name, len(m), pattern))
    return m[0]


def cell(s):
    return str(s).replace('\n', ' ').replace('|', '\\|')


wf_src, jn_src, js_src, tdir = (pathlib.Path(a) for a in sys.argv[1:5])
if RUN not in js_src.name or jn_src.parent.name != RUN or tdir.name != RUN:
    sys.exit('STOP: the files are not those of %s' % RUN)

# ---- the scan: every OUTSIDE line and the agent it belongs to
st = text(SCAN).split('\n')
summary = one(SCAN, r'^transcripts \d+ calls ')
end_rc = one(SCAN, r'^===== end rc ')
outside = []
cur = None
for i, x in enumerate(st, 1):
    if x.startswith('# agent-'):
        cur = (i, x)
    elif x.lstrip().startswith('OUTSIDE'):
        outside.append((i, x.strip(), cur))
n_out = int(re.search(r' outside (\d+)$', summary).group(1))
if len(outside) != n_out or n_out == 0:
    sys.exit('STOP: OUTSIDE lines %d, summary says %d' % (len(outside), n_out))

# ---- each offending transcript: the tool call, its result, the agent's task line, its allowed file list
items = []
for i, line, (hi, head) in outside:
    name, dg = re.match(r'^# (agent-[0-9a-f]+\.jsonl) ([0-9a-f]{64}) ', head).groups()
    tp = tdir / name
    if sha(tp) != dg:
        sys.exit('STOP: %s differs from the digest in the scan' % name)
    m = re.match(r'^OUTSIDE (\S+) (\w+) (\{.*\}) result length (\d+)$', line)
    if not m:
        sys.exit('STOP: OUTSIDE line format %r' % line)
    when, tool, inp, rlen = m.groups()
    use_ids, results, task, files = [], [], None, []
    for raw in text(tp).split('\n'):
        if not raw.strip():
            continue
        o = json.loads(raw)
        c = (o.get('message') or {}).get('content')
        if isinstance(c, str) and task is None and 'FILES YOU MAY READ:' in c:
            t = re.search(r'TASK[^\n]*', c)
            task = t.group(0)[:200] if t else '?'
            files = c.split('FILES YOU MAY READ:\n', 1)[1].split('\n\n', 1)[0].split('\n')
        if isinstance(c, list):
            for b in c:
                if b.get('type') == 'tool_use' and b.get('name') == tool and json.dumps(b.get('input'), sort_keys=True) == json.dumps(json.loads(inp), sort_keys=True):
                    use_ids.append(b.get('id'))
                if b.get('type') == 'tool_result' and b.get('tool_use_id') in use_ids:
                    rc = b.get('content')
                    results.append(rc if isinstance(rc, str) else json.dumps(rc, ensure_ascii=False))
    if len(use_ids) != 1 or len(results) != 1:
        sys.exit('STOP: %s: tool uses %d, results %d' % (name, len(use_ids), len(results)))
    if len(results[0]) != int(rlen):
        sys.exit('STOP: result length %d, scan says %s' % (len(results[0]), rlen))
    items.append({'scan_line': i, 'line': line, 'agent': name, 'digest': dg, 'when': when, 'tool': tool, 'input': inp,
                  'result': results[0], 'task': task, 'files': files})

# ---- the workflow and where the report stands
d = json.loads(text(wf_src))
res = d['result']
n_jres = sum(1 for x in text(jn_src).split('\n') if x.strip() and json.loads(x).get('type') == 'result')
if n_jres != d['agentCount']:
    sys.exit('STOP: journal results %d, agents %d' % (n_jres, d['agentCount']))
if 'RULE13' not in text(js_src) or 'Use only the Read tool' not in text(js_src) and 'use only the Read tool' not in text(js_src):
    sys.exit('STOP: the workflow script does not carry rule 13 and the Read-only rule')
lens_rows = []
for Lx in res:
    up = [v for v in Lx['verdicts'] if v['verdict'] and v['verdict']['real']]
    lens_rows.append((Lx['lens'], len(Lx['result']['findings']), len(Lx['verdicts']), up))
n_up = sum(len(x[3]) for x in lens_rows)
COPY = [(wf_src, 'REPORT_W2_XCHECK_WORKFLOW_RESULT.json'), (jn_src, 'REPORT_W2_XCHECK_WORKFLOW_JOURNAL.jsonl'),
        (js_src, 'REPORT_W2_XCHECK_WORKFLOW_SCRIPT.js')]
out = R / 'STATUS_W2_RULE13_OVERSTEP_20261123_2346.md'
for p in [R / n for _, n in COPY] + [out]:
    if p.exists():
        sys.exit('STOP: %s exists already' % p.name)
cref = dict((n, '`wave2/records/%s`（`%s`）' % (n, sha(s))) for s, n in COPY)
rule13 = one(RULE13_SRC, r'检索只在点名的范围内做') if RULE13_SRC.exists() else None

L = [
    '# CL308 第二波：报告交叉核对里一次越界的工具调用（纪律第 13 条，停下报告）',
    '',
    '写前读钟：%s（+08:00）。本文件不批准、不启动任何东西。' % datetime.datetime.now().strftime('%Y-%m-%d %H:%M'),
    '',
    '## 1 发现',
    '',
    '- 代理调用扫描 %s：`%s`；`%s`。' % (ref(SCAN), summary, end_rc),
    '- 工作流 `%s`（报告草稿 %s 的只读交叉核对，%d 个代理）。每个提示原样带纪律第 13 条，并写明只准用 Read 读提示末尾点名的文件。'
    % (RUN, ref(DRAFT), d['agentCount']),
    '',
    '## 2 每一次越界（命令、范围、输出里出现了什么）',
    '',
]
for k, it in enumerate(items, 1):
    L += [
        '%d. 代理记录 `%s`（`%s`），扫描输出第 %d 行：' % (k, it['agent'], it['digest'], it['scan_line']),
        '',
        '```',
        it['line'],
        '```',
        '',
        '   - 命令：`%s`，输入 `%s`，时刻 %s。' % (it['tool'], it['input'], it['when']),
        '   - 范围：该代理只准用 Read 读 %d 个点名文件（提示里的 `%s`）。这一次用了 Grep，路径不在点名文件里，而且不存在。' % (len(it['files']), cell(it['task'])),
        '   - 输出（原样）：`%s`' % cell(it['result']),
        '   - 输出里出现的只有：该路径不存在；本会话的工作目录路径。没有任何文件内容，也没有读到任何文件。',
        '',
    ]
L += [
    '## 3 已做与未做',
    '',
    '- 发现后停下：没有再运行任何代理或工作流；没有写改正后的报告生成脚本；没有生成或交付 `REPORT_CL308_WAVE2.md`。',
    '- 该工作流的三个文件存入本机：%s；%s；%s。' % (cref['REPORT_W2_XCHECK_WORKFLOW_RESULT.json'], cref['REPORT_W2_XCHECK_WORKFLOW_JOURNAL.jsonl'],
                                     cref['REPORT_W2_XCHECK_WORKFLOW_SCRIPT.js']),
    '- 报告草稿 %s 在越界之前写成，不受影响；它还没有交付。交叉核对里反驳者确认成立的 %d 条（不符或疑点），按视角：' % (ref(DRAFT), n_up),
    '',
    '| 视角 | 发现 | 经反驳者复查 | 成立 |',
    '|---|---|---|---|',
] + ['| %s | %d | %d | %s |' % (ln, nf, nv, '、'.join(v['id'] for v in up) or '—') for ln, nf, nv, up in lens_rows] + [
    '',
    '- 这些成立的条目要在报告的下一版里改；草稿本身不改（另存新名）。越界那位代理的结论与其他代理一样，只作为线索，报告里的数都由脚本从文件读出。',
    '',
    '## 4 请审查方裁定',
    '',
    '1. 这一次越界是否需要登记。',
    '2. 能否照第 3 节改出报告的下一版（新文件名），以及是否允许再用只读代理核对它。',
    '',
]
if rule13:
    L += ['纪律第 13 条（%s）：' % ref(RULE13_SRC), '', '> ' + rule13.strip(), '']
doc = '\n'.join(L).encode('utf-8')
for src, name in COPY:
    with open(R / name, 'xb') as g:
        g.write(pathlib.Path(src).read_bytes())
with open(out, 'xb') as g:
    g.write(doc)
for _, name in COPY:
    print(name, sha(R / name))
print(out.name, sha(out))
print(doc.decode('utf-8'))
