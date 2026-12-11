# -*- coding: utf-8 -*-
"""Addendum to the N1b_2 partition status (CL477 wave 2).

Sections: 1 the saved review script's run; 2 a correction to one fixed sentence that every headroom record carries;
3 the read-only cross-check workflow wf_7a6fa2f6-405 and how each upheld or open point is handled; 4 delivery coverage
of the files the review script pins; 5 scans and watcher; 6 not checked.
Built from saved files only; no digest, number or quoted line is typed by hand.  Every value is computed and every check
is made first, so a STOP leaves no file.  Then the three workflow files are copied into records/ and the addendum is
written, all as new files (exclusive create).  Lines 'ADD_TO_LIST <path>' name the files this delivery's digest list
must carry because no earlier list did.
usage: make_addendum_n1b_2.py WORKFLOW_OUTPUT JOURNAL WORKFLOW_SCRIPT
  WORKFLOW_OUTPUT  the Workflow tool's task output file (JSON) of run wf_7a6fa2f6-405
  JOURNAL          that run's journal.jsonl
  WORKFLOW_SCRIPT  the script file the Workflow tool saved for that run (its prompts carry rule 13 verbatim)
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
ADM = W.parent / 'wave1' / 'code' / 'admission.py'
P = 'N1b_2'
RUN = 'wf_7a6fa2f6-405'
LOCAL = datetime.timezone(datetime.timedelta(hours=8))


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def text(p):
    return pathlib.Path(p).read_text(encoding='utf-8', errors='replace').replace('\r', '')


def rel(p):
    p = pathlib.Path(p).resolve()
    return p.relative_to(W).as_posix() if W in p.parents else '../' + p.relative_to(W.parent).as_posix()


def ref(p):
    return '`%s`（`%s`）' % (rel(p), sha(p))


def lines(p, pattern):
    return [x for x in text(p).split('\n') if re.search(pattern, x)]


def one(p, pattern):
    m = lines(p, pattern)
    if len(m) != 1:
        sys.exit('STOP: %s: %d lines match %r' % (pathlib.Path(p).name, len(m), pattern))
    return m[0]


def lineno(p, needle):
    m = [i for i, x in enumerate(text(p).split('\n'), 1) if needle in x]
    if len(m) != 1:
        sys.exit('STOP: %s: %d lines contain %r' % (pathlib.Path(p).name, len(m), needle))
    return m[0]


def cell(s):
    return str(s).replace('\n', ' ').replace('|', '\\|')


def hhmmss(iso):
    return datetime.datetime.fromisoformat(iso).astimezone(LOCAL).strftime('%H:%M:%S')


def sums(p):
    out = {}
    for x in text(p).split('\n'):
        m = re.match(r'^([0-9a-f]{64}) [ *](.+)$', x)
        if m:
            out[m.group(2)] = m.group(1)
    return out


# ---- 1 the saved script's run
scr = X / 'review_partition_02.sh'
frozen02 = R / 'REVIEW_PARTITION_02_PRE_RUN.sha256'
allogs = sorted(R.glob('REVIEW_PARTITION_%s_RUN_LOG_*.txt' % P))
logs = [p for p in allogs if ('partition %s all steps rc 0' % P) in text(p)]
if len(logs) != 1:
    sys.exit('STOP: completed run logs for %s: %d' % (P, len(logs)))
log = logs[0]
got = one(log, r'^script resume01/review_partition_02\.sh sha256 ').split()[-1]
want = sums(frozen02).get('resume01/review_partition_02.sh')
if not (got == want == sha(scr)):
    sys.exit('STOP: script digest: log %s, frozen list %s, now %s' % (got, want, sha(scr)))
fet = R / ('PARTITION_REVIEW_%s_FETCH_OUTPUT.txt' % P)
fet_line = one(fet, r'^\[ssh_log\] #\d+ ')
seen = W / re.search(r'stage end seen in (\S+) sha256', one(log, r'^previous N1b_1 reviewed; stage end seen in ')).group(1)
log_body = [x for x in text(log).split('\n') if x and not re.match(r'\S+: OK$', x)]
n_ok = len(lines(log, r'^\S+: OK$'))

# ---- 2 the fixed sentence in the headroom records
KEY = '推断：若别的账号的占用维持在最低那一次的水平或更高'
HR = sorted(R.glob('STATUS_W2_GPU0_HEADROOM_*.md'))
hrows, sents = [], set()
for p in HR:
    m = re.match(r'^- 最低一次：(\S+?)，空闲 (\d+)，距要求 ([+-]\d+)；低于要求的读数 (\d+) 次。$', one(p, r'^- 最低一次：'))
    if not m:
        sys.exit('STOP: %s: lowest line not in the expected form' % p.name)
    sents.add(one(p, '^- ' + KEY))
    hrows.append((p, m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4))))
if len(sents) != 1:
    sys.exit('STOP: the sentence differs between headroom records')
sent = sents.pop()[2:]
src_old, src_new = X / 'gpu0_headroom_n1_2.py', X / 'gpu0_headroom_02.py'
ln_fixed = lineno(src_old, KEY)
if KEY in text(src_new):
    sys.exit('STOP: gpu0_headroom_02.py touches the sentence')
need = int(one(ADM, r'^MIN_FREE_MIB = \d+$').split()[-1])
ln_free = lineno(ADM, "if card['free_mib'] < MIN_FREE_MIB:")
ln_co = lineno(ADM, "reasons.append('another CL308 process on this card')")
chk = R / ('PARTITION_REVIEW_%s_CHECK_OUTPUT.txt' % P)
adm_free = int(re.search(r'"free_mib": (\d+)', one(chk, r'^admission extract, shown: ')).group(1))
hrp = R / ('STATUS_W2_GPU0_HEADROOM_%s.md' % P)
trows = [m.groups() for m in (re.match(r'^\| (\d\d:\d\d:\d\d) \| (\d+) \| (\d+) \| (\d+) \| ([+-]\d+) \|', x)
                              for x in text(hrp).split('\n')) if m]
if not trows:
    sys.exit('STOP: no table rows in %s' % hrp.name)
mine = [r for r in hrows if r[0] == hrp]
if len(mine) != 1:
    sys.exit('STOP: this partition is not among the headroom records')
mine = mine[0]
maxres = int(re.search(r'"max_reserved": (\d+)', one(chk, r'^values: stage ')).group(1))

# ---- 4 delivery coverage of what the review script pins (computed before 3, which cites it)
FROZEN = ['REVIEW_PARTITION_02_PRE_RUN.sha256', 'PARTITION_REVIEW_PRE_RUN.sha256', 'HOLD_APPROVED_CL541_PRE_RUN.sha256',
          'WATCH_W2B_PRE_RUN.sha256']
own_list = R / ('SHA256SUMS_CL308_W2_PARTITION_%s.txt' % P)
if own_list.exists():
    sys.exit('STOP: %s exists already' % own_list.name)
DL = sorted(R.glob('SHA256SUMS_CL308_W2_*.txt'))
deliv = {}
for L in DL:
    for path, dg in sums(L).items():
        deliv.setdefault(path, []).append((L.name, dg))
cov, add = [], []
for F in FROZEN:
    entries = [('records/' + F, sha(R / F))] + sorted(sums(R / F).items())
    for path, dg in entries:
        if sha(W / path) != dg:
            sys.exit('STOP: %s differs from its frozen digest' % path)
        hits = deliv.get(path, [])
        same = [n for n, x in hits if x == dg]
        if hits and not same:
            sys.exit('STOP: %s was delivered with another digest: %s' % (path, hits))
        cov.append((F, path, dg, same))
        if not same and path not in add:
            add.append(path)

# ---- 3 the cross-check workflow
wf_src, jn_src, js_src = (pathlib.Path(a) for a in sys.argv[1:4])
if RUN not in js_src.name or jn_src.parent.name != RUN:
    sys.exit('STOP: the workflow files are not those of %s' % RUN)
d = json.loads(text(wf_src))
res = d['result']
KEYS = ['status', 'headroom', 'run-and-scans', 'check-vs-raw', 'delivery-list']
if [L['lens'] for L in res] != KEYS or any(L['result'] is None for L in res):
    sys.exit('STOP: lenses %s' % [L['lens'] for L in res])
n_jres = sum(1 for x in text(jn_src).split('\n') if x.strip() and json.loads(x).get('type') == 'result')
if n_jres != d['agentCount']:
    sys.exit('STOP: journal results %d, agents %d' % (n_jres, d['agentCount']))
if 'RULE13' not in text(js_src) or '检索只在点名的范围内做。' not in text(js_src):
    sys.exit('STOP: the workflow script does not carry rule 13')
ag = R / 'AGENT_SCAN_N1b_2_CROSSCHECK_OUTPUT.txt'
ag_line = one(ag, r'^transcripts \d+ calls ')
if not ag_line.endswith(' outside 0') or one(ag, r'^===== end rc ').split()[3] != '0':
    sys.exit('STOP: the agent scan is not clean')

ln_seen = lineno(scr, 'SEEN=""')
ln_92 = lineno(scr, 'exit 92;')
before, after = re.search(r'^\[run_ssh\] before (\S+) after (\S+)$', one(seen, r'^\[run_ssh\] before ')).groups()
end_line = one(seen, r'^stages \S+ pos_20261008_%s end rc=0$' % P)
TIMING = ('不改。该读数的请求 %s 开始、%s 结束（文件末行 `run_ssh` 的 before/after），阶段在 %s 结束，该读数里已有 '
          '`%s`；文件名取的是请求开始的时刻。复核脚本第 %d–%d 行只在一份读数里同时有该分区的 rc 行与 end 行时才往下走，'
          '否则退 92、什么都不发。' % (hhmmss(before), hhmmss(after), end_line.split()[1][11:19], end_line, ln_seen, ln_92))
n1b1_list = sums(R / 'SHA256SUMS_CL308_W2_PARTITION_N1b_1.txt')
others = [p for p in allogs if p != log]
for p in others:
    if 'STOP: previous partition N1b_1 has no status record (nothing sent)' not in text(p):
        sys.exit('STOP: %s is not a stop-93 attempt' % p.name)
    if n1b1_list.get(rel(p)) != sha(p):
        sys.exit('STOP: %s is not in the N1b_1 list with its digest' % p.name)
HANDLE = {
    'headroom-1': '成立。见第 2 节更正。',
    'run-and-scans-1': TIMING,
    'delivery-list-1': TIMING,
    'delivery-list-2': '部分成立，见第 4 节：四份冻结清单与其条目共 %d 项，%d 项已在更早的清单里以相同摘要交付，其余 %d 项列入本次清单。'
                       % (len(cov), len(cov) - len([c for c in cov if not c[3]]), len(add)),
    'delivery-list-3': '不改。`records/` 里 N1b_2 的尝试日志共 %d 份：%s。本次之外的%s都停在 93（什么都没发），已随 N1b_1 交付。'
                       % (len(allogs), '、'.join('`%s`' % p.name for p in allogs), '那份' if len(others) == 1 else '各份'),
}
serious = [(v['id'], L['lens'], v['finding'], v['verdict']) for L in res for v in L['verdicts']]
for k, _, _, _ in serious:
    if k not in HANDLE:
        sys.exit('STOP: no handling written for %s' % k)

# ---- 5 scans and watcher
cs = R / ('COMMAND_SCAN_PARTITION_%s_OUTPUT.txt' % P)
bs = R / ('COMMAND_SCAN_PARTITION_%s_BODIES_OUTPUT.txt' % P)
ws = R / ('WATCHER_STATE_%s_OUTPUT.txt' % P)
sec1 = text(cs).split('## 1 ', 1)[1].split('## 2 ', 1)[0].split('\n')[1:]
flag1 = [x for x in sec1 if re.match(r'^\d{4}-\d\d-\d\dT\S+Z [A-Z+]+ \| ', x)]
kinds = {'摘要清单的 `set -C` 新建': 0, '记忆文件追加': 0, '其他': []}
for x in flag1:
    if ' REDIRECT | ' in x and 'set -C && sha256sum' in x:
        kinds['摘要清单的 `set -C` 新建'] += 1
    elif ' REDIRECT | ' in x and '/memory" && printf' in x:
        kinds['记忆文件追加'] += 1
    else:
        kinds['其他'].append(x)

# ---- the document (built before any write; the copies' digests are those of their source bytes)
COPY = [(wf_src, 'N1b_2_CROSSCHECK_WORKFLOW_RESULT.json'), (jn_src, 'N1b_2_CROSSCHECK_WORKFLOW_JOURNAL.jsonl'),
        (js_src, 'N1b_2_CROSSCHECK_WORKFLOW_SCRIPT.js')]
for _, name in COPY:
    if (R / name).exists():
        sys.exit('STOP: records/%s exists already' % name)
cref = dict((name, '`records/%s`（`%s`）' % (name, sha(src))) for src, name in COPY)

L = [
    '# CL477 第二波分区状态 `pos_20261008_%s` 的补充' % P,
    '',
    '写前读钟：%s（+08:00）。与 `STATUS_W2_PARTITION_%s.md`、`STATUS_W2_GPU0_HEADROOM_%s.md` 一同交付。本文件不批准、'
    '不启动任何东西。' % (datetime.datetime.now().strftime('%Y-%m-%d %H:%M'), P, P),
    '',
    '## 1 这一分区由存好的脚本复核（CL566 第 3 节）',
    '',
    '脚本 %s，与冻结清单 %s 里的条目相同。本次运行的日志 %s，逐行：' % (ref(scr), ref(frozen02), ref(log)),
    '',
    '```',
] + log_body + [
    '```',
    '',
    '（日志里四份冻结清单逐文件的 `OK` 行未列出，共 %d 行。）取回经 `run_check2.sh`，输出 %s，其中 `%s`。'
    % (n_ok, ref(fet), fet_line),
    '',
    '## 2 更正：余量记录里一句固定的推断与数据不符（原记录不改）',
    '',
    '每份余量记录都有这一句：',
    '',
    '> %s' % sent,
    '',
    '它是 %s 第 %d 行的固定文字，不由数据算出；%s 没有改它。它是在 N1_2 的记录里写下的。各份记录的最低一次：' % (ref(src_old), ln_fixed, ref(src_new)),
    '',
    '| 记录 | 最低一次 | 当时空闲 MiB | 距要求 MiB | 那一句（距要求 < 0 才成立） |',
    '|---|---|---|---|---|',
] + ['| %s | %s | %d | %+d | %s |' % (ref(p), t, f, mg, '成立' if mg < 0 else '不成立') for p, t, f, mg, _ in hrows] + [
    '',
    '- 准入（%s）在空闲低于 %d MiB（第 %d 行）或卡上另有 CL308 进程（第 %d 行）时退 8，所以准入读到的空闲不含本任务的进程，'
    '约等于读数里的“空闲 + 本任务进程”。本分区：准入时 `free_mib` %d（%s 的 admission extract 行）；开始后第一次读数 %s，'
    '两者之和 %s。' % (ref(ADM), need, ln_free, ln_co, adm_free, ref(chk), trows[0][0], trows[0][3]),
    '- 更正（推断）：最低一次距要求为正的分区，别的账号的占用要比最低那一次再多出“距要求”那么多，准入才会被推迟；维持在那一水平'
    '不会。本分区最低一次距要求 %+d MiB。' % mine[3],
    '- 后半句“运行中的分区也可能因显存不足而失败”同是固定文字，不由数据推出。本分区运行中的最大保留显存是 %d B（约 %d MiB，'
    '核对输出 `values` 行）。' % (maxres, maxres // 2 ** 20),
    '- 处理：`gpu0_headroom_02.py` 在冻结清单里，存好的复核脚本每次都按它核，所以剩下的分区不改它，各自的补充照本节同样算出并'
    '更正。已交付的 N1_3、N1b_0、N1b_1 三份余量记录不改，以本节为更正。是否另做，请审查方裁定。',
    '',
    '## 3 只读交叉核对（工作流 `%s`：5 个视角各重算一部分，每条不符或疑点由 1 个反驳者复查）' % RUN,
    '',
    '- 原始结果 %s；逐代理结果 %s；工作流脚本 %s（每个提示原样带纪律第 13 条，并写明只准用 Read 读提示末尾点名的文件）。'
    % (cref['N1b_2_CROSSCHECK_WORKFLOW_RESULT.json'], cref['N1b_2_CROSSCHECK_WORKFLOW_JOURNAL.jsonl'],
       cref['N1b_2_CROSSCHECK_WORKFLOW_SCRIPT.js']),
    '- 代理调用扫描 %s：`%s`。' % (ref(ag), ag_line),
    '- 代理的结论不作证据；本文件里的更正与处理都由本脚本从保存的文件重新算出（CL557、CL566：结论由保存的脚本重新推出）。'
    '核对、状态记录与余量表本身没有因此改动。',
    '',
    '| 视角 | 比较项：相符 / 不符 / 无法核 | 发现：不符 / 疑点 / 备注 | 代理自报无法核的项 |',
    '|---|---|---|---|',
]
for Lx in res:
    r = Lx['result']
    c = [sum(1 for x in r['checked'] if x['result'] == k) for k in ('match', 'mismatch', 'not_verifiable')]
    f = [sum(1 for x in r['findings'] if x['severity'] == k) for k in ('mismatch', 'concern', 'note')]
    L.append('| %s | %d / %d / %d | %d / %d / %d | %d |' % (Lx['lens'], c[0], c[1], c[2], f[0], f[1], f[2],
                                                           len(r['not_verifiable'])))
L += [
    '',
    '不符与疑点，逐条（“内容”是代理原话）：',
    '',
    '| 编号 | 类别 | 内容 | 反驳者 | 处理 |',
    '|---|---|---|---|---|',
]
for k, lens, f, v in serious:
    verdict = '未审' if not v else ('成立' if v['real'] else '驳回')
    L.append('| %s | %s | %s | %s | %s |' % (k, f['severity'], cell(f['claim']), verdict, cell(HANDLE[k])))
L += ['', '备注（代理原话，不作处理）：', '']
for Lx in res:
    for i, f in enumerate(Lx['result']['findings'], 1):
        if f['severity'] == 'note':
            L.append('- %s-%d：%s' % (Lx['lens'], i, cell(f['claim'])))
L += [
    '',
    '## 4 复核脚本核对的冻结清单：交付覆盖',
    '',
    '比对的是 `records/SHA256SUMS_CL308_W2_*.txt` 共 %d 份已交付清单。每一项的摘要先与现在的文件重算相同。' % len(DL),
    '',
    '| 冻结清单 | 文件 | 摘要 | 已以相同摘要交付于 |',
    '|---|---|---|---|',
] + ['| %s | `%s` | `%s` | %s |' % (F, path, dg, '、'.join(same) if same else '无，列入本次清单') for F, path, dg, same in cov] + [
    '',
    '## 5 扫描与看门',
    '',
    '- 命令扫描 %s：`%s`；`%s`。第 1 节标出 %d 行：%s。'
    % (ref(cs), one(cs, r'^window '), one(cs, r'^## counts '), len(flag1),
       '，'.join(['%s %d 行' % (k, v) for k, v in kinds.items() if k != '其他'] +
                ['其他 %d 行（原样）：%s' % (len(kinds['其他']), '；'.join('`%s`' % cell(x) for x in kinds['其他']))
                 if kinds['其他'] else '其他 0 行'])),
    '- 发送内容扫描 %s：`%s`；`%s`。' % (ref(bs), one(bs, r'^pattern self-test'), one(bs, r'^files \d+, flagged lines \d+$')),
    '- 本机看门 %s：`%s`；`%s`。重新布置的看门带七个已见的键（`%s`）。'
    % (ref(ws), one(ws, r'^newest '), one(ws, r'^===== end rc '), 'rc:pos_20261008_%s:0' % P),
    '',
    '## 6 未核',
    '',
    '- 读数之间 GPU 0 的占用（余量记录同样写明）。',
    '- 交叉核对的 check-vs-raw 视角无法解开 RAW 里压缩的守卫记录；守卫三项只由 `check_partition_02.py` 得出（核对输出里 PASS）。',
    '- 下一分区 `pos_20261008_N1b_3` 准入时的读数，随它的核对一并取回。',
    '',
]
doc = '\n'.join(L).encode('utf-8')

# ---- writes, all exclusive
for src, name in COPY:
    with open(R / name, 'xb') as g:
        g.write(pathlib.Path(src).read_bytes())
out = R / ('STATUS_W2_PARTITION_%s_ADDENDUM.md' % P)
with open(out, 'xb') as g:
    g.write(doc)
for _, name in COPY:
    print(name, sha(R / name))
print(out.name, sha(out))
for path in add:
    print('ADD_TO_LIST', path)
print(doc.decode('utf-8'))
