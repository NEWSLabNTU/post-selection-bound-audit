from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
f=root/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_WOMD_241_INSTALL_20261226_r2.md'
c=f.with_name('CLAIMS_'+f.stem+'.txt')
ck(c,c.is_file(),True)
raw=c.read_bytes()
ck('claims',sha(raw),'88dff62479257c19042ceff547ec745d4ecf4185db36a1627f6688c4986f4c1e')
l=raw.decode('utf-8-sig').splitlines()
ck('last',l[-1],'RESULT: PASS')
ck('filled',[s for s in l if s.startswith('draft sha256 after fill: ')],['draft sha256 after fill: 0461f6c74a61c4f907029eec39bf87d0ce6024c5254d50ac8e48d744ed845b55'])
b=f.read_bytes()
ck(f,sha(b),'0461f6c74a61c4f907029eec39bf87d0ce6024c5254d50ac8e48d744ed845b55')
for n,line in enumerate(b.decode('utf-8-sig').splitlines(),1):say(n,line)
ck('after',sha(src.read_bytes()),sys.argv[1])
import subprocess
wrap=root/'cl131_post_seed2_tools/phase_b/ssh_log.py'
ck('wrapper',sha(wrap.read_bytes()),'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
def send(file,pin,timeout):
    ck('script pre',sha(file.read_bytes()),pin)
    cmd=[sys.executable,'-IB',str(wrap),'10.4.42.241','--script',str(file),'--timeout',str(timeout)]
    say('command',cmd)
    a=subprocess.run(cmd,cwd=root,capture_output=True)
    say('wrapper reply',a.stdout.decode('utf8','replace'),a.stderr.decode('utf8','replace'))
    ck('launcher',a.returncode,0)
    n=re.search(rb'\[ssh_log\] #(\d+) host=10\.4\.42\.241 ',a.stdout)
    ck('assigned number',bool(n),True)
    dest=wrap.parent/'ssh_log'/(n[1].decode()+'_10.4.42.241')
    say(dest)
    meta=json.loads((dest/'meta.json').read_bytes())
    say(meta)
    ck('n and host',[meta['n'],meta['host']],[int(n[1]),'10.4.42.241'])
    ck('sent',meta['request_sha256'],pin)
    ck('request CRLF normalized',sha((dest/'request.txt').read_bytes().replace(b'\r\n',b'\n')),pin)
    for k in ('stdout','stderr'):ck(k,sha((dest/(k+'.txt')).read_bytes()),meta[k+'_sha256'])
    ck('script post',sha(file.read_bytes()),pin)
    ck('wrapper post',sha(wrap.read_bytes()),'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
    ck('after',sha(src.read_bytes()),sys.argv[1])
    ck('remote rc',meta['rc'],0)
    ck('stderr',meta['stderr_sha256'],sha(b''))
    return (dest/'stdout.txt').read_bytes().decode('utf8').splitlines()
refs={}
for s in b.decode().splitlines():
 a=s.split(' | ')
 if len(a)==4 and a[1] in ('sha','exec'):
    p=root/a[2][3:]
    ck(a[0]+' '+str(p),sha(p.read_bytes()),a[3])
    refs[a[0]]=p
ck('deploy',refs['C01'],home/'deploy.sh')
ck('bytes',refs['C01'].stat().st_size,789565)
ck('R1.P3','readback all observed True expected True' in refs['C05'].read_text('utf8'),True)
manifest=json.loads(refs['C08'].read_bytes())
ck('items',len(manifest),88)
pin='c91e1263c337818036b0e5b2528964294fe937d683507433e250763d8087381e'
reply=send(refs['C01'],pin,600)
ck('rows',len(reply),91)
ck('host line',reply[0].startswith('241 '),True)
for line,n in zip(reply[1:89],sorted(manifest)):
 ck(n,line,n+' observed '+manifest[n]+' expected '+manifest[n])
h=sha(refs['C20'].read_bytes())
ck('old',reply[-2],'correction observed '+h+' expected '+h)
ck('last',reply[-1],'read back 88 new, 1 retained; spare empty; no study process started '+sha(refs['C92'].read_bytes()))
ck('final',sha(src.read_bytes()),sys.argv[1])
