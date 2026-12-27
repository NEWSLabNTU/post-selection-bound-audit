from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
mode=sys.argv[2]
assert mode in ['prepare','1','2','3']
out=(rec/(src.stem+'_'+mode+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
f=root/'cl_mainline_coord_resume_20261226/takeover/ORDER_MTR_WOMD_241_CONNECT01_20261226.md'
c=f.with_name('CLAIMS_'+f.stem+'.txt')
ck(c,c.is_file(),True)
raw=c.read_bytes()
ck('claims',sha(raw),'29de8c8313e649e5c1a27c0b9ed1849fb2d4713bb6be952cca904df0059a09fe')
l=raw.decode('utf-8-sig').splitlines()
ck('last',l[-1],'RESULT: PASS')
ck('filled',[s for s in l if s.startswith('draft sha256 after fill: ')],['draft sha256 after fill: 4a0072cd4abfeb98e29ceed45f49b6167e2ec08c3fdb74776be6690451a89a1d'])
b=f.read_bytes()
ck(f,sha(b),'4a0072cd4abfeb98e29ceed45f49b6167e2ec08c3fdb74776be6690451a89a1d')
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
    if meta['rc']==255 and meta['stderr_sha256']==sha(refs['C58'].read_bytes()) and meta['stdout_sha256']==sha(b''):
        say('TCP_TIMEOUT_ONLY',meta['end'])
        raise SystemExit(25)
    ck('remote rc',meta['rc'],0)
    ck('stderr',meta['stderr_sha256'],sha(b''))
    return (dest/'stdout.txt').read_bytes().decode('utf8').splitlines()

import datetime as dt,os
refs={};pins={}
def checkdoc(data,put):
 for s in data.decode('utf-8-sig').splitlines():
    a=s.split(' | ')
    if len(a)==4 and a[1] in ('sha','exec'):
        p=root/a[2][3:]
        ck(a[0]+' '+str(p),sha(p.read_bytes()),a[3])
        if put:refs[a[0]]=p;pins[a[0]]=a[3]
checkdoc(b,True)
checkdoc(refs['C70'].read_bytes(),False)
for x,y in [('C71','C70'),('C76','C75'),('C17','C16')]:
 lines=refs[x].read_text('utf-8-sig').splitlines()
 ck(x,lines[-1],'RESULT: PASS')
 ck(y+' in '+x,pins[y] in '\n'.join(lines),True)
ck('previous rc',json.loads(refs['C56'].read_bytes())['rc'],255)
ck('previous error',refs['C58'].read_text('utf8').strip(),'ssh: connect to host 10.4.42.241 port 22: Connection timed out')
ck('previous request',refs['C60'].read_bytes().replace(b'\r\n',b'\n')==refs['C64'].read_bytes(),True)
ck('previous SSH ended',json.loads(refs['C56'].read_bytes())['end'],'2026-12-26T14:54:00+08:00')
ck('bytes',refs['C64'].stat().st_size,789565)
dst=home/'install_connect01.py'
ck('unused PC install',os.path.lexists(rec/'install_connect01.txt'),False)
prev=refs['C86'].read_text('utf8').splitlines()
def assess(lines):
    if len(lines)!=len(prev):return False
    if not all(lines[i]==prev[i] for i in [1,2,3,*range(5,18)]):return False
    for i in (18,19):
        if lines[i].split(' available_bytes ')[0]!=prev[i].split(' available_bytes ')[0]:return False
        if int(lines[i].split(' available_bytes ')[1].split()[0])<20000000000:return False
    return True
if mode=='prepare':
 ck('C86 expected pass',assess(prev),True)
 for i,t in [(9,'RELEASE.json exists'),(16,'same_uid_run_count 1 expected 0'),(18,re.sub('available_bytes [0-9]+','available_bytes 19999999999',prev[18]))]:
    edit=prev.copy();edit[i]=t
    ck(('synthetic reject',i),assess(edit),False)
 ck('unused helper',os.path.lexists(dst),False)
 with dst.open('xb') as h:h.write(refs['C61'].read_bytes())
ck('same bytes',dst.read_bytes()==refs['C61'].read_bytes(),True)
ck('copy',sha(dst.read_bytes()),pins['C61'])
ck('compile',bool(compile(dst.read_bytes(),str(dst),'exec')),True)
if mode!='prepare':
    t=dt.datetime.fromisoformat('2026-12-26T14:59:01+08:00')
    for i in range(1,int(mode)):
        prevlog=(rec/(src.stem+'_'+str(i)+'.txt')).read_text('utf8').splitlines()
        ck('prior TCP only',prevlog[-1].startswith('TCP_TIMEOUT_ONLY '),True)
        t=max(t,dt.datetime.fromisoformat(prevlog[-1].split()[1])+dt.timedelta(seconds=301))
    now=dt.datetime.now().astimezone()
    say('pc',now.isoformat(),'earliest',t.isoformat())
    ck('time',now>=t,True)
    say('Operator check: Connect01 dedicated slot, previous remote did not connect. No withdrawal, competing call or launch in this session.')
    rows=send(refs['C59'],pins['C59'],600)
    ck('lines',len(rows),len(prev))
    for i in [1,2,3,*range(5,18)]:ck(i,rows[i],prev[i])
    for i in (18,19):
        say(rows[i]);ck('available >=20000000000',int(rows[i].split(' available_bytes ')[1].split()[0])>=20000000000,True)
    ck('prestate',assess(rows),True)
    say('pending operator resource review before install')
ck('after',sha(src.read_bytes()),sys.argv[1])
