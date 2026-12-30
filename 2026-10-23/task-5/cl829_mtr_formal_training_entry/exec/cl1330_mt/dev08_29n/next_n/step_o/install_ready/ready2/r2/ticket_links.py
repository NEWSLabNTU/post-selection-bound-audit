from pathlib import Path
from hashlib import sha256
import sys, os, subprocess
here=Path(__file__).resolve().parent
gate=Path(r"cl958_reviewer_tools_v6\r3\gate_all.py").resolve()
def check(tag,got,want):
    print(tag,'observed=',got,'expected=',want,flush=True)
    if got!=want:raise SystemExit(1)
def digest(p):
    return sha256(p.read_bytes()).hexdigest()
_,own,name,version=sys.argv
doc=here/name
receipt=here/('CLAIMS_'+doc.stem+'.txt')
check('self',digest(Path(__file__)),own)
check('gate',digest(gate),'9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6')
check('local',doc.parent==here and doc.suffix=='.md',True)
check('new receipt',receipt.exists(),False)
check('draft',digest(doc),version)
p=subprocess.run([sys.executable,'-B',str(gate),str(doc),'--t5',str(Path.cwd()),'--expect-sha',version],
                 env=dict(os.environ,PYTHONIOENCODING='utf-8'),stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
sys.stdout.buffer.write(p.stdout)
sys.stdout.flush()
print('document',name,digest(doc))
if receipt.is_file():print('receipt',receipt.name,digest(receipt))
check('gate exit',p.returncode,0)
lines=receipt.read_text('utf-8-sig').splitlines()
check('last',lines[-1],'RESULT: PASS')
check('filled',[l for l in lines if l.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+digest(doc)])
check('gate',digest(gate),'9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6')
check('self',digest(Path(__file__)),own)
