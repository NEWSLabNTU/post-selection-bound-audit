import re
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'template.md'; s = p.read_text(encoding='utf-8')
s, n = re.subn(r'\| ([0-9a-f]{12})[0-9a-f]{52} \[C2', r'| \1… [C2', s); assert n == 3
for a, b in [('的 SHA-256（133、NAS 中转、241 三处相同） |', '的 SHA-256 前 12 位（133、NAS 中转、241 三处相同）；64 位全文在文末声明块的同名条目里 |'),
             ('让半截文件在改名之前就核摘要 [N01]。', '让半截文件在改名之前就核摘要；本件第一次过门被拒，三个 64 位摘要没绑声明，改成前 12 位，数值没动，被拒的回执留着 [N01]。')]:
    assert s.count(a) == 1, a; s = s.replace(a, b)
p.write_bytes(s.encode()); print('edited 5')
