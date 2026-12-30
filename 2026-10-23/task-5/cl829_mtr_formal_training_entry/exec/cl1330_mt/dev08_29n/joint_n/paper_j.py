"""Call the same local v6 tool, without executing a field entry."""
from intake_j import here,root,pins,read,eq,verified,receipt
from pathlib import Path
import sys,os,subprocess
from hashlib import sha256
me,name,h=sys.argv[1:]
p=here/name
ticket=here/('CLAIMS_'+p.stem+'.txt')
verified(Path(__file__),me)
read(5)
eq('local document',p.parent==here and p.suffix=='.md',True)
eq('new receipt',ticket.exists(),False)
verified(p,h)
r=subprocess.run([sys.executable,'-B',str(root/pins[5][0]),str(p),'--t5',str(root),'--expect-sha',h],
    cwd=root,env={**os.environ,'PYTHONIOENCODING':'utf-8'},stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
sys.stdout.buffer.write(r.stdout)
sys.stdout.flush()
read(5)
verified(Path(__file__),me)
print('document',name,sha256(p.read_bytes()).hexdigest())
if ticket.is_file(): print('receipt',ticket.name,sha256(ticket.read_bytes()).hexdigest())
eq('v6 exit',r.returncode,0)
receipt(ticket.read_bytes(),sha256(p.read_bytes()).hexdigest())
