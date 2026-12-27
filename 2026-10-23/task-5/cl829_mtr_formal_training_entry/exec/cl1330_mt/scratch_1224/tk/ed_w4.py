from pathlib import Path
p = Path('scratch_1224/tk/watch_r3.py'); t = p.read_text('utf-8')
a, b = "名字只写进 `differs` {{L seed41.py | def weighs(}}。这一种我的会话一个字也不回，'", "名字只写进 `differs` {{L seed41.py | def weighs(}}。停在这里时，我的会话一个字也不回，'"
assert t.count(a) == 1
t = t.replace(a, b)
a, b = "    ('- `watch` 文件夹：`look41.py` 和 `answer41.py`。',", "    ('解除科学锁的文件、首读批示；', '解除科学锁的文件、更正件、首读批示；'),\n    ('- `watch` 文件夹：`look41.py` 和 `answer41.py`。',"
assert t.count(a) == 1
p.write_text(t.replace(a, b), 'utf-8', newline='\n')
