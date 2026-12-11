"""CL436 supplement 12: create the ssh-collision stop report at the task root, exclusively; never overwrites."""
import hashlib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parent.parent
OUT = S.parent / 'STOP_REPORT_CL436_SUPPLEMENT_12_SSH_COLLISION.md'
FENCE = '~~~~~~'
NOTE = '''
## 6 破坏性命令扫描怎么读（原文在附二）

范围：主会话与一个只读子代理的记录，2026-11-22 23:30:38（UTC+08:00，上次交付之前）至扫描时；命令里点名、位于 s12 的 check、remote、build、tests 下的脚本正文。扫描之后只有组装本报告、发送与记忆更新。

- 删除、移动、终止进程：命令里 0 处。脚本正文里 3 个 DELETE 命中都是 Python 的 `del caller`（释放栈帧变量）。
- 重定向：本任务的新记录与派生的新脚本文件，另有三处向本会话自己的记忆文件追加。`master33.sh` 的命中是它自己的新标记与输出文件。
- 第 6 项列的三次：前两次是第 1、5 节所述；第三次是命中误报（查本会话记录时，输出里含有回溯原文），命令本身没有失败。
- 已交付或已定稿的 19 个文件重算摘要，差异 0。未比较的：dev32、dev33 的各成员与其它测试脚本。
- 扫描看不到已在运行的轮询与等待脚本内部的发送。
'''
PARTS = [('附一：第一次输出', 'ERR_r16_wrapper_20261123_0036.txt'),
         ('附二：破坏性命令扫描原始输出', 'S22_scan_ssh_collision.txt')]
ONLY_PATH = ('SSH_r16_space_before_rss.txt', 'SSH_r14b_state_before_rss.txt', 'B04_build_r15_r2.txt',
             'T02b_rss_probe_before_run.txt', 'D07_r15_vs_r15b.diff')


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


need(not OUT.exists(), 'output exists')
text = (S / 'src/STOP_BODY_12_SSH_COLLISION.md').read_text(encoding='utf-8').rstrip('\n') + '\n' + NOTE
text += '\n---\n\n## 未内嵌的记录\n\n'
for name in ONLY_PATH:
    text += '- `s12\\records\\%s` `%s`\n' % (name, hashlib.sha256((S / 'records' / name).read_bytes()).hexdigest())
for title, name in PARTS:
    raw = (S / 'records' / name).read_bytes()
    body = raw.decode('utf-8', 'replace').replace('\r\n', '\n').rstrip('\n')
    need(FENCE not in body, 'fence inside ' + name)
    text += '\n## %s（`s12\\records\\%s`，`%s`）\n\n%stext\n%s\n%s\n' % (
        title, name, hashlib.sha256(raw).hexdigest(), FENCE, body, FENCE)
data = text.encode('utf-8')
with open(str(OUT), 'xb') as f:
    f.write(data)
need(OUT.read_bytes() == data, 'written bytes differ')
print(hashlib.sha256(data).hexdigest(), len(data), OUT.name)
