"""Joins body35.md, the review sentence and the cited claim lines into the draft delivery. Refuses a tag without a
claim and a claim without a tag. Usage: assemble35.py <file with the review sentence> <new draft>"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
body = (HERE / 'body35.md').read_text('utf-8')
assert body.count('{{REVIEW}}') == 1
body = body.replace('{{REVIEW}}', Path(sys.argv[1]).read_text('utf-8').strip())
lines = {l.split(' | ')[0]: l for l in (HERE / 'records/claims35.txt').read_text('utf-8').splitlines() if re.match(r'C\d+ \| ', l)}
lines.update({l.split(' | ')[0]: l for l in (HERE / 'claims35_extra.txt').read_text('utf-8').splitlines() if l})
cited = set(re.findall(r'\[([CN]\d+)\]', body))
assert cited <= set(lines), sorted(cited - set(lines))
print('not cited, left out:', sorted(set(lines) - cited))
out = body.rstrip('\n') + '\n\n```claims\n' + '\n'.join(lines[k] for k in sorted(cited)) + '\n```\n'
with open(sys.argv[2], 'xb') as f:
    f.write(out.encode('utf-8'))
print(len(cited), 'claims')
