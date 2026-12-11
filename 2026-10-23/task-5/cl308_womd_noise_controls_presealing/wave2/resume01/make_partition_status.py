# -*- coding: utf-8 -*-
"""One status row (a new file) for a reviewed partition: time, forecast, co-occupancy from logged readings, new total.

usage: make_partition_status.py METHOD A     after a passed PARTITION_REVIEW_<METHOD>_<A>_CHECK_OUTPUT.txt
Forecasts come from the two wave-1 seeds' stage durations (stages.log): they are inferences, printed as such.
"""
import datetime
import hashlib
import pathlib
import re
import sys

M, A = sys.argv[1:]
W = pathlib.Path(__file__).resolve().parent.parent
R = W / 'records'
ORDER = ['pos_%%s_%s_%d' % (m, i) for m, i in [('N1', i) for i in range(4)] + [('N1b', i) for i in range(4)]
         + [('N2', i) for i in range(2)]] + ['seal_%s', 'accept_%s']
NOW = ORDER.index('pos_%%s_%s_%s' % (M, A))
L = W.parent / 'wave1' / 'fetched' / 'final' / 'status' / 'stages.log'
mins, start = {}, {}
for line in L.read_text(encoding='utf-8').splitlines():
    m = re.match(r'(\S{19}),\d+\+08:00 (\S+) (start mode=|end rc=0)', line)
    if not m:
        continue
    t = datetime.datetime.strptime(m.group(1), '%Y-%m-%dT%H:%M:%S')
    if m.group(3).startswith('start'):
        start[m.group(2)] = t
    elif m.group(2) in start:
        mins[m.group(2)] = (t - start.pop(m.group(2))).total_seconds() / 60
w1 = {s: [mins[o % s] for o in ORDER] for s in ('20261006', '20261007')}

C = R / ('PARTITION_REVIEW_%s_%s_CHECK_OUTPUT.txt' % (M, A))
text = C.read_text(encoding='utf-8', errors='replace')
checks = re.search(r'^checks (\d+), different 0\s*$', text, re.M)
v = re.search(r'values: stage (\S+) to (\S+), ([\d.]+) min', text)
if not (checks and v and '===== end rc 0 ' in text):
    sys.exit('STOP: the saved check did not pass')
t0, t1 = [datetime.datetime.strptime(x, '%Y-%m-%dT%H:%M:%S') for x in v.group(1, 2)]
took = float(v.group(3))
occ, readings = {}, set()
for p in sorted((R / 'watch_w2b').glob('W2B_WATCH_*.txt')):
    body = p.read_text(encoding='utf-8', errors='replace')
    for when, gpu in re.findall(r'^occ (\S{19})\S* stage=pos_20261008_%s_%s elapsed=\d+ gpu0=\[(.*)\]' % (M, A), body, re.M):
        readings.add(when)
        for x in gpu.split():
            pid, user, mib, kind = x.split(':')
            if kind != 'cl308':
                occ.setdefault((user, mib), set()).add(pid)
adm = re.search(r'^admission extract, shown: (.*)$', text, re.M).group(1)
at_entry = re.findall(r'"mib": (\d+) "pid": \d+ "training": (?:true|false) "user": "([^"]+)"', adm)
free = re.search(r'"free_mib": (\d+)', adm).group(1)

rest = range(NOW + 1, 12)
eta = sorted(t1 + datetime.timedelta(minutes=sum(w1[s][i] for i in rest)) for s in w1)
seal = sorted(t1 + datetime.timedelta(minutes=sum(w1[s][i] for i in rest if i < 10)) for s in w1)
fast = t1 + datetime.timedelta(minutes=sum(min(w1[s][i] for s in w1) for i in rest if i < 10))
hm = lambda t: t.strftime('%m-%d %H:%M')
doc = '\n'.join([
    '# CL477 第二波分区状态：`pos_20261008_%s_%s`' % (M, A),
    '',
    '写前读钟：%s（+08:00）。' % datetime.datetime.now().strftime('%Y-%m-%d %H:%M'),
    '',
    '| 项 | 值 |',
    '|---|---|',
    '| 起止 | %s 至 %s |' % (v.group(1), v.group(2)),
    '| 实测用时 | %.1f 分钟 |' % took,
    '| 事前预计（第一波同一分区） | 06：%.1f 分钟；07：%.1f 分钟 |' % (w1['20261006'][NOW], w1['20261007'][NOW]),
    '| 共卡：准入时的读数 | 空闲 %s MiB；%s |' % (free, '，'.join('%s %s MiB' % (u, m) for m, u in at_entry) or '无'),
    '| 共卡：运行中 %d 次记下的读数 | %s |' % (
        len(readings), '，'.join('%s %s MiB ×%d' % (u, m, len(p)) for (u, m), p in sorted(occ.items())) or '无'),
    '| 核对 | %s 项、不符 0 |' % checks.group(1),
    '| 核对输出 | `%s`（`%s`） |' % (C.name, hashlib.sha256(C.read_bytes()).hexdigest()),
    '| 新的总预计（推断） | 验收完成 %s 至 %s |' % (hm(eta[0]), hm(eta[1])),
    '| 封存开始（推断） | %s 至 %s；按每个分区较快的一颗相加，最早约 %s |' % (hm(seal[0]), hm(seal[1]), hm(fast)),
    '',
    '共卡只按记下的读数写，读数之间没有看。未比：分片字节与内容（封存时由闸重算），及核对输出末行所列各项。',
    ''])
out = R / ('STATUS_W2_PARTITION_%s_%s.md' % (M, A))
with open(out, 'xb') as f:
    f.write(doc.encode('utf-8'))
print(out.name, hashlib.sha256(out.read_bytes()).hexdigest())
print(doc)
