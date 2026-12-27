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

from datetime import datetime
a=logdata(12705,mt/'pc_prep_1226_b/admin241.sh','b95a92b251e1dd83cb2602b0281c77a6b6cf0602819f41184e83c39a0b66bc99')
u=logdata(12706,home/'shards.sh','fbbf78e4df21334efeb6adfe65211a2f5aa4e584b2258ba46b16b7edc9f9c74c')
ck('remote resource SHA',sha(a.encode()),'339459a204ed98eb04d48cfa7c168fcc5cf6d9fec03995cebfef337cb3e73ada')
ck('shards SHA',sha(u.encode()),'d3d5cc2dfa31a3afbafedcc4b81f558b020838ba94fc32dcca4eb887d610728f')
ck('shard comparison',sha((rec/'compare12706.txt').read_bytes()),'789871551a0164b0fb11e53e553fa12292b2e2c0e1f5ebf16fb5eb6480ead49f')
ck('code map directly present',b'"code":'+encode(v['code']) in r.read_bytes(),True)
ck('code digest',sha(encode(v['code'])),'fe258e37de7751ceba62e4d6728d582625dc0e1c7c1252fb66fecddb939e9424')
ck('fresh at time of dispatch',v['valid_from_ns']<=time.time_ns()<v['expires_ns'],True)
ck('grant',v['owner_ruling']['sha256'],'c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3')
ck('seeds',v['seeds'],[20261006,20261007,20261008])
ck('label access',v['attempt'],1)
ck('attempt not sent',os.path.lexists(rec/'wire_single06.sh_once.txt'),False)
mem=ast.literal_eval(re.findall(' bytes (\\{[^}]+\\}) MemAvailable',a)[-1])
vol={k:int(b) for k,b in re.findall(r'volume (\S+) [^\n]+?available_bytes (\d+)',a)}
end=next(t for t in a.splitlines() if t.startswith('end '))
obs=end.split()[2]
load=ast.literal_eval(end.split(' load ')[1])
def start(t):
    return dict(kind='start',time=t,purpose='MTR-WOMD-first-read-run1',mode=v['mode'],what='three-seed first read; 20261006 only now, 07/08 conditional on handover',host=v['host'],run_root=v['root'],run=v['run'],scenarios=v['counts'][0],seeds=v['seeds'],release_sha256=rp,config_sha256=rp,code_manifest_sha256=sha(encode(v['code'])),code_manifest_encoding='RELEASE.json code object, exact compact sorted bytes, no LF',owner_ruling_sha256=v['owner_ruling']['sha256'],openings_allowed=3,openings_allowed_per_seed=1,resource_receipt=12705,resource_time=obs,swap_enabled=bool(mem['SwapTotal:']),swap_delta_pages=ast.literal_eval(a.split('swap_delta_pages ')[1].split(' desired')[0]),loadavg=list(load),free_bytes=vol,mem_free_bytes=mem['MemFree:'],mem_available_bytes=mem['MemAvailable:'])

d=snapshot()
ck('unchanged',sha(d),'e0d0c542a26dfaadee94794af5528a325abee64edeb5d71804ebaa972ddfda70')
ck('original last LF',d.endswith(b'\n'),True)
ck('before approval',st.st_mtime_ns<v['valid_from_ns'],True)
ck('no use',[i for i,s in enumerate(textlines(d),1) if any(a in s for a in [rp,v['run'],v['root'],v['owner_ruling']['sha256'],'MTR-WOMD-first-read-run1'])],[])
ck('no conflicts',len({v['uid']})==1 and 'same_uid_run_count 0 expected 0' in a,True)
ck('volumes',sorted(vol),['/home','/mnt/evo'])
ck('mem',mem['MemAvailable:']>=24000000000,True)
ck('room',min(vol.values())>=20000000000,True)
record=start('CLOCK_AT_APPEND')
say('proposed fields',record)
ck('draft json',json.loads(encode(record)),record)
ck('after',sha(src.read_bytes()),sys.argv[1])
