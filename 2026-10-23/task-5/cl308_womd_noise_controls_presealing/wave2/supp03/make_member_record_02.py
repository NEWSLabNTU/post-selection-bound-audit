"""Second version of make_member_record.py, which is kept unchanged and was never run.

Why (written before this runs): the first version took the number of in-place edits from the scanner's count
1:OVERWRITE.  The final scan counts 4; the fourth is the text 'no sed -i' inside an appended memory line, not a command.
What changes: three pieces of report text only -
  a. the number is the count of matched lines that begin with the command `sed -i`, and the text match is named;
  b. the generator's name;
  c. the list of calls that the final scan does not cover.
What is compared: the same 10 comparisons, untouched.  Each replacement must apply exactly once.
"""
import pathlib
import sys

src = pathlib.Path(__file__).resolve().with_name('make_member_record.py').read_text(encoding='utf-8')
changes = [
    ("sed=cnt.get('1:OVERWRITE', 0)", "sed=len(re.findall(r'^\\S+ OVERWRITE\\S* \\| sed -i', scan, re.M))"),
    ("此后不再这样写。", "此后不再这样写。扫描另命中 1 处同类文字：16:52:01 追加的记忆索引里写着“no sed -i”，不是命令。"),
    ("由 `wave2/supp03/make_member_record.py` 读出",
     "由 `wave2/supp03/make_member_record_02.py` 读出（它原样载入未运行过的第一版，只改三处报告文字，理由写在脚本开头）"),
    ("即本记录生成脚本的运行与收尾读取", "即第二版生成脚本的写入与运行、收尾读取"),
]
for old, new in changes:
    if src.count(old) != 1:
        print('STOP: replacement does not apply exactly once:', old)
        sys.exit(1)
    src = src.replace(old, new)
exec(compile(src, 'make_member_record.py (as amended by _02)', 'exec'), {'__name__': '__main__', '__file__': __file__})
