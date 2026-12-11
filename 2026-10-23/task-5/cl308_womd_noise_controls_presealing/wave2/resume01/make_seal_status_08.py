# -*- coding: utf-8 -*-
"""Status record for the seed-08 seal and acceptance check (CL477 wave 2; CL557 procedure, CL600 section 4).

Sections: 1 the procedure as run (chain_ended, frozen lists, one fetch, check with self-test, values, comparison);
2 the branches that run only on seed 08 (CL557 section 2: observed vs expected, first run on real output); 3 what the
seal and acceptance recorded for 20261008 (receipt digests on 241, seal and acceptance results); 4 the read-only
cross-check workflow wf_19ed8101-d3b and how each open point is handled; 5 scans; 6 not checked.
Built from saved files only; no digest, number or quoted line is typed by hand.  Every value is computed and every check
is made first, so a STOP leaves no file.  Then the three workflow files are copied into records/ and the record is
written, all as new files (exclusive create).
usage: make_seal_status_08.py WORKFLOW_OUTPUT JOURNAL WORKFLOW_SCRIPT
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
WW = R / 'watch_w2b'
SEED = '20261008'
RUN = 'wf_19ed8101-d3b'
D = R / 'review_seal_20261008_20261123_230034'
RAW, REQ = D / 'RAW.txt', D / 'REQUEST.sh'
FET = R / 'SEAL_20261008_FETCH_OUTPUT.txt'
CHK = R / 'SEAL_20261008_CHECK_03_OUTPUT.txt'
VAL = R / 'SEAL_20261008_VALUES_OUTPUT.txt'
CMP = R / 'SEAL_20261008_VALUES_COMPARE_OUTPUT.txt'
VAL07 = R / 'SEAL_REHEARSAL_20261007_VALUES_OUTPUT.txt'
CHK07 = R / 'SEAL_REHEARSAL_20261007_CHECK_03_OUTPUT.txt'
FROZEN = [R / 'SEAL_CHECK_PRE_RUN.sha256', R / 'SEAL_VALUES_PRE_RUN.sha256']
CE = WW / 'W2B_WATCH_20261123_230014.txt'
RECV = R / 'STATUS_W2_CL557_RECEIVED.md'
PREP = R / 'STATUS_W2_SEAL_CHECK_PREP.md'
PIN = R / 'review_w2a_close' / 'CODE_PIN.json'
GR = R / 'review_r_20261008' / 'GATE_R_20261008.json'
GV = R / 'review_w2a_close' / 'GATE_V_20261008.json'
PLAN = W.parent / 'wave2_plan' / 'WAVE2_RUN_PLAN.md'
PARTS = ['N1_0', 'N1_1', 'N1_2', 'N1_3', 'N1b_0', 'N1b_1', 'N1b_2', 'N1b_3', 'N2_0', 'N2_1']


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def text(p):
    return pathlib.Path(p).read_text(encoding='utf-8', errors='replace').replace('\r', '')


def rel(p):
    p = pathlib.Path(p).resolve()
    if W in p.parents:
        return p.relative_to(W).as_posix()
    return '../' + p.relative_to(W.parent).as_posix()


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


def cell(s, n=None):
    s = str(s).replace('\n', ' ').replace('|', '\\|')
    return s if n is None or len(s) <= n else s[:n] + '…'


def sums(p):
    out = {}
    for x in text(p).split('\n'):
        m = re.match(r'^([0-9a-f]{64}) [ *](.+)$', x)
        if m:
            out[m.group(2)] = m.group(1)
    return out


def real_section(p):
    t = text(p).split('\n')
    k = [i for i, x in enumerate(t) if re.match(r'^checks \d+, different \d+$', x)]
    if not k:
        sys.exit('STOP: no summary line in %s' % pathlib.Path(p).name)
    return t[:k[0] + 1]


def epoch_local(e):
    return datetime.datetime.fromtimestamp(float(e), datetime.timezone(datetime.timedelta(hours=8))).strftime('%Y-%m-%d %H:%M:%S')


# ---- 1 procedure
ce_line = one(CE, r'^chain_ended ')
ce_event = one(CE, r'^EVENT ')
if 'chain_ended' not in ce_event or json.loads(ce_line.split(' ', 1)[1]).get('rc') != 0:
    sys.exit('STOP: chain_ended reading')
ce_req = re.search(r'^\[run_ssh\] before (\S+) after (\S+)$', one(CE, r'^\[run_ssh\] before '), re.M).groups()
frozen_rows = []
for F in FROZEN:
    for path, dg in sums(F).items():
        if sha(W / path) != dg:
            sys.exit('STOP: %s differs from %s' % (path, F.name))
        frozen_rows.append((F.name, path, dg))
frozen_by_path = dict((p, d) for _, p, d in frozen_rows)
runs = []
for po in (FET, CHK, VAL, CMP):
    nm, b = re.match(r'^script (\S+) sha256 before ([0-9a-f]{64})$', one(po, r'^script \S+ sha256 before ')).groups()
    a = one(po, r'^script sha256 after ').split()[-1]
    rn = one(po, r'^runner run_check2\.sh sha256 ').split()[-1]
    rc = one(po, r'^===== end rc ').split()[3]
    if not (a == b == frozen_by_path.get('resume01/' + nm)) or rn != frozen_by_path.get('resume01/run_check2.sh') or rc != '0':
        sys.exit('STOP: %s: script %s, runner or rc not as frozen' % (po.name, nm))
    runs.append((po, nm, b, one(po, r'^start ')[6:], rc))
fet_ssh = one(FET, r'^\[ssh_log\] #\d+ ')
fet_dir = one(FET, r'^dir ').split()[1]
fet_raw = one(FET, r'^raw sha256 ').split()[-1]
fet_inst = one(FET, r'^instance sha256 ').split()[-1]
if fet_dir != D.name or fet_raw != sha(RAW) or fet_inst != sha(REQ):
    sys.exit('STOP: fetch output does not match the directory, RAW or REQUEST')
raw_now = one(RAW, r'^NOW ').split()[1]
sec = real_section(CHK)
n_pass = sum(1 for x in sec if x.startswith('PASS '))
n_diff = sum(1 for x in sec if x.startswith('DIFFERENT '))
n_nir = sum(1 for x in sec if x.startswith('NOT IN REHEARSAL'))
summary = sec[-1]
if n_diff or n_nir or summary != 'checks %d, different 0' % n_pass:
    sys.exit('STOP: real-run section: pass %d, different %d, not in rehearsal %d, %r' % (n_pass, n_diff, n_nir, summary))
self_line = one(CHK, r'^self-test mutations ')
n_caught = len(lines(CHK, r'^SELF-TEST CAUGHT: '))
m = re.match(r'^self-test mutations (\d+), missed 0 \[\]$', self_line)
if not m or int(m.group(1)) != n_caught:
    sys.exit('STOP: self-test %r, caught %d' % (self_line, n_caught))
values_line = one(CHK, r'^values: seal ')
receipt_line = one(CHK, r'^seal receipt sha256 ')
notcmp = one(CHK, r'^not compared: ')
val_summary = one(VAL, r'^checks \d+, different \d+$')
cmp_lines = [one(CMP, r'^compared lines '), one(CMP, r'^summary lines '), one(CMP, r'^(SAME|DIFFERENT)$')]
if cmp_lines[2] != 'SAME' or val_summary != summary:
    sys.exit('STOP: comparison not SAME')
n07 = re.match(r'^compared lines (\d+) ', one(R / 'SEAL_REHEARSAL_20261007_VALUES_COMPARE_OUTPUT.txt', r'^compared lines ')).group(1)
nir07 = sum(1 for x in real_section(CHK07) if x.startswith('NOT IN REHEARSAL'))

# ---- 2 branches run only on seed 08
vt = text(VAL).split('\n')
branches, details = [], []
cur = None
for i, x in enumerate(vt, 1):
    if re.match(r'^(PASS|DIFFERENT) ', x):
        cur = {'line': i, 'check': x, 'tags': [], 'got': None, 'want': None}
        branches.append(cur)
    elif x.startswith('    TAG ') and cur:
        cur['tags'].append(x.strip()[4:])
    elif x.startswith('    VALUE got ') and cur:
        cur['got'] = (i, x.strip()[10:])
    elif x.startswith('    VALUE want ') and cur:
        cur['want'] = (i, x.strip()[11:])
    elif x.startswith('    DETAIL '):
        details.append((i, x.strip()[7:]))
    if re.match(r'^checks \d+, different \d+$', x):
        break
tagged = [b for b in branches if b['tags']]
if not tagged or any(b['got'] is None or b['want'] is None or b['got'][1] != b['want'][1] or not b['check'].startswith('PASS ')
                     for b in tagged):
    sys.exit('STOP: a tagged branch without equal got and want')
flip = [b for b in tagged if any('differs from the rehearsal' in t for t in b['tags'])]
first = [b for b in tagged if any('first run of this branch' in t for t in b['tags'])]
if len(lines(VAL07, r'^\s+TAG ')) != 0:
    sys.exit('STOP: TAG lines on the 07 rehearsal')
det07 = [x.strip() for x in lines(VAL07, r'^\s+DETAIL ')]
det07_kinds = sorted(set(re.match(r'^DETAIL (\S+ \S+)', x).group(1) for x in det07))
recv_sentence = one(RECV, 'DETAIL 只走到')

# ---- 3 what the seal and acceptance recorded
recs = [x.split() for x in lines(RAW, r'^REC ')]
recs_again = dict((x.split()[1], x.split()[2:4]) for x in lines(RAW, r'^REC_AGAIN '))
for k, v in recs_again.items():
    if [r[2:4] for r in recs if r[1] == k] != [v]:
        sys.exit('STOP: REC_AGAIN differs for %s' % k)
seal_res = one(RAW, r'^SEAL_LOG_RESULT ')
acc_res = one(RAW, r'^ACCEPT_LOG_RESULT ')
stage_lines = lines(RAW, r'^STAGE ')
chain_w2b = one(RAW, r'^CHAIN_W2B ')
pin = json.loads(text(PIN))
pin_keys = sorted(pin['gate_receipts'])
r08, v08 = sha(GR), sha(GV)
pin_text = text(PIN)
if r08 in pin_text or v08 in pin_text:
    sys.exit('STOP: the pin does name a seed-08 R or V digest; the handling below would be wrong')
rv_on241 = dict((r[1], r[2]) for r in recs if r[1] in ('GATE_R_20261008.json', 'GATE_V_20261008.json'))
if rv_on241 != {'GATE_R_20261008.json': r08, 'GATE_V_20261008.json': v08}:
    sys.exit('STOP: local R/V copies differ from the digests on 241')
plan_418 = one(PLAN, r'cl308_gpu\.py:418')
s6_pin_l = [x for x in sec if x.startswith('PASS S6 receipts the pin also binds = seal: ')]
if len(s6_pin_l) != 1:
    sys.exit('STOP: S6 pin lines in the real-run section: %d' % len(s6_pin_l))
s6_pin = s6_pin_l[0]
s6_pin07 = [x for x in real_section(CHK07) if x.startswith('PASS S6 receipts the pin also binds = seal: ')]
s6_bind = [x for x in sec if x.startswith('PASS S6 ') and ('binding record' in x or 'files on 241' in x)]

# ---- partitions' admission lines (for the CL286 point)
adm = []
for p in PARTS:
    c = R / ('PARTITION_REVIEW_%s_CHECK_OUTPUT.txt' % p)
    adm.append((p, one(c, r'^PASS no training, CL286 or CL308 co-resident at admission: ')))
modes = [x for x in stage_lines if ' start mode=' in x]
if len(modes) != 2 or any(not x.endswith('mode=cpu') for x in modes):
    sys.exit('STOP: seal/acceptance modes %s' % modes)

# ---- 4 the cross-check workflow
wf_src, jn_src, js_src = (pathlib.Path(a) for a in sys.argv[1:4])
if RUN not in js_src.name or jn_src.parent.name != RUN:
    sys.exit('STOP: the workflow files are not those of %s' % RUN)
d = json.loads(text(wf_src))
res = d['result']
KEYS = ['seal-side', 'accept-guard-side', 'branches-08', 'manifest-vs-partitions', 'run-integrity', 'stop-conditions']
if [Lx['lens'] for Lx in res] != KEYS or any(Lx['result'] is None for Lx in res):
    sys.exit('STOP: lenses %s' % [Lx['lens'] for Lx in res])
n_jres = sum(1 for x in text(jn_src).split('\n') if x.strip() and json.loads(x).get('type') == 'result')
if n_jres != d['agentCount']:
    sys.exit('STOP: journal results %d, agents %d' % (n_jres, d['agentCount']))
if 'RULE13' not in text(js_src) or '检索只在点名的范围内做。' not in text(js_src):
    sys.exit('STOP: the workflow script does not carry rule 13')
ag = R / 'AGENT_SCAN_SEAL_20261008_CROSSCHECK_OUTPUT.txt'
ag_line = one(ag, r'^transcripts \d+ calls ')
if not ag_line.endswith(' outside 0') or one(ag, r'^===== end rc ').split()[3] != '0':
    sys.exit('STOP: the agent scan is not clean')
HANDLE = {
    'branches-08-1': ('成立，是 %s 里一句话写错，不影响任何 PASS / DIFFERENT 行。原句：“%s”。07 演练的 VALUES 输出 %s 里 DETAIL 出现在 %d 处：%s；'
                      'TAG 0 行（这半句对）。该记录已交付，不改，以本条为更正。'
                      % (ref(RECV), cell(recv_sentence.strip('- ')), ref(VAL07), len(det07_kinds),
                         '、'.join('`%s`' % k for k in det07_kinds))),
    'run-integrity-2': ('不改，记下事实，请审查方看是否需要另做。第二波代码钉 %s 的 `gate_receipts` 只有 %s，种子 08 的 R、V 摘要（%s、%s）'
                        '在钉里任何位置都不出现；计划 %s 已写明：“%s”。所以本项在 08 上比 %s 项（07 演练是 %s）。08 的 R、V 由另外几项绑定：%s。'
                        % (ref(PIN), '、'.join(pin_keys), r08, v08, ref(PLAN), cell(plan_418.strip('- ')),
                           re.search(r': (\d+) items compared$', s6_pin).group(1),
                           re.search(r': (\d+) items compared$', s6_pin07[0]).group(1) if s6_pin07 else '?',
                           '；'.join('`%s`' % x for x in s6_bind))),
    'stop-conditions-1': ('记下。封存与验收都在 CPU 上跑（%s），不经 GPU 准入；十个分区的核对各有一行 `no training, CL286 or CL308 co-resident '
                          'at admission` 为 PASS。本记录范围内的读数只列 GPU 0 的进程属主，GPU 1 的占用者没有记录；本会话对任何进程没有做任何动作'
                          '（命令扫描）。CL286 的进程在封存与验收期间是否在 241 上，未核。'
                          % '；'.join('`%s`' % x for x in modes)),
}
serious = [(v['id'], Lx['lens'], v['finding'], v['verdict']) for Lx in res for v in Lx['verdicts']]
for k, _, _, _ in serious:
    if k not in HANDLE:
        sys.exit('STOP: no handling written for %s' % k)

# ---- 5 scans
cs = R / 'COMMAND_SCAN_SEAL_20261008_OUTPUT.txt'
bs = R / 'COMMAND_SCAN_SEAL_20261008_BODIES_OUTPUT.txt'
cs_prev = R / 'COMMAND_SCAN_PARTITION_N2_1_OUTPUT.txt'


def sec2_hits(p):
    s2 = text(p).split('## 2 ', 1)[1].split('## 3 ', 1)[0].split('\n')
    out, cur_f = set(), None
    for x in s2:
        if x.startswith('# '):
            cur_f = x[2:].split()[0]
        elif x.startswith('   ') and cur_f:
            out.add((cur_f, x.strip()))
    return out


new_hits = sorted(sec2_hits(cs) - sec2_hits(cs_prev))
sec1 = text(cs).split('## 1 ', 1)[1].split('## 2 ', 1)[0].split('\n')[1:]
flag1 = [x for x in sec1 if re.match(r'^\d{4}-\d\d-\d\dT\S+Z [A-Z+]+ \| ', x)]
kinds = {'摘要清单的 `set -C` 新建': 0, '记忆文件追加': 0}
other1 = []
for x in flag1:
    if ' REDIRECT | ' in x and 'set -C && sha256sum' in x:
        kinds['摘要清单的 `set -C` 新建'] += 1
    elif ' REDIRECT | ' in x and ('/memory" && printf' in x or '/memory && printf' in x):
        kinds['记忆文件追加'] += 1
    else:
        other1.append(x)

# ---- document
COPY = [(wf_src, 'SEAL_20261008_CROSSCHECK_WORKFLOW_RESULT.json'), (jn_src, 'SEAL_20261008_CROSSCHECK_WORKFLOW_JOURNAL.jsonl'),
        (js_src, 'SEAL_20261008_CROSSCHECK_WORKFLOW_SCRIPT.js')]
out = R / 'STATUS_W2_SEAL_20261008.md'
for p in [R / n for _, n in COPY] + [out]:
    if p.exists():
        sys.exit('STOP: %s exists already' % p.name)
cref = dict((n, '`records/%s`（`%s`）' % (n, sha(s))) for s, n in COPY)

L = [
    '# CL477 第二波：种子 20261008 的封存与验收核对',
    '',
    '写前读钟：%s（+08:00）。照 CL557 的读取程序（%s 第 5 节，%s 第 2 节）执行。本文件不批准、不启动任何东西。'
    % (datetime.datetime.now().strftime('%Y-%m-%d %H:%M'), ref(PREP), ref(RECV)),
    '',
    '## 1 程序与结果',
    '',
    '1. 链结束：看门读数 `records/watch_w2b/%s`（`%s`；请求 %s 至 %s）：' % (CE.name, sha(CE), ce_req[0], ce_req[1]),
    '',
    '```',
] + stage_lines + [chain_w2b, ce_line, ce_event, '```', '',
    '2. 两份冻结清单 %s、%s 共 %d 项，本脚本现在重算全部相同；下面四次运行的脚本与运行器摘要（运行前、运行后）都等于清单里的条目，退出码都是 0：'
    % (ref(FROZEN[0]), ref(FROZEN[1]), len(frozen_rows)),
    '',
    '| 输出 | 脚本 | 摘要 | 开始 | rc |',
    '|---|---|---|---|---|',
] + ['| %s | `%s` | `%s` | %s | %s |' % (ref(po), nm, b, st, rc) for po, nm, b, st, rc in runs] + [
    '',
    '3. 取回只一次：`%s`；目录 `records/%s`；`RAW.txt`（`%s`），`REQUEST.sh`（`%s`）；RAW 的 `NOW %s`，晚于 `chain_ended`。'
    % (fet_ssh, D.name, sha(RAW), sha(REQ), raw_now),
    '4. 核对（带自检）：正式部分 PASS %d 行、DIFFERENT %d 行、NOT IN REHEARSAL %d 行，`%s`；自检 `%s`（`SELF-TEST CAUGHT` %d 行）。'
    % (n_pass, n_diff, n_nir, summary, self_line, n_caught),
    '5. 逐项值：`%s`；与核对输出逐行比较：%s。07 演练比较的是 %s 行，多的一行是 07 正式部分的 NOT IN REHEARSAL（%d 行）；08 上为 0，相应分支照常执行。'
    % (val_summary, '；'.join('`%s`' % x for x in cmp_lines), n07, nir07),
    '6. 核对输出里的三行原样：',
    '',
    '```',
    values_line,
    receipt_line,
    notcmp,
    '```',
    '',
    '## 2 只在 08 上才走的分支（CL557 第 2 节；这些分支第一次在真实输出上执行）',
    '',
    '观察值与预期值取自 %s，逐项相同。“本波”三项（S6、S7、S8）在 08 上预期为 False，观察值也是 False。过长的值只列开头，全文见所注行号。' % ref(VAL),
    '',
    '| 核对 | 标记 | 观察值 | 预期值 |',
    '|---|---|---|---|',
] + ['| %s | %s | %s（第 %d 行） | %s（第 %d 行） |' % (cell(b['check']), cell('；'.join(b['tags'])), cell(b['got'][1], 160), b['got'][0],
                                                cell(b['want'][1], 160), b['want'][0]) for b in tagged] + [
    '',
    '- 标为“第一次在真实输出上执行”的 %d 项，标为“预期与演练不同”的 %d 项。' % (len(first), len(flip)),
    '- DETAIL 行原样：',
    '',
    '```',
] + ['%s（第 %d 行）' % (x, i) for i, x in details] + [
    '```',
    '',
    '## 3 20261008 的门与封存（RAW 里 241 上的文件：名称、摘要、字节、修改时刻）',
    '',
    '| 文件 | 摘要 | 字节 | 修改时刻（+08:00） |',
    '|---|---|---|---|',
] + ['| `%s` | `%s` | %s | %s |' % (r[1], r[2], r[3], epoch_local(r[4])) for r in recs] + [
    '',
    '```',
    seal_res,
    acc_res,
    '```',
    '',
    '- 三份封存文件读取前后各读一次，摘要与字节相同（`REC_AGAIN` 行）。',
    '',
    '## 4 只读交叉核对（工作流 `%s`：6 个视角各重算一部分，每条不符或疑点由 1 个反驳者复查）' % RUN,
    '',
    '- 原始结果 %s；逐代理结果 %s；工作流脚本 %s（每个提示原样带纪律第 13 条，并写明只准用 Read 读提示末尾点名的文件）。'
    % (cref['SEAL_20261008_CROSSCHECK_WORKFLOW_RESULT.json'], cref['SEAL_20261008_CROSSCHECK_WORKFLOW_JOURNAL.jsonl'],
       cref['SEAL_20261008_CROSSCHECK_WORKFLOW_SCRIPT.js']),
    '- 代理调用扫描 %s：`%s`。' % (ref(ag), ag_line),
    '- 代理的结论不作证据；本文件里的处理都由本脚本从保存的文件重新算出。核对输出与 VALUES 输出本身没有因此改动。',
    '',
    '| 视角 | 比较项：相符 / 不符 / 无法核 | 发现：不符 / 疑点 / 备注 | 代理自报无法核的项 |',
    '|---|---|---|---|',
]
for Lx in res:
    r = Lx['result']
    c = [sum(1 for x in r['checked'] if x['result'] == k) for k in ('match', 'mismatch', 'not_verifiable')]
    f = [sum(1 for x in r['findings'] if x['severity'] == k) for k in ('mismatch', 'concern', 'note')]
    L.append('| %s | %d / %d / %d | %d / %d / %d | %d |' % (Lx['lens'], c[0], c[1], c[2], f[0], f[1], f[2], len(r['not_verifiable'])))
L += ['', '不符与疑点，逐条（“内容”是代理原话）：', '', '| 编号 | 类别 | 内容 | 反驳者 | 处理 |', '|---|---|---|---|---|']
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
    '十个分区核对的准入行（与 stop-conditions-1 有关）：',
    '',
    '```',
] + ['%s %s' % (p, x) for p, x in adm] + [
    '```',
    '',
    '## 5 扫描',
    '',
    '- 命令扫描 %s：`%s`；`%s`。第 1 节标出 %d 行：%s。'
    % (ref(cs), one(cs, r'^window '), one(cs, r'^## counts '), len(flag1),
       '，'.join(['%s %d 行' % (k, v) for k, v in kinds.items()] +
                ['其他 %d 行（原样）：%s' % (len(other1), '；'.join('`%s`' % cell(x) for x in other1)) if other1 else '其他 0 行'])),
    '- 第 2 节（被扫描脚本里的静态文字）比上一窗（%s）多出的命中：%s。`check_seal_03.py` 那一处是变量名 `cp`，不是复制命令。'
    % (rel(cs_prev), '；'.join('`%s`：`%s`' % (f, cell(h)) for f, h in new_hits) or '无'),
    '- 发送内容扫描 %s：`%s`；`%s`。' % (ref(bs), one(bs, r'^pattern self-test'), one(bs, r'^files \d+, flagged lines \d+$')),
    '- 本窗之后（23:03）有一条命令把这份扫描的一段重定向到本机 `/tmp/s2_seal.txt`（任务目录之外，没有删除），落在下一扫描窗。',
    '',
    '## 6 未核',
    '',
    '- 核对输出 `not compared` 一行所列各项（分片字节与内容、身份映射的行、CL250 账本文件与检查点等，见第 1 节第 6 条）。',
    '- 封存与验收期间 GPU 1 的占用者，CL286 的进程是否在 241 上（第 4 节 stop-conditions-1）。',
    '- 种子 08 的 R、V 不在第二波代码钉的 `gate_receipts` 里（第 4 节 run-integrity-2），是否需要另做，请审查方看。',
    '',
]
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
