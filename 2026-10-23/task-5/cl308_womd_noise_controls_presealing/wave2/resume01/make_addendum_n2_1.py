# -*- coding: utf-8 -*-
"""Addendum to the N2_1 partition status (CL477 wave 2, last partition), in the shorter form CL600 section 3 allows.

Sections: 1 the saved review script's run (and the 12:24 attempt that stopped at 93); 2 headroom (the fixed sentence gets
one line, per CL600 section 3); 3 the 20:23 watcher event gpu0_unreadable:4024843; 4 the read-only cross-check workflow
wf_37092497-7b8 and how each open point is handled; 5 delivery coverage (only newly listed items shown, with the total of
the rest); 6 scans and watcher; 7 not checked.
Derived from make_addendum_n2_0.py (kept unchanged).  Built from saved files only; no digest, number or quoted line is
typed by hand.  Every value is computed and every check is made first, so a STOP leaves no file.  Then the three
workflow files are copied into records/ and the addendum is written, all as new files (exclusive create).  Lines
'ADD_TO_LIST <path>' name the files this delivery's digest list must carry because no earlier list did.
usage: make_addendum_n2_1.py WORKFLOW_OUTPUT JOURNAL WORKFLOW_SCRIPT
  WORKFLOW_OUTPUT  the Workflow tool's task output file (JSON) of run wf_37092497-7b8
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
T5 = W.parent.parent
ADM = W.parent / 'wave1' / 'code' / 'admission.py'
CL600 = T5 / 'cl600_cl308_n1b3_acknowledged' / 'RULING_CL308_N1B3_ACKNOWLEDGED.md'
P, PREV, NEXT = 'N2_1', 'N2_0', 'seal_20261008'
RUN = 'wf_37092497-7b8'
PID = '4024843'
EVF = WW / 'W2B_WATCH_20261123_202129.txt'
EVS = R / 'WATCHER_STATE_EVENT_20261123_2023_OUTPUT.txt'
PRECEDENT = R / 'STATUS_W2_CL566_REVIEW_SCRIPT.md'


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def text(p):
    return pathlib.Path(p).read_text(encoding='utf-8', errors='replace').replace('\r', '')


def rel(p):
    p = pathlib.Path(p).resolve()
    if W in p.parents:
        return p.relative_to(W).as_posix()
    if W.parent in p.parents:
        return '../' + p.relative_to(W.parent).as_posix()
    return str(p)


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


def sums(p):
    out = {}
    for x in text(p).split('\n'):
        m = re.match(r'^([0-9a-f]{64}) [ *](.+)$', x)
        if m:
            out[m.group(2)] = m.group(1)
    return out


def utc(s):
    return datetime.datetime.fromisoformat(s.replace('Z', '+00:00'))


def local_ns(s):
    # '2026-11-23T20:23:33,316138788+08:00' -> naive local datetime with microseconds
    m = re.match(r'^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)(?:,(\d+))?\+08:00$', s)
    if not m:
        sys.exit('STOP: time %r' % s)
    t = datetime.datetime.fromisoformat(m.group(1))
    return t + datetime.timedelta(microseconds=int((m.group(2) or '0')[:6].ljust(6, '0')))


# ---- delivered lists (used by 1 and 5)
DL = sorted(R.glob('SHA256SUMS_CL308_W2_*.txt'))
deliv = {}
for Lp in DL:
    for path, dg in sums(Lp).items():
        deliv.setdefault(path, []).append((Lp.name, dg))
own_list = R / ('SHA256SUMS_CL308_W2_PARTITION_%s.txt' % P)
if own_list.exists():
    sys.exit('STOP: %s exists already' % own_list.name)

# ---- 1 the saved script's run
scr = X / 'review_partition_02.sh'
frozen02 = R / 'REVIEW_PARTITION_02_PRE_RUN.sha256'
allogs = sorted(R.glob('REVIEW_PARTITION_%s_RUN_LOG_*.txt' % P))
logs = [p for p in allogs if ('partition %s all steps rc 0' % P) in text(p)]
if len(logs) != 1:
    sys.exit('STOP: completed run logs for %s: %d' % (P, len(logs)))
log = logs[0]
others = [p for p in allogs if p != log]
for p in others:
    if ('STOP: previous partition %s has no status record (nothing sent)' % PREV) not in text(p):
        sys.exit('STOP: %s is not a stop-93 attempt' % p.name)
    if not [n for n, x in deliv.get(rel(p), []) if x == sha(p)]:
        sys.exit('STOP: %s was not delivered with its digest' % p.name)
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
seal_start = one(seen, r'^stages \S+ %s start ' % NEXT)
log_body = [x for x in text(log).split('\n') if x and not re.match(r'\S+: OK$', x)]
n_ok = len(lines(log, r'^\S+: OK$'))

# ---- 2 headroom
hrp = R / ('STATUS_W2_GPU0_HEADROOM_%s.md' % P)
low = re.match(r'^- 最低一次：(\S+?)，空闲 (\d+)，距要求 ([+-]\d+)；低于要求的读数 (\d+) 次。$', one(hrp, r'^- 最低一次：'))
if not low:
    sys.exit('STOP: lowest line not in the expected form')
KEY = '推断：若别的账号的占用维持在最低那一次的水平或更高'
one(hrp, '^- ' + KEY)
add2 = R / 'STATUS_W2_PARTITION_N1b_2_ADDENDUM.md'
one(add2, r'^## 2 更正')
one(CL600, r'^## 3 剩下两个分区')
need = int(one(ADM, r'^MIN_FREE_MIB = \d+$').split()[-1])
chk = R / ('PARTITION_REVIEW_%s_CHECK_OUTPUT.txt' % P)
vline = one(chk, r'^values: stage ')
maxres = int(re.search(r'"max_reserved": (\d+)', vline).group(1))

# ---- 3 the 20:23 event
ev_line = one(EVF, r'^EVENT ')
if ev_line != 'EVENT gpu0_unreadable:%s' % PID:
    sys.exit('STOP: event line %r' % ev_line)
ev_occ = one(EVF, r'^occ ')
ev_snap = one(EVF, r'^gpu0 \[')
ev_now = one(EVF, r'^now ').split()[1]
ev_check = one(EVF, r'^check ')
ev_ssh = one(EVF, r'^\[ssh_log\] #\d+ ')
first = re.search(r'\b%s:([^:\s]+):(\d+):(\w+)' % PID, ev_occ)
last = re.search(r'\b%s:([^:\s]+):(\d+):(\w+)' % PID, ev_snap)
if not first or not last or last.group(3) != 'unreadable' or first.group(1) == 'thsxw' or last.group(1) == 'thsxw':
    sys.exit('STOP: the event process is not as expected')
tpl = X / 's84_w2b_watch.template.sh'
ln_unr = lineno(tpl, 'ev "gpu0_unreadable:$2"')
ln_cmd = lineno(tpl, 'c=$(tr \'\\0\' \' \' 2>/dev/null < "$P/$2/cmdline")')
rep_ev = one(EVS, r'^repeater \[')
keys_ev = rep_ev.split()[4:]
keys_ev[-1] = keys_ev[-1].rstrip(']')
if ('gpu0_unreadable:%s' % PID) not in keys_ev or len([k for k in keys_ev if k.startswith('rc:')]) != 9:
    sys.exit('STOP: re-armed keys %s' % keys_ev)
rearm_at = ' '.join(rep_ev.split()[1:3])
after = sorted(p for p in WW.glob('W2B_WATCH_*.txt') if p.name > EVF.name)
after = [p for p in after if lines(p, r'^occ .* stage=pos_20261008_%s ' % P)]
if not after:
    sys.exit('STOP: no reading after the event')
first_after = one(after[0], r'^occ ').split()[1]
gap_s = (local_ns(first_after) - local_ns(ev_now)).total_seconds()
pid_after = [(p.name, len(lines(p, r'\b%s:' % PID))) for p in after]
guard = [one(chk, r'^PASS guard: no unchecked tick since arming'), one(chk, r'^PASS guard: \d+ ticks in the interval, all clean'),
         one(chk, r'^PASS guard: largest gap over the interval')]
one(PRECEDENT, r'^## 4 12:02 的看门事件')
bs = R / ('COMMAND_SCAN_PARTITION_%s_BODIES_OUTPUT.txt' % P)
bodies = [x[2:].split()[0] for x in lines(bs, r'^# ')]

# ---- 5 delivery coverage (computed before 4, which cites it)
FROZEN = ['REVIEW_PARTITION_02_PRE_RUN.sha256', 'PARTITION_REVIEW_PRE_RUN.sha256', 'HOLD_APPROVED_CL541_PRE_RUN.sha256',
          'WATCH_W2B_PRE_RUN.sha256']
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
OUTS = ['PARTITION_REVIEW_%s_FETCH_OUTPUT.txt' % P, 'PARTITION_REVIEW_%s_CHECK_OUTPUT.txt' % P,
        'PARTITION_STATUS_%s_MAKE_OUTPUT.txt' % P, 'GPU0_HEADROOM_%s_OUTPUT.txt' % P, 'WATCHER_STATE_%s_OUTPUT.txt' % P,
        EVS.name, 'COMMAND_SCAN_PARTITION_%s_OUTPUT.txt' % P, 'COMMAND_SCAN_PARTITION_%s_BODIES_OUTPUT.txt' % P,
        'AGENT_SCAN_%s_CROSSCHECK_OUTPUT.txt' % P]
DEPS = {'fetch_partition.py': ['resume01/s89_partition.template.sh', 'ssh/run_ssh.py'],
        'check_partition_02.py': ['resume01/check_partition.py'],
        'make_partition_status_02.py': ['resume01/make_partition_status.py'],
        'gpu0_headroom_02.py': ['resume01/gpu0_headroom_n1_2.py'],
        'scan_commands_since.py': ['supp03/scan_commands.py']}
for o in OUTS:
    po = R / o
    nm, b = re.match(r'^script (\S+) sha256 before ([0-9a-f]{64})$', one(po, r'^script \S+ sha256 before ')).groups()
    a = one(po, r'^script sha256 after ').split()[-1]
    rn = one(po, r'^runner run_check2\.sh sha256 ').split()[-1]
    if a != b or one(po, r'^===== end rc ').split()[3] != '0':
        sys.exit('STOP: %s: digest changed or rc not 0' % po.name)
    cover('运行输出 `%s`' % po.name, 'resume01/' + nm, b)
    cover('运行输出 `%s`' % po.name, 'resume01/run_check2.sh', rn)
    for dep in DEPS.get(nm, []):
        if "'%s'" % pathlib.PurePosixPath(dep).name not in text(X / nm):
            sys.exit('STOP: %s does not name %s' % (nm, dep))
        cover('由 `%s` 载入' % nm, dep, sha(W / dep))
fz_add = [c for c in cov[:n_frozen] if not c[3]]
fz_files = [c for c in cov[:n_frozen] if c[1] in ['records/' + f for f in FROZEN]]
if len(fz_files) != len(FROZEN):
    sys.exit('STOP: frozen list files in the coverage: %d' % len(fz_files))
producers = [c for c in cov[n_frozen:] if c[1] in ('resume01/watcher_state_w2b.sh', 'resume01/scan_commands_since.py',
                                                    'resume01/scan_sent_bodies.py', 'resume01/scan_agent_calls_02.py')]
if len(producers) != 4:
    sys.exit('STOP: scan and watcher-state producers in the coverage: %d' % len(producers))

# ---- 4 the cross-check workflow
wf_src, jn_src, js_src = (pathlib.Path(a) for a in sys.argv[1:4])
if RUN not in js_src.name or jn_src.parent.name != RUN:
    sys.exit('STOP: the workflow files are not those of %s' % RUN)
d = json.loads(text(wf_src))
res = d['result']
KEYS = ['status', 'headroom', 'run-and-scans', 'check-vs-raw', 'delivery-list', 'event']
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

s89 = X / 's89_partition.template.sh'
ln_rc = lineno(s89, 'echo "RC $(cat "$S/$STAGE.rc")"')
ln_stage = lineno(s89, '" $STAGE (start|end) "')
ln_h5 = lineno(s89, "sed 's/^/H5 /'")
ln_admit = lineno(s89, '"$S/admission.jsonl"')
ln_mon = lineno(s89, 'echo "MONITOR')
fet_now = one(R / ('review_pos_20261008_%s' % P) / 'RAW.txt', r'^NOW ').split()[1]
HANDLE = {
    'check-vs-raw-1': ('不改。取回在 %s，%s 之后；但 RC、STAGE、H5、ADMIT、MONITOR 五类行都按本阶段名或本分区的参数筛选（`s89_partition.template.sh` '
                       '第 %d、%d、%d、%d、%d 行），封存不会混进来。按取回时刻读的几项（代码文件、chain_W2B.out、STOP/YIELD、/home、'
                       'H5 总数、自布置起的未查守卫）若混入封存期间的状态，只会让核对失败，不会让它误过；本次全部 PASS。'
                       % (fet_now, seal_start, ln_rc, ln_stage, ln_h5, ln_admit, ln_mon)),
    'delivery-list-1': ('%s。四份冻结清单文件本身：%s；四份清单与其条目共 %d 个不同的文件，%d 个已在更早的清单里以相同摘要交付'
                        '（按全部 %d 份已交付清单比对；代理只能读其中两份）。'
                        % ('不成立' if not fz_add else '部分成立',
                           '；'.join('`%s` 于 %s' % (c[1], '、'.join(c[3]) if c[3] else '无，列入本次清单') for c in fz_files),
                           n_frozen, n_frozen - len(fz_add), len(DL))),
    'delivery-list-2': ('%s。产出看门状态、命令扫描、发送内容扫描与代理扫描的四个脚本：%s。'
                        % ('不成立' if all(c[3] for c in producers) else '部分成立',
                           '；'.join('`%s` 于 %s' % (c[1], '、'.join(c[3]) if c[3] else '无，列入本次清单') for c in producers))),
}
serious = [(v['id'], Lx['lens'], v['finding'], v['verdict']) for Lx in res for v in Lx['verdicts']]
for k, _, _, _ in serious:
    if k not in HANDLE:
        sys.exit('STOP: no handling written for %s' % k)
cvr = [Lx for Lx in res if Lx['lens'] == 'check-vs-raw'][0]['result']
guard_nv = [x['item'] for x in cvr['checked'] if x['result'] == 'not_verifiable' and 'guard' in x['item']]

# ---- 6 scans and watcher
cs = R / ('COMMAND_SCAN_PARTITION_%s_OUTPUT.txt' % P)
cs_prev = R / ('COMMAND_SCAN_PARTITION_%s_OUTPUT.txt' % PREV)
ws = R / ('WATCHER_STATE_%s_OUTPUT.txt' % P)
w_this = re.match(r'^window (\S+) to (\S+) tool calls ', one(cs, r'^window ')).groups()
w_prev = re.match(r'^window (\S+) to (\S+) tool calls ', one(cs_prev, r'^window ')).groups()
overlap_ms = int(round((utc(w_prev[1]) - utc(w_this[0])).total_seconds() * 1000))
if overlap_ms < 0:
    sys.exit('STOP: %d ms between the two command-scan windows are not scanned' % -overlap_ms)
sec1 = text(cs).split('## 1 ', 1)[1].split('## 2 ', 1)[0].split('\n')[1:]
flag1 = [x for x in sec1 if re.match(r'^\d{4}-\d\d-\d\dT\S+Z [A-Z+]+ \| ', x)]
K_LIST, K_MEM = '摘要清单的 `set -C` 新建', '记忆文件追加'
kinds = {K_LIST: 0, K_MEM: 0}
other1 = []
for x in flag1:
    if ' REDIRECT | ' in x and 'set -C && sha256sum' in x:
        kinds[K_LIST] += 1
    elif ' REDIRECT | ' in x and ('/memory" && printf' in x or '/memory && printf' in x):
        kinds[K_MEM] += 1
    else:
        other1.append(x)
sec3 = [x for x in text(cs).split('## 3 ', 1)[1].split('## 4 ', 1)[0].split('\n')[1:] if x.strip()]
rep = one(ws, r'^repeater \[')
keys = re.findall(r'rc:pos_20261008_\S+?:0', rep)
if len(keys) != 10 or ('rc:pos_20261008_%s:0' % P) not in keys or ('gpu0_unreadable:%s' % PID) not in rep:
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
    '# CL477 第二波分区状态 `pos_20261008_%s` 的补充（十个分区的最后一个）' % P,
    '',
    '写前读钟：%s（+08:00）。与 `STATUS_W2_PARTITION_%s.md`、`STATUS_W2_GPU0_HEADROOM_%s.md` 一同交付。按 CL600 第 3 节从简。'
    '本文件不批准、不启动任何东西。' % (datetime.datetime.now().strftime('%Y-%m-%d %H:%M'), P, P),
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
    '- `records/` 里 %s 的尝试日志共 %d 份；本次之外的 %s 停在 93（前一分区还没有状态记录，什么都没发），已以相同摘要交付于 %s。'
    % (P, len(allogs), '、'.join('`%s`' % p.name for p in others) or '无',
       '；'.join('、'.join(n for n, x in deliv.get(rel(p), []) if x == sha(p)) for p in others) or '无'),
    '- 链在本分区结束后随即进入封存：`%s`（看门读数 `%s`）。' % (seal_start, seen.name),
    '',
    '## 2 余量',
    '',
    '- 最低一次 %s，空闲 %s MiB，距要求（%d MiB，%s）%s MiB；低于要求的读数 %s 次（%s）。'
    % (low.group(1), low.group(2), need, ref(ADM), low.group(3), low.group(4), ref(hrp)),
    '- 记录里“%s……”一句：固定文字，见 %s 第 2 节与 %s 第 3 节。' % (KEY, ref(add2), ref(CL600)),
    '- 本分区运行中的最大保留显存 %d B（约 %d MiB，核对输出 `values` 行）。' % (maxres, maxres // 2 ** 20),
    '',
    '## 3 20:23 的看门事件 `gpu0_unreadable:%s`' % PID,
    '',
    '- 读数 `records/watch_w2b/%s`（`%s`）；`%s`；`%s`；`%s`。' % (EVF.name, sha(EVF), ev_ssh, ev_line, ev_check),
    '- 该进程在这份读数里：首次采样 `%s:%s:%s:%s`，末次 `%s:%s:%s:%s`（pid:属主:MiB:类别）；本账户 thsxw 的进程只有本任务的 cl308 '
    '工作进程，没有 cl417 类别。' % (PID, first.group(1), first.group(2), first.group(3), PID, last.group(1), last.group(2),
                              last.group(3)),
    '- 类别 `unreadable`（%s 第 %d–%d 行）：`/proc/<pid>/cmdline` 读出为空，而 `/proc/<pid>` 目录还在。'
    % (ref(tpl), ln_cmd, ln_unr),
    '- 处理与 12:02 的先例（%s 第 4 节）相同：对 241 没有任何动作；重新布置看门，把这一键记为已见。看门状态 %s：`%s`。'
    % (ref(PRECEDENT), ref(EVS), cell(rep_ev)),
    '- 没有看门覆盖的时段：事件那一轮的 `now %s` 到重新布置后的第一次采样 `occ %s`，%.1f 秒。241 自己的守卫覆盖整个阶段（核对输出）：'
    % (ev_now, first_after, gap_s),
    '',
    '```',
] + guard + [
    '```',
    '',
    '- 之后本阶段的 %d 份读数里 %s 出现的次数：%s。' % (len(after), PID, '，'.join('`%s` %d 次' % x for x in pid_after)),
    '- 本窗发送内容扫描（%s）列出的本会话新建的发送文件：%s；没有别的。' % (ref(bs), '、'.join('`%s`' % b for b in bodies)),
    '',
    '## 4 只读交叉核对（工作流 `%s`：6 个视角各重算一部分，每条不符或疑点由 1 个反驳者复查）' % RUN,
    '',
    '- 原始结果 %s；逐代理结果 %s；工作流脚本 %s（每个提示原样带纪律第 13 条，并写明只准用 Read 读提示末尾点名的文件）。'
    % (cref['%s_CROSSCHECK_WORKFLOW_RESULT.json' % P], cref['%s_CROSSCHECK_WORKFLOW_JOURNAL.jsonl' % P],
       cref['%s_CROSSCHECK_WORKFLOW_SCRIPT.js' % P]),
    '- 代理调用扫描 %s：`%s`。' % (ref(ag), ag_line),
    '- 代理的结论不作证据；本文件里的处理都由本脚本从保存的文件重新算出。核对、状态记录与余量表本身没有因此改动。',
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
    '## 5 交付覆盖（按 CL600 第 3 节只列新列入的项）',
    '',
    '- 比对的是 `records/SHA256SUMS_CL308_W2_*.txt` 共 %d 份已交付清单；每一项的摘要先与现在的文件重算相同。' % len(DL),
    '- 四份冻结清单的文件与其条目共 %d 个不同的文件；本次运行输出所记的脚本、运行器与这些脚本载入的文件另有 %d 个。'
    '合计 %d 个，其中 %d 个已在更早的清单里以相同摘要交付。' % (n_frozen, len(cov) - n_frozen, len(cov), len(cov) - len(add)),
    '- 新列入本次清单：%s。' % ('；'.join('%s：`%s`（`%s`）' % (src, path, dg) for src, path, dg, same in cov if not same) or '无'),
    '',
    '## 6 扫描与看门',
    '',
    '- 命令扫描 %s：`%s`；`%s`。与上一窗（%s）重叠 %d 毫秒（起点参数只到整秒）。第 1 节标出 %d 行：%s。'
    % (ref(cs), one(cs, r'^window '), one(cs, r'^## counts '), rel(cs_prev), overlap_ms, len(flag1),
       '，'.join(['%s %d 行' % (k, v) for k, v in kinds.items()] +
                ['其他 %d 行（原样）：%s' % (len(other1), '；'.join('`%s`' % cell(x) for x in other1))
                 if other1 else '其他 0 行'])),
    '- 命令扫描第 3 节（Write / Edit）原样：%s。' % ('；'.join('`%s`' % cell(x) for x in sec3) or '无'),
    '- 发送内容扫描 %s：`%s`；`%s`。' % (ref(bs), one(bs, r'^pattern self-test'), one(bs, r'^files \d+, flagged lines \d+$')),
    '- 本机看门 %s：`%s`；`%s`。重新布置的看门带十个分区的 rc 键与 `gpu0_unreadable:%s`，等封存与验收。'
    % (ref(ws), one(ws, r'^newest '), one(ws, r'^===== end rc '), PID),
    '',
    '## 7 未核',
    '',
    '- 读数之间 GPU 0 的占用（CL600 第 2 节：快照不算读数）；%s 命令行为空的原因（推断是那个进程正在退出）。' % PID,
    '- 交叉核对的 check-vs-raw 视角列为无法核的守卫项：%s。守卫三项只由 `check_partition_02.py` 得出（核对输出里 PASS）。'
    % ('；'.join('`%s`' % cell(x) for x in guard_nv) or '无'),
    '- 封存 `%s` 与验收：照 CL557 的读取程序另行核对与交付。' % NEXT,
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
