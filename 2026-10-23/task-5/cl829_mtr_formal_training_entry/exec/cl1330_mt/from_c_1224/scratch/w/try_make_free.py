"""make_free41.py on the PC with made-up pairs: must write the release; a changed candidate must stop it."""
import json,os,subprocess,sys,shutil
from pathlib import Path
R=Path(sys.argv[1]);D=Path(sys.argv[2]);D.mkdir()
sys.path.insert(0,str(R/'code'))
from store41 import sha,wire
f=json.loads((R/'dress/FACTS_1.json').read_bytes())
for s in f['pairs']:
    p=D/s;(p/'out').mkdir(parents=True);files={'fit.private':'a'*64,'residuals.private':'b'*64}
    (p/'out'/'candidate.json').write_bytes(wire(dict(files=files,request=1)));(p/'CLOSED.json').write_bytes(wire(dict(artifact=sha(wire(files)),exit_sha256='c'*64)));f['pairs'][s]=str(p)
(D/'f.json').write_bytes(wire(f))
stub="import os\nos.uname=lambda:type('u',(),{'nodename':'pc'})()\nos.getuid=lambda:0\n"
(D/'site').mkdir();(D/'site/sitecustomize.py').write_text(stub)
def go(name):
    r=subprocess.run([sys.executable,'-B','-X','utf8',str(R/'dress/make_free41.py'),str(D/'f.json'),sha((D/'f.json').read_bytes()),str(D/name),str(D/(name+'_spare')),str(R/'code'),'12'],capture_output=True,text=True,env=dict(os.environ,PYTHONPATH=str(D/'site')))
    return r
r=go('a');print(r.returncode,r.stdout[-700:],r.stderr[-300:])
d=json.loads((D/'a/RELEASE.json').read_bytes());print('open',json.dumps(d).count('TO_BE_FILLED'),d['kind'],d['labels'],sorted(d))
(D/'20261007/out/candidate.json').write_bytes(wire(dict(files={'fit.private':'d'*64,'residuals.private':'b'*64},request=1)))
r=go('b');print('changed candidate: rc',r.returncode,r.stderr.strip().splitlines()[-1], (D/'b/RELEASE.json').exists())
