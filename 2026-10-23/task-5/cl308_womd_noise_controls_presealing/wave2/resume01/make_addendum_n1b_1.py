# -*- coding: utf-8 -*-
"""Addendum to the N1b_1 partition status: what the saved script ran, the CL566 record's guard line, drafts edited
before first use, scans, watcher.  Built from saved files only (no digest or quoted line copied by hand).
usage: make_addendum_n1b_1.py        writes records/STATUS_W2_PARTITION_N1b_1_ADDENDUM.md (exclusive)
"""
import datetime
import hashlib
import pathlib
import re
import sys

if len(sys.argv) != 1:
    sys.exit('usage')
W = pathlib.Path(__file__).resolve().parent.parent
R = W / 'records'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def text(p):
    return p.read_text(encoding='utf-8', errors='replace').replace('\r', '')


def ref(p):
    return '`%s`（`%s`）' % (p.relative_to(W).as_posix(), sha(p))


def lines(p, pattern):
    return [x for x in text(p).split('\n') if re.search(pattern, x)]


def one(p, pattern):
    m = lines(p, pattern)
    if len(m) != 1:
        sys.exit('STOP: %s: %d lines match %r' % (p.name, len(m), pattern))
    return m[0]


logs = sorted(R.glob('REVIEW_PARTITION_N1b_1_RUN_LOG_*.txt'))
if len(logs) != 1:
    sys.exit('STOP: run logs for N1b_1: %d' % len(logs))
log = logs[0]
chk = R / 'PARTITION_REVIEW_N1b_1_CHECK_OUTPUT.txt'
fet = R / 'PARTITION_REVIEW_N1b_1_FETCH_OUTPUT.txt'
note = R / 'STATUS_W2_CL566_REVIEW_SCRIPT.md'
cs = R / 'COMMAND_SCAN_PARTITION_N1b_1_OUTPUT.txt'
bs = R / 'COMMAND_SCAN_PARTITION_N1b_1_BODIES_OUTPUT.txt'
ws = R / 'WATCHER_STATE_N1b_1_OUTPUT.txt'
L = [
    '# CL477 第二波分区状态 `pos_20261008_N1b_1` 的补充',
    '',
    '写前读钟：%s（+08:00）。与 `STATUS_W2_PARTITION_N1b_1.md`、`STATUS_W2_GPU0_HEADROOM_N1b_1.md` 一同交付。'
    % datetime.datetime.now().strftime('%Y-%m-%d %H:%M'),
    '',
    '## 1 这一分区由存好的脚本复核（CL566 第 3 节）',
    '',
    '脚本、冻结清单与演练见 %s。本次运行的日志 %s，逐行：' % (ref(note), ref(log)),
    '',
    '```',
] + [x for x in text(log).split('\n') if x and not re.match(r'\S+: OK$', x)] + [
    '```',
    '',
    '（日志里四份冻结清单逐文件的 `OK` 行未列出，共 %d 行。）取回经 `run_check2.sh`，输出 %s，其中 `%s`。'
    % (len(lines(log, r'^\S+: OK$')), ref(fet), one(fet, r'^\[ssh_log\] #\d+ ')),
    '',
    '## 2 CL566 记录第 4 节末条（“241 自己的守卫不受影响”）的依据',
    '',
    '写那一条时还没有核。现在由本分区的核对 %s 支持，其守卫区间是整个阶段，包含看门空档 12:02:47–12:04:19：' % ref(chk),
    '',
    '```',
    one(chk, r'^PASS guard: no unchecked tick since arming'),
    one(chk, r'^PASS guard: \d+ ticks in the interval, all clean'),
    one(chk, r'^PASS guard: largest gap over the interval'),
    re.sub(r'; worker seconds.*?; monitor lines \d+;', '; …;', one(chk, r'^values: stage ')),
    '```',
    '',
    '## 3 起稿时原地改过的三个自己的文件（都在第一次运行之前），请审查方裁定',
    '',
    '命令扫描 %s 第 1、3 节标出：' % ref(cs),
    '',
    '```',
] + [x for x in text(cs).split('\n') if re.search(r'OVERWRITE \| p\.write_bytes|Edit changed_or_failed_or_pending', x)] + [
    '```',
    '',
    '- `review_partition.sh`：创建后约 11 秒，用一段 python 在原处改写（`window` 一处的子壳问题），之后才第一次运行；'
    '它后来被第二版取代，从未在真实分区上运行。',
    '- `rehearse_review_partition_02.sh`：第一次运行之前删去一段会在本机临时目录留下副本的用例。',
    '- `make_cl566_note.py`：第一次运行之前把“看门空档”一句改成从文件取时间。',
    '- 三者都没有交付过、没有冻结、改时没有任何输出依赖它们。按纪律第 9 条（不覆盖）仍列在这里。以后起稿后的任何改动都另存新名。',
    '',
    '## 4 扫描与看门',
    '',
    '- 命令扫描 %s：`%s`；`%s`。第 1 节另三处 REDIRECT 是本轮自己的 `set -C` 新建与记忆追加。'
    % (ref(cs), one(cs, r'^window '), one(cs, r'^## counts ')),
    '- 发送内容扫描 %s：`%s`；两处都是运行日志在 `set -C` 下新建（`exec 5>`）。'
    % (ref(bs), one(bs, r'^files \d+, flagged lines \d+$')),
    '- 本机看门 %s：`%s`；`%s`；退出 0。' % (ref(ws), one(ws, r'^newest '), one(ws, r'^===== end rc ')),
    '',
]
out = R / 'STATUS_W2_PARTITION_N1b_1_ADDENDUM.md'
with open(out, 'xb') as f:
    f.write('\n'.join(L).encode('utf-8'))
print(out.name, sha(out))
print('\n'.join(L))
