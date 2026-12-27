# Corrections to the draft generator make_B.py -> make_B2.py; every replacement must hit exactly the stated number of times.
from pathlib import Path
here = Path(__file__).resolve().parent
t = (here / 'make_B.py').read_text(encoding='utf-8')
for old, new, n in [
    ("（见 B-14）", "（见 B-13）", 1),
    ("模型输入（B-20）", "模型输入（B-31）", 1),
    ("已看过（B-21）", "已看过（B-32）", 1),
    ("同 B-29", "同 B-28", 2),
    ("（几小时）", "", 1),
    ("有效标志只许 0、1 是程序自设，labels41.py:11 之外没有另写", "有效标志只许 0、1 是程序自设，没有说明行", 1),
    ("但要开场景文件；做输入时同一个补帧函数处理过同一批场景", "但要开场景文件", 1),
    ("（查过全部程序文件）", "（全部程序文件里查过名字）", 1),
    ("开标签后读的是同一摘要的字节'", "开标签后读的是同一摘要的字节。本区五个程序文件与 12-24 程序清单钉的摘要相同'", 1),
    ("OUT.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + '\\n', encoding='utf-8')",
     "blob = json.dumps(rows, ensure_ascii=False, indent=1) + '\\n'\n"
     "for short, path in (('EVID:', EVID + ':'), ('WALK:', 'WALK_MTR_WOMD_FIRST_READ_20261224.md:'), ('LOCK:', 'SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md:')):\n"
     "    blob = blob.replace(short, path)\n"
     "OUT.write_text(blob, encoding='utf-8')", 1),
]:
    assert t.count(old) == n, (old, t.count(old))
    t = t.replace(old, new)
(here / 'make_B2.py').write_text(t, encoding='utf-8')
print('make_B2.py written')
