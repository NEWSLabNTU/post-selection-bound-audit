"""Builds the walk and the evidence list from a text with marks. A mark is looked up in the named file, so no line number and no digest is typed.
  {{L <file of code/> | <text>}}       becomes  file.py:123 [Cnn], with a claim on that line
  {{E <path below T5 or R> | <text>}}  becomes  [Cnn], the same without the place in the sentence
  {{S <path>}}                         becomes  [Cnn], a claim on the digest of the file
  {{N <words>}}                        becomes  [Nnn]
The text must stand in exactly one line of the file; if it stands in several, ' ## k' behind it names the k-th. Usage: make_walk42.py <text> <new file>"""
import re
import sys
from hashlib import sha256
from pathlib import Path

R = Path(__file__).resolve().parent
T5 = R.parents[3]
text, new = Path(sys.argv[1]).read_text('utf-8'), Path(sys.argv[2])
rows, seen, wrong, lines = [], {}, [], {}


def place(name):
    for p in (R / 'code' / name, R / name, R.parent / name, T5 / name):
        if p.is_file():
            return p
    wrong.append('no file ' + name)


def tag(kind, key, row):
    if key not in seen:
        seen[key] = '%s%02d' % (kind, 1 + sum(v[0] == kind for v in seen.values()))
        rows.append((seen[key], row))
    return '[' + seen[key] + ']'


def mark(m):
    kind, rest = m[1], m[2].strip()
    if kind == 'N':
        return tag('N', ('N', rest), 'nocode | ' + rest)
    name, _, want = rest.partition(' | ')
    p = place(name.strip())
    if not p:
        return '[?]'
    at = 'T5\\' + str(p.relative_to(T5)).replace('/', '\\')
    if kind == 'S':
        return tag('C', ('S', p), 'sha | %s | %s' % (at, sha256(p.read_bytes()).hexdigest()))
    want, _, k = want.partition(' ## ')
    if p not in lines:
        lines[p] = p.read_bytes().decode('utf-8', 'replace').replace('\r\n', '\n').split('\n')
    hits = [i for i, x in enumerate(lines[p], 1) if want in x]
    if not hits or len(hits) > 1 and not k or k and int(k) > len(hits):
        wrong.append('%d lines with %r in %s: %s' % (len(hits), want, name, hits[:9]))
        return '[?]'
    i = hits[int(k or 1) - 1]
    t = tag('C', (p, i, want), 'line | %s | %d | contains "%s"' % (at, i, want.replace('|', '\\|')))
    return '%s:%d %s' % (p.name, i, t) if kind == 'L' else t


body = re.sub(r'\{\{([LESN]) (.+?)\}\}', mark, text.rstrip('\n'))
left = [x for x in re.findall(r'\{\{.*?\}\}', body) if x != '{{NOW}}']
for x in wrong + ['open mark ' + x for x in left]:
    print('WRONG', x)
if wrong or left:
    sys.exit(1)
rows.sort(key=lambda r: (r[0][0], int(r[0][1:])))
with open(new, 'x', encoding='utf-8', newline='\n') as f:
    f.write(body + '\n\n```claims\n' + '\n'.join('%s | %s' % r for r in rows) + '\n```\n')
print('claims', len(rows), new, sha256(new.read_bytes()).hexdigest())
