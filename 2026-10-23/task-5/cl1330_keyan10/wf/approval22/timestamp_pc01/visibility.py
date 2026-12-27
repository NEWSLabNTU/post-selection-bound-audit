"""CL1311 read-only visibility and ref query. No clone, fetch, commit or publication."""
from pathlib import Path
import os,sys,datetime,hashlib,subprocess,urllib.request,urllib.error
D=Path(__file__).resolve().parent
p=D/'offline_v2.py'
b=p.read_bytes()
if hashlib.sha256(b).hexdigest()!='43c703c989446127d702721cf02c8f1022cc2392e2f15d25d46eb0ca21331626':
    raise RuntimeError('program')
exec(compile(b,str(p),'exec'),scope:={'__name__':'proposal','__file__':str(p)})
now=lambda:datetime.datetime.now().astimezone().isoformat()
g=scope['REMOTE']
need=scope['need']
with (D/'visibility01.txt').open('x',encoding='ascii',newline='\n') as log:
    def note(*args):
        print(now(),*args,file=log,flush=True)
    note('PC visibility only',hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    try:
        scope['check'](scope['inventory']())
        note('local main',scope['BASE'])
        try:
            with urllib.request.urlopen(g+'/info/refs?service=git-upload-pack',timeout=10) as r:
                note('anonymous response',r.status)
                raise RuntimeError('anonymous access')
        except urllib.error.HTTPError as exc:
            gh=bool(exc.headers.get('x-github-request-id'))
            note('anonymous Git HTTP',exc.code,'GitHub request header',gh)
            need(exc.code==401 and gh)
        v=subprocess.run(['git','--no-optional-locks','-C',str(scope['REPO']),'ls-remote','--exit-code',g,'refs/heads/main'],
             stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=60,env=dict(os.environ,GIT_TERMINAL_PROMPT='0',GCM_INTERACTIVE='Never'))
        note('git ls-remote rc',v.returncode,'stderr bytes',len(v.stderr))
        need(v.returncode==0)
        ref,name=v.stdout.decode('ascii').strip().split('\t')
        need(name=='refs/heads/main' and len(ref)==40 and bytes.fromhex(ref).hex()==ref)
        note('remote main',ref,'same',ref==scope['BASE'])
        need(ref==scope['BASE'])
        note('MATCHED, no remote write')
    except Exception as e:
        note('HOLD',type(e).__name__)
        raise
