from pathlib import Path
import sys
p=Path(sys.argv[1])/'rehearsal/labels_try42.py'; t=p.read_text('utf-8')
a="import labels41 as L\nimport ledger41\n"; assert t.count(a)==1
b="sys.path.insert(0, str(HERE.parent / 'code'))\n"; assert t.count(b)==1
t=t.replace(b,"sys.path[:0] = [str(HERE.parent / 'code'), str(HERE.parent / 'watch')]\n").replace(a,"import labels41 as L\nimport ledger41\nimport look41\n")
p.write_text(t,'utf-8',newline='\n')
