"""PC-only evidence gate, receipt created beside the original new draft."""
from pathlib import Path
from hashlib import sha256
import os,sys,subprocess
from intake_r import base,root,bound,eq,verify,ref
me,name,draft=sys.argv[1:]
doc=base/name
gate=root/ref[9][0]
receipt=base/("CLAIMS_"+doc.stem+".txt")
bound(Path(__file__),me)
verify(9)
eq("location",doc.parent==base and doc.suffix==".md",True)
bound(doc,draft)
eq("new receipt",receipt.exists(),False)
proc=subprocess.run([sys.executable,"-B",str(gate),str(doc),"--t5",str(root),"--expect-sha",draft],
                    cwd=root,env={**os.environ,"PYTHONIOENCODING":"utf-8"},
                    stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
sys.stdout.buffer.write(proc.stdout)
sys.stdout.flush()
bound(Path(__file__),me)
verify(9)
print("document",doc.name,sha256(doc.read_bytes()).hexdigest(),flush=True)
if receipt.is_file():
    print("receipt",receipt.name,sha256(receipt.read_bytes()).hexdigest(),flush=True)
eq("gate exit",proc.returncode,0)
lines=receipt.read_text(encoding="utf-8-sig").splitlines()
eq("last",lines[-1],"RESULT: PASS")
eq("digest",[x for x in lines if x.startswith("draft sha256 after fill:")],
   ["draft sha256 after fill: "+sha256(doc.read_bytes()).hexdigest()])
