"""Puts the parts into the body of the delivery."""
from pathlib import Path
h = Path(__file__).resolve().parent
s = (h / 'delivery_body.md').read_text('utf-8')
for k in ('changed', 'rule', 'signed', 'watch'):
    m = '@@%s@@' % k.upper()
    assert s.count(m) == 1, m
    s = s.replace(m, (h / ('part_%s.md' % k)).read_text('utf-8').strip())
(h / 'body_joined.md').write_text(s, 'utf-8', newline='\n')
print(len(s))
