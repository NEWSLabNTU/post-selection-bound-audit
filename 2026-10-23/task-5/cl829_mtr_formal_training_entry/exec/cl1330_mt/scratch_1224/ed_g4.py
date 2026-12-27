from pathlib import Path
s=(Path(__file__).with_name('ed_g3.py')).read_text('utf-8')
i=s.index("edit('make_page42.py',"); head=s[:s.index("edit('DRAFT_DELIVERY_20261224.md',")]
a="""("     '- N6 的投影和门槛是三十帧相加、以米为单位的量，不是毫米；程序用同一个容差比。', '',\\n","     '',\\n"),"""
assert s.count(a)==1
exec(head+s[i:].replace(a,"""(" '- N6 的投影和门槛是三十帧相加、以米为单位的量，不是毫米；程序用同一个容差比。', '',\\n"," '',\\n"),"""))
