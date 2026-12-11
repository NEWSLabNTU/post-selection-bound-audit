"""Derive a separately named wrapper for explicitly authorized process policy."""
from pathlib import Path
import hashlib
C=Path(__file__).resolve().parent
s=(C/'retry_inspect_live_02.py').read_text(encoding='utf-8')
s=s.replace("R=C/'records/inspect_live_02'","R=C/'records/inspect_live_03'")
s=s.replace("save(label+'.before.json',dict(argv=argv,at=", "if label=='desktop':argv=argv[:1]+['-ExecutionPolicy','RemoteSigned']+argv[1:]\n save(label+'.before.json',dict(argv=argv,at=")
p=C/'retry_inspect_live_03.py'
with p.open('x',encoding='utf-8') as f:f.write(s)
compile(p.read_bytes(),str(p),'exec')
print(str(p)+' SHA256 '+hashlib.sha256(p.read_bytes()).hexdigest())
