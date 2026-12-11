"""CL436 supplement 12 after note 02 r2 (60a5cb6e...): where each proposed step runs, written into the three drafts.

Why: section A of the note. New files; the previous drafts stay. No compared item and no criterion changes.
"""
import difflib
import pathlib
import sys

SRC = pathlib.Path(__file__).resolve().parent.parent / 'src'


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


def sub(text, old, new):
    need(text.count(old) == 1, 'anchor %r' % old[:60])
    return text.replace(old, new)


d0 = (SRC / 'DESIGN_T1D_REAL_PROVIDER_DRIVER.md').read_text(encoding='utf-8')
d = sub(d0, '## 3 读哪些文件', '''### 2.5 在哪里跑（核对纪律适用说明 02 第 2 版 A 节）

A2 要求“会启动替身进程、或要改动状态的演练”留在本机隔离环境。这个演练两条都占，但它在本机做不了：本机是 Windows，而读取器的环境边界只接受 Linux（`womdr/environment.py:57-58`）；训练侧文件、绑定的 UniTraj 与 ScenarioNet 环境也只在 241。

- **甲（建议）：** 请你给一次点名的例外，在 241 上跑。启动前按 A1 做一次一次性只读的进程表读取并保存；演练各进程的命令行只含本演练自己的路径与模块名；同账号其它任务的守护按什么模式计数，需要它们的负责会话或你确认一次（我没有读它们的脚本）。
- **乙：** 在本机另建 Linux 隔离环境，并复制 200 个训练场景与原生代码。环境不是正式环境，演练的意义减半，而且要另批复制。

## 3 读哪些文件''')
d = sub(d, '- 脚本写好、在合成数据上跑通并报 SHA 之后，再批准一次运行。',
        '- 第 2.5 节在哪里跑；\n- 脚本写好、在合成数据上跑通并报 SHA 之后，再批准一次运行。')

u0 = (SRC / 'PLAN_UNIT_CHECK.md').read_text(encoding='utf-8')
u = sub(u0, '## 4 运行前在合成数据上跑通\n', '''## 4 在哪里跑；运行前在合成数据上跑通

按核对纪律适用说明 02 第 2 版 A1，两次都在 241 上作只读探测：`python -B`，单个进程，不起子进程；合成数据只在内存里；不在服务器上写任何文件，结果只走标准输出，由本机 SSH 记录保存。首条命令 `nvidia-smi`。
''')

s0 = (SRC / 'PLAN_SOURCE_IDENTITY_r2.md').read_text(encoding='utf-8')
s = sub(s0, '合起来：路径同一', '''**在哪里跑（核对纪律适用说明 02 第 2 版 A1）。** S1、S2、S4 在 241 上作一次性只读探测：不写任何文件，不留进程，结果只走标准输出，由本机 SSH 记录保存。S3 也不写文件，但它读评估侧字节，仍须单独批准。脚本先在本机用造出来的目录树跑通；结论依赖的外部行为（`stat` 给出的纳秒精度、`ctime` 的语义）按 A3 另在 241 上对本任务自己目录里的文件只读确认一次。

合起来：路径同一''')

out = [(SRC / 'DESIGN_T1D_REAL_PROVIDER_DRIVER_r2.md', d0, d), (SRC / 'PLAN_UNIT_CHECK_r2.md', u0, u),
       (SRC / 'PLAN_SOURCE_IDENTITY_r3.md', s0, s)]
need(not any(t.exists() for t, _, _ in out), 'output exists')
for path, old, new in out:
    with open(str(path), 'x', encoding='utf-8', newline='\n') as f:
        f.write(new)
    sys.stdout.writelines(difflib.unified_diff(old.splitlines(True), new.splitlines(True), path.name, path.name, n=0))
