from pathlib import Path
p = Path(__file__).with_name('body40.py')
t = p.read_text('utf-8')
mark = "assert '39' not in"
assert t.count(mark) == 1 and '是估算' not in t
t = t.replace(mark, "sub('这时内存多用约 220 MB。', '这时内存约多用 220 MB，是估算，没有实测。')\n" + mark)
p.write_text(t, 'utf-8', newline='\n')
