from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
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

import os,stat,ast,time
folder=root/'cl131_post_seed2_tools/phase_b/ssh_log'
def logdata(n,p,pin):
    q=folder/(str(n)+'_10.4.42.241')
    m=json.loads((q/'meta.json').read_bytes())
    say(q,m)
    ck('identity',(m['host'],m['n'],m['rc'],m['request_sha256']),('10.4.42.241',n,0,pin))
    ck('source',sha(p.read_bytes()),pin)
    for k in ('request','stdout','stderr'):
        b=(q/(k+'.txt')).read_bytes()
        say(k,'lines',len(b.splitlines()),'raw',sha(b),'CRLF',b.count(b'\r\n'))
        if k=='request':
            b=b.replace(b'\r\n',b'\n')
            ck('lf',b==p.read_bytes(),True)
        ck(k,sha(b),m[k+'_sha256'])
        if k=='stdout':s=b.decode()
        if k=='stderr':ck('stderr empty',len(b),0)
    return s
r=home/'RELEASE.json'
rp='c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9'
ck('release',sha(r.read_bytes()),rp)
v=json.loads(r.read_bytes())

ck('registered log',v['access_log']['path'],r'T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md')
lp=root/v['access_log']['path'][3:]
st=lp.lstat()
ck('file and no redirection',(stat.S_ISREG(st.st_mode),lp.resolve()==lp,st.st_nlink),(True,True,1))
def idf(j):
    return j.st_dev,j.st_ino,j.st_size,j.st_mtime_ns
def snapshot():
    a=lp.lstat()
    with lp.open('rb') as fp:
        ck('open',os.path.samestat(a,os.fstat(fp.fileno())),True)
        d=fp.read()
    ck('stable',idf(lp.lstat()),idf(a))
    say('log',lp,sha(d),len(d),'lines',len(d.splitlines()),'endsLF',d.endswith(b'\n'))
    return d
def encode(a):
    return json.dumps(a,ensure_ascii=True,separators=(',',':'),sort_keys=True,allow_nan=False).encode()
def textlines(d):
    return d.decode('utf-8-sig').splitlines()


from datetime import datetime as dt
ds=root/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_WOMD_AFTER06_20261226.md'
ck('dispatch',sha(ds.read_bytes()),'106d0ae25416dd3a3ce7a769106cc55a855f3882c206e983d05ace30594112ff')
refs={x[0]:(root/x[2][3:],x[3]) for x in (t.split(' | ') for t in ds.read_text('utf8').splitlines()) if len(x)==4 and x[1] in ('exec','sha')}
a=logdata(12717,*refs['C59'])
u=logdata(12718,*refs['C03'])
ck('resources',sha(a.encode()),'efcc2e1d1dcd0778424b2f03fc5a0f6131d5e39cdd8674cf92a1716239c93481')
ck('shards',sha(u.encode()),'204d1ebf02f99cd78760c766f162dace1c1cb9bbbe071acca4cc520d7464bc96')
j1,j2=[json.loads((folder/(str(n)+'_10.4.42.241/meta.json')).read_bytes()) for n in (12717,12718)]
ck('sequence',dt.fromisoformat(j1['end'])<=dt.fromisoformat(j2['start']),True)
ck('shard comparison',sha((rec/'compare12718.txt').read_bytes()),'dabee082e0547983f6ab1b2b59e9a99d9ae585f5c4ce4b9726da474fcb91b227')
for k in ['C04','C12','C67','C69','C92','C112','C111']:
    f,digest=refs[k]
    ck(k,sha(f.read_bytes()),digest)
for k in ['same_uid_run_count 0 expected 0','same_uid_run_pgrep_absent observed 1 expected 1','subset observed [9, 10, 12, 13, 14, 19, 20, 23]']:
    ck(k,k in a,True)
mem=ast.literal_eval(re.findall(' bytes (\\{[^}]+\\}) MemAvailable',a)[-1])
vol={k:int(b) for k,b in re.findall(r'volume (\S+) [^\n]+?available_bytes (\d+)',a)}
for k in ['/home','/mnt/evo']:
    ck(k+' '+str(vol[k])+' >=20 GB',vol[k]>=20000000000,True)
ck('MemAvailable '+str(mem['MemAvailable:'])+' >=24 GB',mem['MemAvailable:']>=24000000000,True)
say('5s observation, manual review no evidence of same disk contention or fully busy CPU',a.split('elapsed_s')[-1])
ck('owner',v['owner_ruling']['sha256'],refs['C16'][1])
d=snapshot()
lines=d.splitlines(keepends=True)
ck('log L160-161 incl prefix',sha(b''.join(lines[:161])),'dd7427b5b120bbf283cbfc80b643640cbea935a0d68205719bd37a769506f9fb')
ck('L160',sha(lines[159].rstrip(b'\r\n')),'41cc2ebd49ce54e8f44811db75e555415fa8aefc2aaf4281852c85f8491eb7b3')
l0,l1=map(json.loads,lines[159:161])
ck('common start',(l0['kind'],l0['release_sha256'],l0['seeds'],l0['openings_allowed_per_seed'],l0['host']),('start',rp,v['seeds'],1,v['host']))
ck('previous end',(l1['kind'],l1['seed'],l1['exit_code'],l1['read_again']),('end',20261006,0,0))
ck('run mentions',[n for n,y in enumerate(lines,1) if rp.encode() in y or l0['purpose'].encode() in y],[160,161])
ck('expected time of opening 06',v['valid_from_ns']<=int(dt.fromisoformat('2026-12-26T20:32:27+08:00').timestamp())*10**9<v['expires_ns'],True)
ck('local FIRST_READ_PACE','FIRST_READ_PACE' in os.environ,False)
ck('unused order',os.path.lexists(rec/'wire_after06.sh_once.txt'),False)
ck('after',sha(src.read_bytes()),sys.argv[1])
