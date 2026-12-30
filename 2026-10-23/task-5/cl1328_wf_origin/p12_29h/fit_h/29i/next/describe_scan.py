"""Print unchanged administrative records for the scanner's first hit. No assertions."""
from pathlib import Path
import json
D=Path(__file__).resolve().parent
R=D/'records'
with (R/'diagnose_scan.txt').open('x',encoding='utf8',newline='\n') as o:
    for f in ('outer_audit_next.txt','audit_next.txt'):
        for n,l in enumerate((R/f).read_text(encoding='utf8').splitlines(),1):
            if f.startswith('outer') or any(s in l for s in ('HOLD','local script calls','no live call','comparison rows')):
                print(f,n,l,file=o)
    for f,keys in [('audit_next.py',('deny=','for name,(body','Python calls','a.attr in deny','subprocess')),
                   ('accept_owner.py',('def supervisor','subprocess.Popen','stdin=','if __name__','supervisor(prepared','virtual_worker(prepared')),
                   ('accept_c4513.py',('s.supervise(','if __name__','synthetic_driver()'))]:
        for n,l in enumerate((D/f).read_text(encoding='utf8').splitlines(),1):
            if any(s in l for s in keys):print(f,n,l,file=o)
    for p in range(1,5):
        for row in json.loads((R/('calls%d.json'%p)).read_text(encoding='utf8'))['calls']:
            if 'python ' in row['cmd'] or 'accept_owner.py' in row['cmd']:
                print(row['n'],row['cmd'],file=o)
