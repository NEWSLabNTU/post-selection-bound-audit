"""Write records/STATUS_W2_SUPPLEMENT_04.md and its checksum list.  Digests and counts are read here.

Fixed before the run; any difference -> exit 1, nothing written:
  1 the note's check shows six PASS, no DIFFERENT, and the digest of the note as it is now;
  2 the state reading shows launcher 445757, no decision and no plan;
  3 the local watcher is in the process list;
  4 the scan has no match in shell commands;
  5 the scan recomputed digests and none differs.
"""
import datetime
import hashlib
import json
import pathlib
import re
import sys

W = pathlib.Path(__file__).resolve().parent.parent
R = W / 'records'


def text(name):
    return (R / name).read_text(encoding='utf-8', errors='replace').replace('\r', '')


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


chk, st, wa, scan = [text(n) for n in ('S04_LOG_NOTE_CHECK_OUTPUT.txt', 'S04_STATE_OUTPUT.txt',
                                       'S04_WATCHER_STATE_OUTPUT.txt', 'COMMAND_SCAN_S04_OUTPUT.txt')]
note = R / 'REPORT_NOTE_SEALED_SSH_LOG.md'
cnt = json.loads(scan.split('## counts ', 1)[1].split('\n', 1)[0])
checks = [('1 note', chk.count('\nPASS ') == 6 and 'DIFFERENT' not in chk and sha(note) in chk),
          ('2 launcher waiting', re.search(r'^\s*445757\s+1\s', st, re.M) is not None
           and 'no DECISION.json' in st and 'plan_W2B absent' in st),
          ('3 watcher running', re.search(r'^\d+ .*ssh/watch_w2\.py', wa, re.M) is not None),
          ('4 no match in shell commands', not any(k.startswith('1:') for k in cnt)),
          ('5 no digest differs', cnt['6:compared'] > 0 and cnt['6:different'] == 0)]
for name, ok in checks:
    print('PASS' if ok else 'DIFFERENT', name)
if not all(ok for _, ok in checks):
    print('STOP: nothing written')
    sys.exit(1)

window = re.search(r'window (\S+) to (\S+) tool calls (\d+)', scan).groups()
v = dict(now=datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'), note=sha(note),
         at=re.search(r'^now (\S{19})', st, re.M).group(1), no=re.findall(r'\[ssh_log\] #(\d+)', st)[-1],
         k=re.search(r'K done lines: (\d+)', st).group(1), w0=window[0], w1=window[1], n=window[2],
         compared=cnt['6:compared'], scan=scan.rstrip('\n'))
body = '''# CL308 第二波补充 04：交付记录

写于 %(now)s（+08:00，脚本读时钟）。

1. **第 1、3 项：** 收到，`ACCEPT_20261006.json` 一项结案；v2 的十二条照旧。
2. **第 2 项：** 供报告原样收入的一句已写入 `REPORT_NOTE_SEALED_SSH_LOG.md`（`%(note)s`）。没有恢复或改动已封存的日志。报告本身在接收完成后才写。
3. **第 4 项：** %(at)s（SSH #%(no)s）启动器进程 445757 在等待，`DECISION.json` 与 `plan_W2B.txt` 都不存在；K 有 %(k)s 行完成记录，K 到 pin check 六个阶段都还没有回执。本机只读监视在运行（`S04_WATCHER_STATE_OUTPUT.txt`）。

## 破坏性命令扫描（纪律 v2 第 12 条）

范围：%(w0)s 至 %(w1)s（UTC）的 %(n)s 次工具调用，起点是上次交付所附扫描的终点；另扫命令点名的脚本与所调包装器的内容。不含本次扫描之后生成本记录与收尾读取的调用。

- shell 命令里的 `rm`、`mv`、覆盖写、`kill`：0 处。
- 脚本内容里的命中：拒绝规则与说明文字、`run_check.sh` 的不覆盖重定向、SSH 调用日志的追加与每次调用新目录里的写入。
- 对已交付文件与核对脚本：重算 %(compared)s 个登记摘要，0 个不同。未登记在这些清单里的文件没有比。

原样输出（`COMMAND_SCAN_S04_OUTPUT.txt`）：

````text
%(scan)s
````
''' % v
out = R / 'STATUS_W2_SUPPLEMENT_04.md'
with open(out, 'xb') as f:
    f.write(body.encode('utf-8'))
files = [out, note] + sorted(p for p in (W / 'supp04').iterdir() if p.is_file())
files += [R / n for n in ('S04_PROMPT_CHECK_OUTPUT.txt', 'S04_LOG_NOTE_CHECK_OUTPUT.txt', 'S04_STATE_OUTPUT.txt',
                          'S04_WATCHER_STATE_OUTPUT.txt', 'COMMAND_SCAN_S04_OUTPUT.txt')]
lst = R / 'SHA256SUMS_CL308_W2_SUPPLEMENT_04.txt'
with open(lst, 'xb') as f:
    f.write(''.join('%s  %s\n' % (sha(p), p.relative_to(W).as_posix()) for p in files).encode('utf-8'))
print('written STATUS_W2_SUPPLEMENT_04.md', sha(out))
print('written SHA256SUMS_CL308_W2_SUPPLEMENT_04.txt', sha(lst), 'files', len(files))
for p in files:
    print('listed', p.relative_to(W).as_posix())
