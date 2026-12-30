"""Local review and adjacent receipt. Never replace a previous result."""
from intake_b import bound,checked,eq,paths,receipt,t5,here
from pathlib import Path
from hashlib import sha256
import os,subprocess,sys
me,name,h=sys.argv[1:]
doc=here/name
out=here/('CLAIMS_'+doc.stem+'.txt')
checked(Path(__file__),me)
bound(8)
eq('local md',doc.parent==here and doc.suffix=='.md',True)
checked(doc,h)
eq('new receipt',out.exists(),False)
r=subprocess.run([sys.executable,'-B',str(t5/paths[8][0]),str(doc),'--t5',str(t5),'--expect-sha',h],
    cwd=t5,env={**os.environ,'PYTHONIOENCODING':'utf-8'},stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
sys.stdout.buffer.write(r.stdout)
sys.stdout.flush()
checked(Path(__file__),me)
bound(8)
final=sha256(doc.read_bytes()).hexdigest()
print('draft after fill',name,final)
if out.is_file():
    print('issued',out.name,sha256(out.read_bytes()).hexdigest())
eq('v6 exit',r.returncode,0)
receipt(out.read_bytes(),final)
