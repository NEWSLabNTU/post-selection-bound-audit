"""Joins body41.md and the cited claims into the draft delivery. Line numbers and digests are taken from the files here.
{{L:file|text}} = the line of that file that holds the text; {{SHA:file}}, {{PATH:file}}. claims41.tsv: tag, sha|exec|line|nocode, file, text of the line.
Usage: assemble41.py <new draft>"""
import hashlib
import re
import sys
from pathlib import Path

Q = Path(__file__).resolve().parent
T5 = Q.parents[3]
where = lambda name: Q / name[2:] if name.startswith('Q:') else T5 / name


def at(f, what, last=False):
    n = [i for i, x in enumerate(f.read_text('utf-8').splitlines(), 1) if what in x]
    assert n and (last or len(n) == 1), (f.name, what, n)
    return n[-1]


text = (Q / 'body41.md').read_text('utf-8')
text = re.sub(r'\{\{L:([^|{}]*)\|((?:[^}]|\}(?!\}))*)\}\}', lambda m: '`%s` %d' % (m[1].split('/')[-1], at(Q / m[1], m[2])), text)
text = re.sub(r'\{\{PATH:(.*?)\}\}', lambda m: str(Q / m[1]), text)
text = re.sub(r'\{\{SHA:(.*?)\}\}', lambda m: hashlib.sha256((Q / m[1]).read_bytes()).hexdigest(), text)
assert set(re.findall(r'\{\{.*?\}\}', text)) <= {'{{NOW}}'}, re.findall(r'\{\{.*?\}\}', text)
have = {}
for row in (Q / 'claims41.tsv').read_text('utf-8').splitlines():
    tag, kind, *more = row.split('\t')
    assert tag not in have
    if kind == 'nocode':
        have[tag] = ' | '.join((tag, kind, *more))
        continue
    f = where(more[0])
    path = 'T5\\' + str(f.relative_to(T5)).replace('/', '\\')
    if kind == 'line':
        have[tag] = ' | '.join((tag, kind, path, str(at(f, more[1], True)), 'contains "%s"' % more[1].replace('|', '\\|')))
    else:
        have[tag] = ' | '.join((tag, kind, path, hashlib.sha256(f.read_bytes()).hexdigest()))
cited = set(re.findall(r'\[([CN]\d+)\]', text))
assert cited <= set(have), sorted(cited - set(have))
print('not cited, left out:', sorted(set(have) - cited))
with open(sys.argv[1], 'xb') as f:
    f.write((text.rstrip('\n') + '\n\n```claims\n' + '\n'.join(have[k] for k in sorted(cited)) + '\n```\n').encode('utf-8'))
print(len(cited), 'claims')
