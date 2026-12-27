from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
import subprocess
script=home/'admin241.sh'
wrap=root/'cl131_post_seed2_tools/phase_b/ssh_log.py'
def hashes():
    ck('ssh_log',sha(wrap.read_bytes()),'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
    ck('command',sha(script.read_bytes()),'b95a92b251e1dd83cb2602b0281c77a6b6cf0602819f41184e83c39a0b66bc99')
hashes()
ck('LF',b'\r' in script.read_bytes(),False)
ck('first',script.read_bytes().splitlines()[0],b'nvidia-smi --help >/dev/null || exit 70')
for label in ('zero','note'):
    ck(label,'last observed RESULT: PASS expected RESULT: PASS' in (rec/(label+'.txt')).read_text('utf8'),True)
a=subprocess.run([sys.executable,'-IB',str(wrap),'10.4.42.241','--script',str(script),'--timeout','60'],capture_output=True)
say(a.stdout.decode(errors='replace'),a.stderr.decode(errors='replace'))
ck('wrapper',a.returncode,0)
n=re.search(rb'\[ssh_log\] #(\d+) host=10\.4\.42\.241 ',a.stdout)
ck('number assigned',bool(n),True)
dest=wrap.parent/'ssh_log'/(n[1].decode()+'_10.4.42.241')
say(dest)
m=json.loads((dest/'meta.json').read_bytes())
say(m)
ck('request',m['request_sha256'],sha(script.read_bytes()))
for k in ('stdout','stderr'):ck(k,sha((dest/(k+'.txt')).read_bytes()),m[k+'_sha256'])
hashes()
ck('after',sha(src.read_bytes()),sys.argv[1])
ck('remote rc',m['rc'],0)
ck('stderr',m['stderr_sha256'],sha(b''))
