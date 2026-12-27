from pathlib import Path
p = Path('total_1225/DRAFT_REPORT.md'); s = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
for a, b in (('我 16:33 的走查', '我 12 月 25 日 16:33 的走查'), ('18:26，我的一个脚本', '12 月 25 日 18:26，我的一个脚本'), ('21:36 量硬盘时落的', '12 月 25 日 21:36 量硬盘时落的')):
    assert s.count(a) == 1, a; s = s.replace(a, b)
p.write_bytes(s.encode('utf-8'))
