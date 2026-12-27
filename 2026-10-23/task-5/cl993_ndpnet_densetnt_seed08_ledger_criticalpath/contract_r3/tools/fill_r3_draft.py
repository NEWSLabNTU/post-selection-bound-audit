"""Fill the contract r3 draft template with verbatim r2 lines, scripted edits and the r2 claims rows it uses.

Usage: python -B fill_r3_draft.py <template.md> <r2.md> <out.md>
  <<R2 N>>                 -> r2 line N verbatim
  <<EDIT N>> / OLD: x / NEW: y ... / <<ENDEDIT>>
                           -> r2 line N with each OLD replaced by NEW (each OLD must occur exactly once in the line)
  <<R2CLAIMS>>             -> the r2 claims rows for every tag used in the output that the template's own claims do not define
Refuses to write if the output exists already (delivered files are never rewritten).
"""
import hashlib
import os
import re
import sys

tpl_path, r2_path, out_path = sys.argv[1:4]
if os.path.exists(out_path):
    sys.exit(f'refuse: {out_path} exists')
r2_raw = open(r2_path, 'rb').read()
r2 = r2_raw.decode('utf-8').split('\n')
tpl = open(tpl_path, encoding='utf-8').read().split('\n')
out, i, edits = [], 0, 0
while i < len(tpl):
    line = tpl[i]
    m = re.fullmatch(r'<<R2 (\d+)>>', line)
    e = re.fullmatch(r'<<EDIT (\d+)>>', line)
    if m:
        out.append(r2[int(m.group(1)) - 1])
    elif e:
        new = r2[int(e.group(1)) - 1]
        i += 1
        while tpl[i] != '<<ENDEDIT>>':
            assert tpl[i].startswith('OLD: ') and tpl[i + 1].startswith('NEW: '), (i, tpl[i])
            old, rep = tpl[i][5:], tpl[i + 1][5:]
            n = new.count(old)
            if n != 1:
                sys.exit(f'refuse: OLD occurs {n} times in r2 line {e.group(1)}: {old[:80]}')
            new = new.replace(old, rep)
            edits += 1
            i += 2
        out.append(new)
    else:
        out.append(line)
    i += 1
text = '\n'.join(out)
own = set(re.findall(r'^([CN]\d+) \|', text.split('```claims', 1)[1], re.M)) if '```claims' in text else set()
used = set(re.findall(r'\[([CN]\d+)\]', text))
r2_rows = {}
for l in r2:
    mm = re.match(r'^([CN]\d+) \|', l)
    if mm:
        r2_rows[mm.group(1)] = l
need = sorted(used - own, key=lambda t: (t[0], int(t[1:])))
missing = [t for t in need if t not in r2_rows]
if missing:
    sys.exit(f'refuse: tags with no claim in the template or r2: {missing}')
text = text.replace('<<R2CLAIMS>>', '\n'.join(r2_rows[t] for t in need))
here = os.path.dirname(os.path.abspath(__file__))
for key, name in (('{{SHA_R3_COUNTS}}', 'r3_counts.py'), ('{{SHA_FILL}}', 'fill_r3_draft.py')):
    text = text.replace(key, hashlib.sha256(open(os.path.join(here, name), 'rb').read()).hexdigest())
assert '<<' not in text and '{{SHA' not in text, 'unfilled placeholder'
open(out_path, 'w', encoding='utf-8', newline='\n').write(text)
print(f'r2 sha256 {hashlib.sha256(r2_raw).hexdigest()}')
print(f'edits applied {edits}; r2 claims rows copied {len(need)}: {" ".join(need)}')
print(f'out sha256 {hashlib.sha256(text.encode("utf-8")).hexdigest()}')
