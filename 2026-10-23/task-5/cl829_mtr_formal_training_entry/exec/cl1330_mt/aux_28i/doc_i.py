"""Local Tier 1 document gate wrapper. Never issues work."""
from pathlib import Path
import os,subprocess,sys
from hashlib import sha256
from start_i import root,base,eq,ref,bind
me,name,draft=sys.argv[1:]
doc=base/name
gate=root/ref[9][0]
receipt=base/("CLAIMS_"+doc.stem+".txt")
def selfcheck(t):
    eq("wrapper "+t,sha256(Path(__file__).read_bytes()).hexdigest(),me)
    bind(gate,ref[9][1])
selfcheck("before")
eq("draft in scope",doc.parent==base and doc.suffix==".md",True)
bind(doc,draft)
eq("new receipt",receipt.exists(),False)
r=subprocess.run([sys.executable,"-B",str(gate),str(doc),"--t5",str(root),"--expect-sha",draft],
                 cwd=root,env={**os.environ,"PYTHONIOENCODING":"utf-8"},
                 stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
sys.stdout.buffer.write(r.stdout)
sys.stdout.flush()
selfcheck("after")
print("issued",doc.name,sha256(doc.read_bytes()).hexdigest(),flush=True)
if receipt.is_file():
    print("receipt",receipt.name,sha256(receipt.read_bytes()).hexdigest(),flush=True)
eq("gate exit",r.returncode,0)
lines=receipt.read_text(encoding="utf-8-sig").splitlines()
eq("last",lines[-1],"RESULT: PASS")
eq("bound",[l for l in lines if l.startswith("draft sha256 after fill:")],
   ["draft sha256 after fill: "+sha256(doc.read_bytes()).hexdigest()])
