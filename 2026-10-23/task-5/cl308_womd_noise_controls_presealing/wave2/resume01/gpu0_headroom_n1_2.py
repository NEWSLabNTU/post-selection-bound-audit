# -*- coding: utf-8 -*-
"""GPU 0 free memory logged while pos_20261008_N1_2 ran, against the pinned admission threshold.  Offline, values only.

Why, written before this runs: a deferral (admission rc 8) halts the chain and cannot be resumed without a ruling.
For each saved watch reading: free = the script's first nvidia-smi line; own = the cl308 process in the 'occ' line of the
same instance whose time is nearest to the file's.  free + own estimates what admission would have seen with our worker
gone and everything else unchanged.  That estimate is an inference.  Nothing here is a pass criterion.
"""
import datetime
import hashlib
import pathlib
import re

S = pathlib.Path(__file__).resolve().parent
R = S.parent / 'records'
adm = S.parent.parent / 'wave1' / 'code' / 'admission.py'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def text(p):
    return p.read_text(encoding='utf-8', errors='replace').replace('\r', '')


pinned = re.search(r'^([0-9a-f]{64}) +admission\.py$', text(R / 'manifest_w2.sha256'), re.M).group(1)
if sha(adm) != pinned:
    raise SystemExit('STOP: local admission.py differs from the manifest')
need = int(re.search(r'^MIN_FREE_MIB = (\d+)', text(adm), re.M).group(1))

rows = []
skipped = []
for p in sorted((R / 'watch_w2b').glob('W2B_WATCH_20261123_0[345]*.txt')):
    if not '20261123_030041' <= p.stem[-15:] <= '20261123_050447':
        continue
    t = text(p)
    t0 = datetime.datetime.strptime(p.stem[-15:], '%Y%m%d_%H%M%S')
    free = re.search(r'^0, (\d+) MiB', t, re.M)
    occ = []
    for when, body in re.findall(r'^occ (\S+) stage=pos_20261008_N1_2 .*gpu0=\[(.*)\]', t, re.M):
        w = datetime.datetime.strptime(when[:19], '%Y-%m-%dT%H:%M:%S')
        occ.append((abs((w - t0).total_seconds()), body))
    if not free or not occ or min(occ)[0] > 30:
        skipped.append(p.name)
        continue
    body = min(occ)[1]
    own = sum(int(x) for x in re.findall(r':(\d+):cl308', body))
    if not own:
        skipped.append(p.name)
        continue
    f = int(free.group(1))
    rows.append((t0.strftime('%H:%M:%S'), f, own, f + own, f + own - need, p.name, sha(p)))

lines = [
    '# CL477 第二波：`pos_20261008_N1_2` 期间 GPU 0 的余量',
    '',
    '写前读钟：%s（+08:00）。只记，不做任何事（续跑 7）。' % datetime.datetime.now().strftime('%Y-%m-%d %H:%M'),
    '',
    '- 准入要求：空闲不少于 %d MiB（`admission.py` `%s`，与第二波清单相同）。' % (need, pinned),
    '- 不足时准入退 8：链停下、不留 STOP；续跑要先经审查方（CL539 裁定第 2 条）。',
    '',
    '| 时刻 | 当时空闲 | 本任务进程 | 两者之和（推断：若此刻准入会读到的空闲） | 距要求 | 原始文件 |',
    '|---|---|---|---|---|---|',
]
for hm, f, own, both, margin, name, h in rows:
    lines.append('| %s | %d | %d | %d | %+d | `%s`（`%s`） |' % (hm, f, own, both, margin, name, h))
low = min(rows, key=lambda r: r[4])
lines += [
    '',
    '- 单位 MiB。用了 %d 次读数，跳过 %d 次（%s）。' % (len(rows), len(skipped), '，'.join(skipped) or '无'),
    '- 最低一次：%s，空闲 %d，距要求 %+d；低于要求的读数 %d 次。' % (low[0], low[1], low[4], sum(r[4] < 0 for r in rows)),
    '- 推断：若别的账号的占用维持在最低那一次的水平或更高，某个分区的准入会被推迟而停链；运行中的分区也可能因显存不足而失败。',
    '- 未核：读数之间的占用；`pos_20261008_N1_3` 准入时的读数（随该分区的核对一并取回）。',
    '',
]
out = R / 'STATUS_W2_GPU0_HEADROOM_N1_2.md'
with open(out, 'xb') as g:
    g.write('\n'.join(lines).encode('utf-8'))
print(out.name, sha(out))
print('\n'.join(lines))
