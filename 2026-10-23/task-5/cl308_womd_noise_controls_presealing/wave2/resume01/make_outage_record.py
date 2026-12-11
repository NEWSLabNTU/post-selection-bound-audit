# -*- coding: utf-8 -*-
"""Record of the 02:09 connection outage, built from the saved outputs (CL539 ruling 4: every attempt recorded)."""
import datetime
import hashlib
import pathlib
import re

R = pathlib.Path(__file__).resolve().parent.parent / 'records'
CST = datetime.timezone(datetime.timedelta(hours=8))


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def text(p):
    return p.read_text(encoding='utf-8', errors='replace').replace('\r', '')


rows = []
for p in sorted((R / 'watch_w2b').glob('W2B_WATCH_20261123_02*.txt')):
    if not '20261123_020130' <= p.stem[-15:] <= '20261123_021251':
        continue
    t = text(p)
    n, rc = re.search(r'\[ssh_log\] (#\d+) host=\S+ rc=(\S+)', t).groups()
    a, b = [datetime.datetime.fromisoformat(x).astimezone(CST).strftime('%H:%M:%S')
            for x in re.search(r'\[run_ssh\] before (\S+) after (\S+)', t).groups()]
    err = re.search(r'^(ssh: .*|client_loop: .*)$', t, re.M)
    rows.append('| %s | %s–%s | %s | %s |' % (n, a, b, rc, err.group(1) if err else '读到，无新事件'))
hb = re.findall(r'^hb (\S+)$', text(R / 'watch_w2b' / 'W2B_WATCH_20261123_020130.txt'), re.M)[-1]
rec = next(iter(sorted(R.glob('CONNECTION_RECONNECT_20261123_0211*_OUTPUT.txt'))))
diag = next(iter(sorted(R.glob('CONNECTION_DIAG_20261123_0212*_OUTPUT.txt'))))
chk = R / 'OUTAGE_20261123_0209_CHECK_OUTPUT.txt'
values = re.search(r'^values: (.*)$', text(chk), re.M).group(1)

lines = [
    '# CL477 第二波：02:09 的一次连接中断',
    '',
    '写前读钟：%s（+08:00）。按 CL539 裁定第 4 条逐次记下。' % datetime.datetime.now().strftime('%Y-%m-%d %H:%M'),
    '',
    '- 断开前最后收到的一行：%s。恢复后第一次读到：02:12:53。' % hb,
    '',
    '| SSH 调用 | 起止 | rc | 结果 |',
    '|---|---|---|---|',
] + rows + [
    '',
    '- 连续 3 次连接失败之后试了一次 `rasdial NEWSLAB442`（02:11:07）。它答“已经连接”，随后一次仍失败：',
    '  `%s`（`%s`）。' % (rec.name, sha(rec)),
    '- 只读诊断（ping 全丢，路由走 NEWSLAB442）：`%s`（`%s`）。' % (diag.name, sha(diag)),
    '- 用户随后告知 VPN 已重连。连接恢复是否因此，未核。',
    '- 中断期间 241 照常在跑，11 项、不符 0：`%s`（`%s`）。' % (chk.name, sha(chk)),
    '  读数：%s。' % values,
    '- 没有重发任何会写入的脚本；按住脚本没有发送。',
    '',
]
out = R / 'STATUS_W2_OUTAGE_20261123_0209.md'
with open(out, 'xb') as f:
    f.write('\n'.join(lines).encode('utf-8'))
print(out.name, sha(out))
print('\n'.join(lines))
