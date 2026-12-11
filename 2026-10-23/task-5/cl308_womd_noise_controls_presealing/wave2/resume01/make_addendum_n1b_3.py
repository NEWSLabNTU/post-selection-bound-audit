# -*- coding: utf-8 -*-
"""Addendum to the N1b_3 partition status (CL477 wave 2).

Sections: 1 the saved review script's run; 2 the fixed headroom sentence (the N1b_2 addendum's section 2 correction,
recomputed for this partition) and the watcher's end-of-round GPU 0 snapshots that no record counts; 3 the read-only
cross-check workflow wf_2c70b71e-0dc and how each upheld or open point is handled; 4 delivery coverage of the four frozen
lists, of every script whose run output this delivery carries, and of the file each such script loads; 5 scans and
watcher; 6 not checked.
Same pattern as make_addendum_n1b_2.py, which is kept unchanged.  Built from saved files only; no digest, number or
quoted line is typed by hand.  Every value is computed and every check is made first, so a STOP leaves no file.  Then the
three workflow files are copied into records/ and the addendum is written, all as new files (exclusive create).  Lines
'ADD_TO_LIST <path>' name the files this delivery's digest list must carry because no earlier list did.
usage: make_addendum_n1b_3.py WORKFLOW_OUTPUT JOURNAL WORKFLOW_SCRIPT
  WORKFLOW_OUTPUT  the Workflow tool's task output file (JSON) of run wf_2c70b71e-0dc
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
WW = R / 'watch_w2b'
ADM = W.parent / 'wave1' / 'code' / 'admission.py'
P, PREV = 'N1b_3', 'N1b_2'
RUN = 'wf_2c70b71e-0dc'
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


def procs(s):
    out = []
    for y in s.split():
        f = y.split(':')
        if len(f) != 4 or not f[0].isdigit() or not f[2].isdigit():
            sys.exit('STOP: process entry %r' % y)
        out.append(f)
    return out


# ---- 1 the saved script's run
scr = X / 'review_partition_02.sh'
frozen02 = R / 'REVIEW_PARTITION_02_PRE_RUN.sha256'
allogs = sorted(R.glob('REVIEW_PARTITION_%s_RUN_LOG_*.txt' % P))
if len(allogs) != 1 or ('partition %s all steps rc 0' % P) not in text(allogs[0]):
    sys.exit('STOP: run logs for %s: %d, or the one log is not complete' % (P, len(allogs)))
log = allogs[0]
got = one(log, r'^script resume01/review_partition_02\.sh sha256 ').split()[-1]
want = sums(frozen02).get('resume01/review_partition_02.sh')
if not (got == want == sha(scr)):
    sys.exit('STOP: script digest: log %s, frozen list %s, now %s' % (got, want, sha(scr)))
fet = R / ('PARTITION_REVIEW_%s_FETCH_OUTPUT.txt' % P)
fet_line = one(fet, r'^\[ssh_log\] #\d+ ')
m = re.search(r'stage end seen in (\S+) sha256 ([0-9a-f]{64})$',
              one(log, r'^previous %s reviewed; stage end seen in ' % PREV))
seen = W / m.group(1)
if sha(seen) != m.group(2):
    sys.exit('STOP: %s differs from the digest in the run log' % seen.name)
log_body = [x for x in text(log).split('\n') if x and not re.match(r'\S+: OK$', x)]
n_ok = len(lines(log, r'^\S+: OK$'))

# ---- 2 the fixed sentence in the headroom records, and the end-of-round snapshots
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
add2 = R / 'STATUS_W2_PARTITION_N1b_2_ADDENDUM.md'
one(add2, r'^## 2 更正')
need = int(one(ADM, r'^MIN_FREE_MIB = \d+$').split()[-1])
chk = R / ('PARTITION_REVIEW_%s_CHECK_OUTPUT.txt' % P)
vline = one(chk, r'^values: stage ')
t_start, t_end = re.match(r'^values: stage (\S{19}) to (\S{19}), ', vline).groups()
maxres = int(re.search(r'"max_reserved": (\d+)', vline).group(1))
hrp = R / ('STATUS_W2_GPU0_HEADROOM_%s.md' % P)
stp = R / ('STATUS_W2_PARTITION_%s.md' % P)
mine = [r for r in hrows if r[0] == hrp]
if len(mine) != 1:
    sys.exit('STOP: this partition is not among the headroom records')
mine = mine[0]
low_rows = [x for x in text(hrp).split('\n') if x.startswith('| %s |' % mine[1])]
if len(low_rows) != 1:
    sys.exit('STOP: lowest row in %s: %d' % (hrp.name, len(low_rows)))
low_file = re.search(r'`(W2B_WATCH_\d{8}_\d{6}\.txt)`', low_rows[0]).group(1)
ln_occ_status = lineno(X / 'make_partition_status.py', '^occ (\\S{19})')
ln_occ_head = lineno(src_old, '^occ (\\S+) stage=pos_20261008_N1_2')
OCC = re.compile(r'^occ (\S+) stage=pos_20261008_%s elapsed=\d+ gpu0=\[ (.*) \]$' % P)
occ, snap, osum, ssum = {}, {}, {}, {}
for p in sorted(WW.glob('W2B_WATCH_*.txt')):
    t = text(p).split('\n')
    for i, x in enumerate(t):
        mo = OCC.match(x)
        if mo:
            if p.name in osum:
                sys.exit('STOP: two occ lines for %s in %s' % (P, p.name))
            e = procs(mo.group(2))
            osum[p.name] = (mo.group(1)[:19], sum(int(f[2]) for f in e if f[3] != 'cl308'))
            for f in e:
                if f[3] != 'cl308':
                    occ.setdefault((f[1], f[0]), []).append(int(f[2]))
        mn = re.match(r'^now (\S+)$', x)
        if mn and t_start <= mn.group(1)[:19] <= t_end:
            g = [z for z in t[i + 1:i + 4] if z.startswith('gpu0 [')]
            gm = re.match(r'^gpu0 \[ (.*) \]$', g[0]) if len(g) == 1 else None
            if not gm or p.name in ssum:
                sys.exit('STOP: snapshot after %s in %s' % (x, p.name))
            e = procs(gm.group(1))
            ssum[p.name] = (mn.group(1)[:19], sum(int(f[2]) for f in e if f[3] != 'cl308'))
            for f in e:
                if f[3] != 'cl308':
                    snap.setdefault((f[1], f[0]), []).append((int(f[2]), mn.group(1)[:19], p.name))
n_occ = len(osum)
if ('运行中 %d 次记下的读数' % n_occ) not in text(stp) or ('用了 %d 次读数' % n_occ) not in text(hrp):
    sys.exit('STOP: %d occ readings, not the count in the status or headroom record' % n_occ)
if low_file not in osum or not ssum:
    sys.exit('STOP: lowest reading %s has no occ line, or no snapshot in the interval' % low_file)
low_others = osum[low_file][1]
smax_name, (smax_t, smax_v) = max(ssum.items(), key=lambda kv: (kv[1][1], kv[1][0]))
beyond = []
for k in sorted(snap):
    for v in snap[k]:
        if k not in occ or not min(occ[k]) <= v[0] <= max(occ[k]):
            beyond.append((k, v))


def rng(k):
    if k not in occ:
        return '读数里没有这个进程'
    a, b = min(occ[k]), max(occ[k])
    return '读数里是 %d' % a if a == b else '读数里是 %d–%d' % (a, b)


beyond_txt = '；'.join('%s（pid %s）%d MiB（%s，`%s`；%s）' % (k[0], k[1], v[0], v[1][11:], v[2], rng(k))
                       for k, v in beyond) or '无'
snap_times = sorted(v[0] for v in ssum.values())
last_occ = max(v[0] for v in osum.values())
gap_end = int((datetime.datetime.fromisoformat(t_end) - datetime.datetime.fromisoformat(last_occ)).total_seconds())

# ---- 4 delivery coverage (computed before 3, which cites it)
FROZEN = ['REVIEW_PARTITION_02_PRE_RUN.sha256', 'PARTITION_REVIEW_PRE_RUN.sha256', 'HOLD_APPROVED_CL541_PRE_RUN.sha256',
          'WATCH_W2B_PRE_RUN.sha256']
own_list = R / ('SHA256SUMS_CL308_W2_PARTITION_%s.txt' % P)
if own_list.exists():
    sys.exit('STOP: %s exists already' % own_list.name)
DL = sorted(R.glob('SHA256SUMS_CL308_W2_*.txt'))
deliv = {}
for Lp in DL:
    for path, dg in sums(Lp).items():
        deliv.setdefault(path, []).append((Lp.name, dg))
cov, add = [], []


def cover(source, path, dg):
    if sha(W / path) != dg:
        sys.exit('STOP: %s differs from its recorded digest' % path)
    if any(c[1] == path for c in cov):
        return
    hits = deliv.get(path, [])
    same = [n for n, x in hits if x == dg]
    if hits and not same:
        sys.exit('STOP: %s was delivered with another digest: %s' % (path, hits))
    cov.append((source, path, dg, same))
    if not same:
        add.append(path)


for F in FROZEN:
    cover('冻结清单 `%s`' % F, 'records/' + F, sha(R / F))
    for path, dg in sorted(sums(R / F).items()):
        cover('冻结清单 `%s`' % F, path, dg)
n_frozen = len(cov)
OUTS = ['PARTITION_REVIEW_%s_FETCH_OUTPUT.txt', 'PARTITION_REVIEW_%s_CHECK_OUTPUT.txt',
        'PARTITION_STATUS_%s_MAKE_OUTPUT.txt', 'GPU0_HEADROOM_%s_OUTPUT.txt', 'WATCHER_STATE_%s_OUTPUT.txt',
        'COMMAND_SCAN_PARTITION_%s_OUTPUT.txt', 'COMMAND_SCAN_PARTITION_%s_BODIES_OUTPUT.txt',
        'AGENT_SCAN_%s_CROSSCHECK_OUTPUT.txt']
DEPS = {'fetch_partition.py': ['resume01/s89_partition.template.sh', 'ssh/run_ssh.py'],
        'check_partition_02.py': ['resume01/check_partition.py'],
        'make_partition_status_02.py': ['resume01/make_partition_status.py'],
        'gpu0_headroom_02.py': ['resume01/gpu0_headroom_n1_2.py'],
        'scan_commands_since.py': ['supp03/scan_commands.py']}
for o in OUTS:
    po = R / (o % P)
    nm, b = re.match(r'^script (\S+) sha256 before ([0-9a-f]{64})$', one(po, r'^script \S+ sha256 before ')).groups()
    a = one(po, r'^script \S+ sha256 after ').split()[-1]
    rn = one(po, r'^runner run_check2\.sh sha256 ').split()[-1]
    if a != b or one(po, r'^===== end rc ').split()[3] != '0':
        sys.exit('STOP: %s: digest changed or rc not 0' % po.name)
    cover('运行输出 `%s`' % po.name, 'resume01/' + nm, b)
    cover('运行输出 `%s`' % po.name, 'resume01/run_check2.sh', rn)
    for dep in DEPS.get(nm, []):
        if "'%s'" % pathlib.PurePosixPath(dep).name not in text(X / nm):
            sys.exit('STOP: %s does not name %s' % (nm, dep))
        cover('由 `%s` 载入' % nm, dep, sha(W / dep))
n_run = len(cov) - n_frozen
run_add = [c[1] for c in cov[n_frozen:] if not c[3]]

# ---- 3 the cross-check workflow
wf_src, jn_src, js_src = (pathlib.Path(a) for a in sys.argv[1:4])
if RUN not in js_src.name or jn_src.parent.name != RUN:
    sys.exit('STOP: the workflow files are not those of %s' % RUN)
d = json.loads(text(wf_src))
res = d['result']
KEYS = ['status', 'headroom', 'run-and-scans', 'check-vs-raw', 'delivery-list']
if [Lx['lens'] for Lx in res] != KEYS or any(Lx['result'] is None for Lx in res):
    sys.exit('STOP: lenses %s' % [Lx['lens'] for Lx in res])
n_jres = sum(1 for x in text(jn_src).split('\n') if x.strip() and json.loads(x).get('type') == 'result')
if n_jres != d['agentCount']:
    sys.exit('STOP: journal results %d, agents %d' % (n_jres, d['agentCount']))
if 'RULE13' not in text(js_src) or '检索只在点名的范围内做。' not in text(js_src):
    sys.exit('STOP: the workflow script does not carry rule 13')
ag = R / ('AGENT_SCAN_%s_CROSSCHECK_OUTPUT.txt' % P)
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
fz3 = [c for c in cov[:n_frozen] if c[1] in ['records/' + f for f in FROZEN[1:]]]
fz_add = [c for c in cov[:n_frozen] if not c[3]]
HANDLE = {
    'status-1': ('不改。状态记录只用每轮开头带本阶段标记的 `occ` 行（`make_partition_status.py` 第 %d 行），并写明“读数之间没有看”；'
                 '快照的比对见第 2 节。是否把快照也算作读数，请审查方裁定。' % ln_occ_status),
    'headroom-1': '成立，与 N1b_2 补充第 2 节是同一句固定文字；本分区的更正见第 2 节。',
    'run-and-scans-1': TIMING,
    'delivery-list-1': ('%s。三份冻结清单的交付：%s（第 4 节，按全部 %d 份已交付清单比对；代理只能读其中两份）。'
                        % ('不成立' if all(c[3] for c in fz3) else '部分成立',
                           '；'.join('`%s` 于 %s' % (c[1], '、'.join(c[3]) if c[3] else '无，列入本次清单') for c in fz3),
                           len(DL))),
    'delivery-list-2': ('%s。四份冻结清单与其条目共 %d 项，%d 项已在更早的清单里以相同摘要交付，%d 项列入本次清单（第 4 节逐项）。'
                        % ('不成立' if not fz_add else '部分成立', n_frozen, n_frozen - len(fz_add), len(fz_add))),
}
serious = [(v['id'], Lx['lens'], v['finding'], v['verdict']) for Lx in res for v in Lx['verdicts']]
for k, _, _, _ in serious:
    if k not in HANDLE:
        sys.exit('STOP: no handling written for %s' % k)
cvr = [Lx for Lx in res if Lx['lens'] == 'check-vs-raw'][0]['result']
guard_nv = [x['item'] for x in cvr['checked'] if x['result'] == 'not_verifiable' and 'guard' in x['item']]

# ---- 5 scans and watcher
cs = R / ('COMMAND_SCAN_PARTITION_%s_OUTPUT.txt' % P)
bs = R / ('COMMAND_SCAN_PARTITION_%s_BODIES_OUTPUT.txt' % P)
ws = R / ('WATCHER_STATE_%s_OUTPUT.txt' % P)
sec1 = text(cs).split('## 1 ', 1)[1].split('## 2 ', 1)[0].split('\n')[1:]
flag1 = [x for x in sec1 if re.match(r'^\d{4}-\d\d-\d\dT\S+Z [A-Z+]+ \| ', x)]
kinds = {'摘要清单的 `set -C` 新建': 0, '记忆文件追加': 0, '写到本机临时目录 `$TEMP` 的编码探针（不在任务目录内，未删除）': 0}
other1 = []
for x in flag1:
    if ' REDIRECT | ' in x and 'set -C && sha256sum' in x:
        kinds['摘要清单的 `set -C` 新建'] += 1
    elif ' REDIRECT | ' in x and '/memory" && printf' in x:
        kinds['记忆文件追加'] += 1
    elif ' REDIRECT | ' in x and '"$TEMP/enc_probe.txt"' in x:
        kinds['写到本机临时目录 `$TEMP` 的编码探针（不在任务目录内，未删除）'] += 1
    else:
        other1.append(x)
sec3 = [x for x in text(cs).split('## 3 ', 1)[1].split('## 4 ', 1)[0].split('\n')[1:] if x.strip()]
rep = one(ws, r'^repeater \[')
keys = re.findall(r'rc:pos_20261008_\S+?:0', rep)
if len(keys) != 8 or ('rc:pos_20261008_%s:0' % P) not in keys:
    sys.exit('STOP: watcher keys %s' % keys)

# ---- the document (built before any write; the copies' digests are those of their source bytes)
COPY = [(wf_src, '%s_CROSSCHECK_WORKFLOW_RESULT.json' % P), (jn_src, '%s_CROSSCHECK_WORKFLOW_JOURNAL.jsonl' % P),
        (js_src, '%s_CROSSCHECK_WORKFLOW_SCRIPT.js' % P)]
for _, name in COPY:
    if (R / name).exists():
        sys.exit('STOP: records/%s exists already' % name)
cref = dict((name, '`records/%s`（`%s`）' % (name, sha(src))) for src, name in COPY)
out = R / ('STATUS_W2_PARTITION_%s_ADDENDUM.md' % P)
if out.exists():
    sys.exit('STOP: %s exists already' % out.name)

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
    '## 2 余量记录里那句固定推断，与看门每轮末尾的快照（原记录不改）',
    '',
    '每份余量记录都有这一句：',
    '',
    '> %s' % sent,
    '',
    '它是 %s 第 %d 行的固定文字，%s 没有改它；更正见 %s 第 2 节。各份记录的最低一次（本次重新算）：'
    % (ref(src_old), ln_fixed, ref(src_new), ref(add2)),
    '',
    '| 记录 | 最低一次 | 当时空闲 MiB | 距要求 MiB | 那一句（距要求 < 0 才成立） |',
    '|---|---|---|---|---|',
] + ['| %s | %s | %d | %+d | %s |' % (ref(p), t, f, mg, '成立' if mg < 0 else '不成立') for p, t, f, mg, _ in hrows] + [
    '',
    '- 本分区最低一次距要求 %+d MiB（%s，`%s`），那一句%s。准入要求 %d MiB 取自 %s。'
    % (mine[3], mine[1], low_file, '成立' if mine[3] < 0 else '不成立：别的账号的占用要比那一次再多出这么多，准入才会被推迟',
       need, ref(ADM)),
    '- 后半句“运行中的分区也可能因显存不足而失败”同是固定文字。本分区运行中的最大保留显存是 %d B（约 %d MiB，核对输出 '
    '`values` 行）。' % (maxres, maxres // 2 ** 20),
    '- 看门每轮末尾还有一行 GPU 0 快照（`now` 之后的 `gpu0 [...]`）。状态记录（`make_partition_status.py` 第 %d 行）与余量'
    '记录（`gpu0_headroom_n1_2.py` 第 %d 行）都只用每轮开头的 `occ` 行，本阶段 %d 行。阶段区间 %s 至 %s 内另有快照 %d 行'
    '（%s 至 %s）。' % (ln_occ_status, ln_occ_head, n_occ, t_start, t_end, len(ssum), snap_times[0][11:], snap_times[-1][11:]),
    '- 快照里别的账号的合计最多 %d MiB（%s，`%s`）；最低余量那次读数时是 %d MiB。%s'
    % (smax_v, smax_t[11:], smax_name, low_others,
       '快照没有高于它，最低一次不变。' if smax_v <= low_others else '快照高于它（推断：按快照算，最低余量会更低）。'),
    '- 快照里超出状态记录逐进程范围的值：%s。' % beyond_txt,
    '- 处理：已交付的余量记录与状态记录都不改，以 N1b_2 补充第 2 节与本节为更正；剩下的分区照样各自算出。是否另做，'
    '请审查方裁定。',
    '',
    '## 3 只读交叉核对（工作流 `%s`：5 个视角各重算一部分，每条不符或疑点由 1 个反驳者复查）' % RUN,
    '',
    '- 原始结果 %s；逐代理结果 %s；工作流脚本 %s（每个提示原样带纪律第 13 条，并写明只准用 Read 读提示末尾点名的文件）。'
    % (cref['%s_CROSSCHECK_WORKFLOW_RESULT.json' % P], cref['%s_CROSSCHECK_WORKFLOW_JOURNAL.jsonl' % P],
       cref['%s_CROSSCHECK_WORKFLOW_SCRIPT.js' % P]),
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
    '## 4 交付覆盖',
    '',
    '比对的是 `records/SHA256SUMS_CL308_W2_*.txt` 共 %d 份已交付清单。每一项的摘要先与现在的文件重算相同。前 %d 项是复核脚本'
    '核对的四份冻结清单与其条目；后 %d 项是本次交付的运行输出所记的脚本、运行器，与这些脚本载入的文件（`DEPS`，每项先确认'
    '脚本里写着它的文件名）。' % (len(DL), n_frozen, n_run),
    '',
    '| 来源 | 文件 | 摘要 | 已以相同摘要交付于 |',
    '|---|---|---|---|',
] + ['| %s | `%s` | `%s` | %s |' % (src, path, dg, '、'.join(same) if same else '无，列入本次清单') for src, path, dg, same in cov] + [
    '',
    '- 冻结清单部分：%d 项里 %d 项列入本次清单。运行输出部分：%d 项里 %d 项列入本次清单%s。'
    % (n_frozen, len(fz_add), n_run, len(run_add), ('（%s）' % '、'.join('`%s`' % x for x in run_add)) if run_add else ''),
    '',
    '## 5 扫描与看门',
    '',
    '- 命令扫描 %s：`%s`；`%s`。第 1 节标出 %d 行：%s。'
    % (ref(cs), one(cs, r'^window '), one(cs, r'^## counts '), len(flag1),
       '，'.join(['%s %d 行' % (k, v) for k, v in kinds.items()] +
                ['其他 %d 行（原样）：%s' % (len(other1), '；'.join('`%s`' % cell(x) for x in other1))
                 if other1 else '其他 0 行'])),
    '- 命令扫描第 3 节（Write / Edit）原样：%s。' % ('；'.join('`%s`' % cell(x) for x in sec3) or '无'),
    '- 发送内容扫描 %s：`%s`；`%s`。' % (ref(bs), one(bs, r'^pattern self-test'), one(bs, r'^files \d+, flagged lines \d+$')),
    '- 本机看门 %s：`%s`；`%s`。重新布置的看门带 %d 个已见的键，含 `%s`。'
    % (ref(ws), one(ws, r'^newest '), one(ws, r'^===== end rc '), len(keys), 'rc:pos_20261008_%s:0' % P),
    '',
    '## 6 未核',
    '',
    '- 读数之间 GPU 0 的占用（只有第 2 节的快照）；最后一次读数 %s 到阶段结束 %s 之间 %d 秒没有读数。'
    % (last_occ[11:], t_end[11:], gap_end),
    '- 交叉核对的 check-vs-raw 视角列为无法核的守卫项：%s。守卫三项只由 `check_partition_02.py` 得出（核对输出里 PASS）。'
    % ('；'.join('`%s`' % cell(x) for x in guard_nv) or '无'),
    '- 下一分区 `pos_20261008_N2_0` 准入时的读数，随它的核对一并取回。',
    '',
]
doc = '\n'.join(L).encode('utf-8')

# ---- writes, all exclusive
for src, name in COPY:
    with open(R / name, 'xb') as g:
        g.write(pathlib.Path(src).read_bytes())
with open(out, 'xb') as g:
    g.write(doc)
for _, name in COPY:
    print(name, sha(R / name))
print(out.name, sha(out))
for path in add:
    print('ADD_TO_LIST', path)
print(doc.decode('utf-8'))
