from pathlib import Path
p=Path(__file__).parent
s=(p/'records'/'endpoints.txt').read_bytes()
a=s.index(b'3x10')
print(repr(s[a:a+280]))
print(repr(s[-440:]))
print((p/'speed_figure.py').read_text(encoding="utf8").splitlines()[16])