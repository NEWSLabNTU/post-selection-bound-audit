"""Joins body40.md, the review sentence and the cited claim lines into the draft delivery. Line numbers and digests of the
programs are taken from the files here. Refuses a tag without a claim and a claim without a tag.
Usage: assemble40.py <file with the review sentence> <new draft>   or   assemble40.py table  (prints the filled text only)"""
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
K = HERE.parents[3] / 'cl1329_keyan11/da29/r2/collect_01/fit29'
text = (HERE / 'body40.md').read_text('utf-8')


def line(m):
    name, _, what = m[1].partition('|')
    f = K / name[2:] if name.startswith('K/') else HERE / name
    at = [i for i, x in enumerate(f.read_text('utf-8').splitlines(), 1) if what in x]
    assert len(at) == 1, (name, what, at)
    return '`%s` %d' % ('fit29/' + name[2:] if name.startswith('K/') else name.split('/')[-1], at[0])


text = re.sub(r'\{\{L:(.*?)\}\}(?=[、；。|）]|$| )', line, text, flags=re.M)
text = re.sub(r'\{\{PATH:(.*?)\}\}', lambda m: str(HERE / m[1]), text)
text = re.sub(r'\{\{SHA:(.*?)\}\}', lambda m: hashlib.sha256((HERE / m[1]).read_bytes()).hexdigest(), text)
assert '{{L:' not in text, re.findall(r'\{\{L:.{60}', text)
if sys.argv[1] == 'table':
    print(text)
    sys.exit()
assert text.count('{{REVIEW}}') == 1
text = text.replace('{{REVIEW}}', Path(sys.argv[1]).read_text('utf-8').strip())
have = {l.split(' | ')[0]: l for l in (HERE / 'records/claims40.txt').read_text('utf-8').splitlines() if re.match(r'C\d+ \| ', l)}
have.update({l.split(' | ')[0]: l for l in (HERE / 'claims40_extra.txt').read_text('utf-8').splitlines() if l})
cited = set(re.findall(r'\[([CN]\d+)\]', text))
assert cited <= set(have), sorted(cited - set(have))
print('not cited, left out:', sorted(set(have) - cited))
out = text.rstrip('\n') + '\n\n```claims\n' + '\n'.join(have[k] for k in sorted(cited)) + '\n```\n'
with open(sys.argv[2], 'xb') as f:
    f.write(out.encode('utf-8'))
print(len(cited), 'claims')
