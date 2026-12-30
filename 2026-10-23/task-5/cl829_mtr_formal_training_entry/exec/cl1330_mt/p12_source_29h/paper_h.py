"""Local v6 on new drafts. Administrative use only."""
from intake_h import here,t5,checked,bound,eq,bindings,receipt
from pathlib import Path
from hashlib import sha256
import os,subprocess,sys

me,filename,expected=sys.argv[1:]
draft=here/filename
out=here/('CLAIMS_'+draft.stem+'.txt')
checked(Path(__file__),me)
bound(8)
eq('local draft',draft.parent==here and draft.suffix=='.md',True)
checked(draft,expected)
eq('previous receipt',out.exists(),False)
r=subprocess.run([sys.executable,'-B',str(t5/bindings[8][0]),str(draft),'--t5',str(t5),'--expect-sha',expected],
                 cwd=t5,env={**os.environ,'PYTHONIOENCODING':'utf-8'},stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
sys.stdout.buffer.write(r.stdout)
sys.stdout.flush()
checked(Path(__file__),me)
bound(8)
final=sha256(draft.read_bytes()).hexdigest()
print('document',filename,final)
if out.is_file():
    print('receipt',out.name,sha256(out.read_bytes()).hexdigest())
eq('v6 exit',r.returncode,0)
receipt(out.read_bytes(),final)
