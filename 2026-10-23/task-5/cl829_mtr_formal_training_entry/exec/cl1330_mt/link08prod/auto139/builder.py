PACKAGE08='420fcf5c676b9a23cabc12ef25c2a980b8e1d0509a1f025d186d9952b7658e92'
from pathlib import Path
import subprocess,sys,datetime,hashlib,tarfile,io,json,re
run='MT139-CL1311-08-a01'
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
    return {n:verified(p.parent/n,h) for h,n in rows}
def encode(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
def build(D,s,chain,review,rsha,claims,csha,verdict,vsha,facts,fsha,*prior):
    need(s=='08')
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
    record,delta,authorization=prior
    from .terminal07 import verify,BASE
    closed=record['review']['closed']
    need(record==verify(closed))
    src=BASE/'overlay'
    raw=verified(src/'PACKAGE.sha256',PACKAGE08)
    aug={}
    for line in raw.decode().splitlines():
        pin,n=line.split('  ')
        need(Path(n).name==n and n not in aug)
        aug[n]=verified(src/n,pin) if n in ('control.py','site139.py','pair139.py','aggregate30.py','terminal07.py') else verified(D/n,pin)
    need(set(aug)==set(files)|{'terminal07.py','aggregate30.py'})
    files=aug
    chainfiles['PACKAGE.sha256']=raw
    package=PACKAGE08
    status=verified(facts,fsha)
    fact,=[v for v in ('NOT_ACCEPTED','ACCEPTED') if status==encode(dict(
        chain=chain,common='UNRESOLVED',prior_closed=closed,run=run,science06=v))]
    rel=encode(dict(run=run,exception=record['review'],delta=delta,authorization08=authorization,authority='CL1330_RISK_ACCEPTED_PRODUCTION_ONLY',request=sha(files['REQUEST_139_CL1311.md']),
        owner=sha(files['OWNER_139_CL1311.txt']),package=package,chain=chain,review='PASS',review_sha=rsha,
        claims_sha=csha,prior_closed=closed,common_record=fsha,common_stop=False,scientific_release=False,science06=fact,
        verdict_sha=vsha,verdict=json.loads(signed),facts=json.loads(status)))
    # Caller persists the ticket exclusively after authorization.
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
    return rel,command,buf.getvalue()
