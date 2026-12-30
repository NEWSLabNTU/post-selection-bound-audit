"""28G private-domain retention, administrative-only witness. No auto retry."""
import datetime,hashlib,json,os,re,stat,subprocess,sys
from pathlib import Path
D=Path(__file__).resolve().parent
W=D.parents[1]/'cl131_post_seed2_tools/phase_b/ssh_log.py'
F=D/'request28g_wf.sh'
HOST='10.4.42.241'
PIN='ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f'
WRAP='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
RESULTS={b'W28G-01 OVERALL OK EXTRA STORED\n':'STORED',b'W28G-01 OVERALL OK EXTRA MISSING\n':'MISSING'}
def need(ok,k):
    if not ok:raise ValueError(k)
def h(b):return hashlib.sha256(b).hexdigest()
def parse(d):
    out={}
    for key,v in d:
        need(key not in out,'duplicate meta')
        out[key]=v
    return out
def match_exit(proc):
    need(proc.returncode==0 and not proc.stderr,'wrapper')
    line=proc.stdout.replace(b'\r\n',b'\n')
    m=re.fullmatch(rb'(W28G-01 OVERALL OK EXTRA (?:STORED|MISSING)\n)\n\[ssh_log\] #([1-9][0-9]*) host=10\.4\.42\.241 rc=0\n',line)
    need(m is not None,'terminal')
    return int(m[2]),m[1]
def accept(proc,request,load):
    n,b=match_exit(proc)
    need(h(request)==PIN,'request')
    stored=load(n,'request.txt')
    need(stored==request or stored==request.replace(b'\n',b'\r\n'),'audit request')
    so=load(n,'stdout.txt')
    se=load(n,'stderr.txt')
    need(so==b and so in RESULTS and se==b'','streams')
    m=json.loads(load(n,'meta.json'),object_pairs_hook=parse)
    need(set(m)==set('n host start request_sha256 end rc stdout_sha256 stderr_sha256'.split()),'fields')
    need(type(m['n']) is int and m['n']==n and m['host']==HOST and
         type(m['rc']) is int and m['rc']==0,'identity')
    need((m['request_sha256'],m['stdout_sha256'],m['stderr_sha256'])==(PIN,h(so),h(se)),'digest')
    a,z=[datetime.datetime.fromisoformat(m[k]) for k in ('start','end')]
    need(a.tzinfo is not None and z.tzinfo is not None and a<=z,'time')
    return dict(order='W28G-01',n=n,start=m['start'],end=m['end'],host=HOST,rc=0,request=PIN,
                overall='IN_DOMAIN_READBACK',additional=RESULTS[so])
def read_file(p):
    s=p.lstat()
    need(stat.S_ISREG(s.st_mode) and s.st_nlink==1 and not p.is_symlink(),'file')
    return p.read_bytes()
def from_log(n,name):
    p=W.parent/'ssh_log'/('%04d_%s'%(n,HOST))
    need(p.resolve()==p and p.is_dir(),'audit path')
    return read_file(p/name)
def write_new(p,record):
    b=json.dumps(record,sort_keys=True,separators=(',',':')).encode()+b'\n'
    with p.open('xb') as f:
        need(f.write(b)==len(b),'size')
        f.flush()
        os.fsync(f.fileno())
    need(read_file(p)==b,'readback')
def one():
    need(sys.argv[1:]==['W28G-01',PIN],'order')
    request=read_file(F)
    need(h(request)==PIN and h(read_file(W))==WRAP,'sources')
    receipt=D/'records/admin_g_resume.json'
    need(not receipt.exists(),'occupied')
    write_new(D/'records/claimed_g_resume.json',{'order':'W28G-01','sha':PIN})
    proc=subprocess.run([sys.executable,'-IB','-X','utf8',str(W),HOST,'--script',str(F),'--timeout','3900'],
                        cwd=D,stdout=subprocess.PIPE,stderr=subprocess.PIPE,stdin=subprocess.DEVNULL)
    result=accept(proc,request,from_log)
    need(read_file(F)==request and h(read_file(W))==WRAP,'changed')
    write_new(receipt,result)
    print(json.dumps(result,sort_keys=True))
if __name__=='__main__':
    try:one()
    except BaseException:
        print('W28G-01 HOLD')
        raise SystemExit(2)
