"""Print the claims lines of a gated document for every [Cnn]/[Nnn] tag used in a line range of its body.
usage: python -I -B -X utf8 extract_r3_claims.py DOC FIRST_LINE LAST_LINE
Writes nothing; reads DOC. Prints the tags found (sorted), then each matching claims line verbatim, then MISSING if a tag has no claims line."""
import re, sys

doc, first, last = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
lines = open(doc, encoding='utf-8').read().split('\n')
body = lines[first - 1:last]
tags = set(re.findall(r'\[([CN]\d+)\]', '\n'.join(body)))
claims = {}
inside = False
for row in lines:
    if row.startswith('```claims'):
        inside = True
        continue
    if inside and row.startswith('```'):
        break
    if inside:
        m = re.match(r'([CN]\d+) \|', row)
        if m:
            claims[m.group(1)] = row
key = lambda t: (t[0], int(t[1:]))
print('TAGS', len(tags), ' '.join(sorted(tags, key=key)))
for t in sorted(tags, key=key):
    print(claims.get(t, 'MISSING ' + t))
