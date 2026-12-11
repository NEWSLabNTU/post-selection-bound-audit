#!/usr/bin/env python3
"""CL447: report body v2 from v1 (kept, never delivered): the batches behind the time range are named exactly, the risk in
section 4 now cites the driver lines read for it, and the scan's listed hits are explained.  argv: <v1> <v2 out>"""
import sys

sys.dont_write_bytecode = True
src, dst = sys.argv[1:3]
s = open(src, encoding='utf-8').read()


def put(old, new):
    global s
    if s.count(old) != 1:
        sys.exit('not exactly once: ' + old[:50])
    s = s.replace(old, new)


put('按 0013–0016 的实际节奏（每批 3.5–4.6 小时，两路）', '按 0013、0014、0016 的实测（每批 3.5–4.6 小时，两路）')
put('- **主要风险：** 放行时 0019 尚未 PASS。若 write_accept 实际没过，要到回执核对（R2）才会由我再确认一次；在那之前依靠驱动未改的规则与上面的 (b)。\n',
    '- **主要风险：** 放行时 0019 尚未 PASS，而状态脚本不印 write_accept 这一步。(b) 用来代替它：按驱动代码，write_accept 不通过就报错，不会开始 EXPECT（下面的原文，取自本机那份 v3g）。PASS 之后再用回执核对 R2 确认一次。\n\n'
    '```python\n{{file:records/watch_0016/driver_write_accept_evidence.txt}}\n```\n\n')
put('本轮两份 `.rc` 用 `tee` 写入本轮新建的空目录，是新文件。',
    '本轮两份 `.rc` 用 `tee` 写入本轮新建的目录，是新文件。\n'
    '- 逐类说明：REMOVE 是补充 14 的旧生成器文本，没有运行；APPEND 是会话记忆与一份旧脚本的文本；'
    'REDIRECT 9 处都在已写 `set -C` 的命令里，其中一处是 `[[ a > b ]]` 的字符串比较；'
    'NO_RESULT 两处，一处是扫描自身正在运行的那次调用，另一处是那次调用打印了扫描脚本的源码，含有它要找的字样；'
    '“本机不存在”的 `watch_v3g_v8.sh` 是第 4 节提议里的名字，没有创建。')
with open(dst, 'x', encoding='utf-8', newline='\n') as f:
    f.write(s)
print('WRITTEN', dst)
