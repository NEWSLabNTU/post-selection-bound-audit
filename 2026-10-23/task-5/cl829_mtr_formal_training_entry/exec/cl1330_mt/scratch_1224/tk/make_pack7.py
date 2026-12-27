import sys
from pathlib import Path
s = Path(sys.argv[1]); a = (s / 'pack_r5.py').read_text('utf-8'); b = (s / 'pack_r6.py').read_text('utf-8')
i, j = a.index("files = sorted("), a.index("b = io.BytesIO()")
k, l = b.index("files = sorted("), b.index("b = io.BytesIO()")
t = b[:k] + a[i:j] + b[l:]
d = t.index('"""'); e = t.index('"""', d + 3) + 3
t = t[:d] + '''"""As pack_r5.py (what is packed) and pack_r6.py (place and start in one script), both kept.
Usage: pack_r7.py <whole folder path on 241> <GB that have to be free there> <file with the start part> <output script>"""''' + t[e:]
for x, y in [("name, start, out = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])", "name, room, start, out = sys.argv[1], int(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])"),
             ('[ "$free" -ge 200 ]', '[ "$free" -ge %d ]'), ("''' % (name, text,", "''' % (name, room, text,")]:
    assert t.count(x) == 1, x
    t = t.replace(x, y)
(s / 'pack_r7.py').write_text(t, 'utf-8', newline='\n')
