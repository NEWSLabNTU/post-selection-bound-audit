"""Offline source indexing only."""
import ast,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
def make(target,files):
    with (D/target).open('xb') as f:
        for n in sorted(files):
            b=(D/n).read_bytes()
            if n.endswith('.py'):ast.parse(b,filename=n)
            f.write((hashlib.sha256(b).hexdigest()+'  '+n+'\n').encode())
    print(target,len(files),hashlib.sha256((D/target).read_bytes()).hexdigest())
make('PACKAGE.sha256',('AFTER06.tsv BINDINGS.tsv env.sha256 construct.py downstream.py metrics.py receipt.py evidence.py pair139.py placement.py control.py worker.py site139.py caller.py launch.sh collect.py reconcile.py OWNER_139_CL1311.txt REQUEST_139_CL1311.md CLAIMS_REQUEST_139_CL1311.txt').split())
make('CHAIN.sha256',['PACKAGE.sha256','release.py','index.py'])
