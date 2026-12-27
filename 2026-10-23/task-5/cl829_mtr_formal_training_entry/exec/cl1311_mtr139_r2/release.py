"""PC only. No automatic retry. Issue once after receipt of the independent decision.
issue SEED CHAIN REVIEW_PATH REVIEW_SHA CLAIMS_PATH CLAIMS_SHA VERDICT VERDICT_SHA FACTS FACTS_SHA [07COLLECTION 07SHA]
collect SEED UNIQUE_LOCAL_NAME
Input evidence paths and digests are those handed back to the sole original executor.
"""
from pathlib import Path
import subprocess,sys,datetime,hashlib,tarfile,io,json,re
D=Path(__file__).resolve().parent
def need(ok):
    if not ok:raise ValueError('CL1311 PC release mismatch')
def sha(x):return hashlib.sha256(x).hexdigest()
def verified(p,h):
    raw=Path(p).read_bytes()
    need(sha(raw)==h)
    return raw
def manifest(p):
    rows=[line.split('  ') for line in p.read_text().splitlines()]
    need(len({n for h,n in rows})==len(rows) and all(Path(n).name==n for h,n in rows))
    return {n:verified(D/n,h) for h,n in rows}
def encode(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
def write(p,data):
    with p.open('xb') as f:f.write(data)
def ssh(tag,command,src):
    need(tag.isalnum())
    def now():return datetime.datetime.now().astimezone().isoformat()
    start=now()
    write(D/(tag+'.command'),encode(dict(command=command,stdin_sha=sha(src),start=start)))
    r=subprocess.run(['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=18','-o','UpdateHostKeys=no',
        '-o','ServerAliveInterval=15','thsxw@10.4.42.139',command],input=src,capture_output=True,timeout=400)
    write(D/(tag+'.out'),r.stdout)
    write(D/(tag+'.err'),r.stderr)
    write(D/(tag+'.status'),encode(dict(start=start,end=now(),rc=r.returncode,stdout=sha(r.stdout),stderr=sha(r.stderr))))
    print(r.returncode,sha(r.stdout),sha(r.stderr))
    need(r.returncode==0)

def issue(s,chain,review,rsha,claims,csha,verdict,vsha,facts,fsha,*prior):
    verified(D/'CHAIN.sha256',chain)
    chainfiles=manifest(D/'CHAIN.sha256')
    need('release.py' in chainfiles and 'PACKAGE.sha256' in chainfiles)
    package=sha(chainfiles['PACKAGE.sha256'])
    files=manifest(D/'PACKAGE.sha256')
    decision=verified(review,rsha).decode('utf-8-sig')
    gate=verified(claims,csha).decode('utf-8-sig')
    lines=gate.splitlines()
    need(lines[0].startswith('commit_gate v6 on ') and lines[1]=='draft sha256 after fill: '+rsha)
    need([l for l in lines if l.startswith('RESULT:')]==['RESULT: PASS'] and lines[-1]=='RESULT: PASS')
    need('flags: 0' in lines)
    for h in (chain,vsha):
        need(any(re.fullmatch(r'C\d+ \| sha \| [^|]+ \| '+h,l) for l in decision.splitlines()))
        need(any(re.fullmatch(r'C\d+ sha .+ expected '+h+' '+re.escape('| observed '+h+' | MATCH'),l) for l in lines))
    signed=verified(verdict,vsha)
    need(signed==encode(dict(chain=chain,decision='PASS',runs=['MT139-CL1311-07-a01','MT139-CL1311-08-a01'])))
    need(sha(files['OWNER_139_CL1311.txt'])=='102b2e2d7b88b521983c347d86fdc05e9ffbadfca384f126f1b8b23b7448acae')
    need(sha(files['REQUEST_139_CL1311.md'])=='31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994')
    closed=None
    if s=='08':
        receipt,h=prior
        text=verified(receipt,h).decode()
        old=sha((D/'release07.json').read_bytes())
        need(re.fullmatch(r'TIME \d+ RELEASE '+old+' PACKAGE '+package,text.splitlines()[0]))
        need([l for l in text.splitlines() if l.startswith('PARENT_EXIT')]==['PARENT_EXIT 0'])
        closed,=re.findall(r'^ADMIN_CLOSED ([a-f0-9]{64}) [a-f0-9]{64} \d+$',text,re.M)
    else:need(not prior)
    status=verified(facts,fsha)
    fact,=[v for v in ('NOT_ACCEPTED','ACCEPTED') if status==encode(dict(
        chain=chain,common='COMMON_CLEAR',prior_closed=closed,run=run,science06=v))]
    rel=encode(dict(run=run,authority='CL1311_EARLY_PRODUCTION_ONLY',request=sha(files['REQUEST_139_CL1311.md']),
        owner=sha(files['OWNER_139_CL1311.txt']),package=package,chain=chain,review='PASS',review_sha=rsha,
        claims_sha=csha,prior_closed=closed,common_clearance=fsha,common_stop=False,science06=fact,
        verdict_sha=vsha,verdict=json.loads(signed),facts=json.loads(status)))
    write(D/('release'+s+'.json'),rel)
    buf=io.BytesIO()
    with tarfile.open(fileobj=buf,mode='w') as out:
        for n,data in [('release.json',rel),('code/PACKAGE.sha256',chainfiles['PACKAGE.sha256'])]+[('code/'+n,v) for n,v in files.items()]:
            item=tarfile.TarInfo(n)
            item.size=len(data)
            item.mode=0o400
            out.addfile(item,io.BytesIO(data))
    command=f"""set -euC
umask 077
test "$(id -un)" = thsxw
cd /home/thsxw
test ! -L {run}
test ! -e {run}
test ! -e /var/tmp/{run}
test ! -e /mnt/wd/thsxw/{run}
mkdir -m 700 {run}
cd {run}
mkdir -m 700 code
tar --keep-old-files -xf -
test "$(sha256sum release.json | cut -c1-64)" = {sha(rel)}
(cd code && test "$(sha256sum PACKAGE.sha256 | cut -c1-64)" = {package} && sha256sum --quiet -c PACKAGE.sha256)
date -Is
echo DEPLOYED {run} {package} {sha(rel)}
tmux new-session -d -s {run} -c /home/thsxw/{run} "/bin/bash code/launch.sh {s} {package} {sha(rel)}"
echo DISPATCHED {run}
"""
    ssh('issue'+s,command,buf.getvalue())
if __name__=='__main__':
    op,s,*args=sys.argv[1:]
    need(s in ('07','08'))
    run='MT139-CL1311-'+s+'-a01'
    if op=='issue':issue(s,*args)
    else:
        need(op=='collect')
        tag,=args
        rel=(D/('release'+s+'.json')).read_bytes()
        verified(D/'CHAIN.sha256',json.loads(rel)['chain'])
        manifest(D/'CHAIN.sha256')
        source=manifest(D/'PACKAGE.sha256')['collect.py']
        ssh('collect'+s+tag,'/usr/bin/python3 -IB - '+s+' '+json.loads(rel)['package']+' '+sha(rel),source)
