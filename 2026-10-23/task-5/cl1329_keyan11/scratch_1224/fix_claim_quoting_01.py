"""Own tool (research 11, 2026-12-24): normalise the claims blocks of my four undelivered drafts for commit_gate.py.

commit_gate.py takes the text of `contains "..."` literally (no unescaping of \") and splits fields on every
unescaped |.  So inside each claims line: \" becomes ", a | inside the contains text becomes \|, and the claim
kind `ruling` (which carries extra checks I have not read) becomes `line`.  Prose outside the claims block is
not touched.  Prints, per file, how many lines changed.  Usage: python fix_claim_quoting_01.py FILE [FILE ...]
"""
import re
import sys
from pathlib import Path

def fix_line(line):
    if ' | contains "' not in line:
        return line
    head, tail = line.split(' | contains "', 1)
    head = re.sub(r'^(C\d+) \| ruling \|', r'\1 | line |', head)
    tail = tail.replace('\\"', '"')
    tail = re.sub(r'(?<!\\)\|', r'\\|', tail)
    return head + ' | contains "' + tail

for name in sys.argv[1:]:
    p = Path(name)
    text = p.read_text(encoding='utf-8')
    start = text.rindex('```claims\n') + len('```claims\n')
    end = text.index('```', start)
    lines = text[start:end].split('\n')
    new = [fix_line(l) for l in lines]
    changed = sum(a != b for a, b in zip(lines, new))
    with open(p, 'w', encoding='utf-8', newline='\n') as f:      # Python 3.9: write_text has no newline argument
        f.write(text[:start] + '\n'.join(new) + text[end:])
    print(p.name, 'changed', changed)
