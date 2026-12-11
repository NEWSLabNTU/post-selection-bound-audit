"""Supersedes make_status_note02.py, which is kept unchanged (note 02 r2 B, supplement 01 item 1).

Why, from diag_status_note02.py's raw output, written before this runs: the saved workflow file is indented JSON with
the audit under 'result'; the generator searched for a compact '{"done"', which is not in it.  Changes, each applying
exactly once: (a) parse it as JSON; (b) list this case in section 6; (c) point at the final scans, since the first scans
ran before this correction.  No disposition, count rule or compared item changes.  The diff is printed before the run.

usage: make_status_note02_02.py WORKFLOW_RESULT
"""
import difflib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parent
old = (S / 'make_status_note02.py').read_text(encoding='utf-8')
new = old
changes = [
    ("""json.JSONDecoder().raw_decode(text[text.index('{"done"'):])[0]""", "json.loads(text)['result']"),
    ("预期值未动，未向服务器发送。\n",
     "预期值未动，未向服务器发送。\n"
     "- 第二例：本记录的生成脚本第一次把工作流结果当紧凑 JSON 解析，rc 1，未写任何文件："
     "{F(R / 'STATUS_NOTE02_MAKE_OUTPUT.txt')}。诊断：{F(R / 'STATUS_NOTE02_MAKE_DIAG_OUTPUT.txt')}。"
     "修正另存 `resume01/make_status_note02_02.py`，diff 与只再跑一次的输出在 `STATUS_NOTE02_MAKE_RERUN_OUTPUT.txt`；"
     "比较与处理一项未动。\n"),
    ("`COMMAND_SCAN_NOTE02_OUTPUT.txt`、`COMMAND_SCAN_NOTE02_BODIES_OUTPUT.txt`",
     "`COMMAND_SCAN_NOTE02_FINAL_OUTPUT.txt`、`COMMAND_SCAN_NOTE02_BODIES_FINAL_OUTPUT.txt`"
     "（不带 FINAL 的两份是修正之前的一轮，同样保留）"),
]
for a, b in changes:
    if new.count(a) != 1:
        print('STOP: change does not apply exactly once:', a[:60])
        sys.exit(1)
    new = new.replace(a, b)
sys.stdout.writelines(difflib.unified_diff(old.splitlines(True), new.splitlines(True),
                                           'make_status_note02.py', 'make_status_note02.py as amended by _02', n=1))
sys.stdout.flush()
exec(compile(new, 'make_status_note02.py (as amended by _02)', 'exec'),
     {'__name__': '__main__', '__file__': str(S / 'make_status_note02.py')})
