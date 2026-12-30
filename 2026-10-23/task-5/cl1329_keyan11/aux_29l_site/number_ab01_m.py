from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
import json,datetime
before=(R/'before_ab01_m.txt').read_text(encoding='utf-8-sig').splitlines()
n,=[int(x.split()[1]) for x in before if x.startswith('NEXT_NUMBER ')]
print('local clock',datetime.datetime.now().astimezone().isoformat())
token=T/'cl436_womd_reader_implementation/s12/records/aux_29l_envelope/records/claimed_ab_site.json'
ck('claim present',token.is_file(),True)
ck('claim',json.loads(token.read_bytes()),{'order':'AUX29L-AB01','sha':'00015020b3acb09f0a1227e2a737bbbc389ae704594c07c067e6709e6eb6727d'})
print('claim local time',datetime.datetime.fromtimestamp(token.stat().st_mtime).astimezone().isoformat())
log=T/'cl131_post_seed2_tools/phase_b/ssh_log'
slot='%04d_10.4.42.241'%n
names=[d.name for d in log.iterdir() if d.is_dir() and d.name.startswith('%04d_'%n)]
ck('reserved number',names,[slot])
# Match only this order's exact request in the exclusive new directory.
b=(log/slot/'request.txt').read_bytes()
ck('request',hashlib.sha256(b.replace(b'\r\n',b'\n')).hexdigest(),'00015020b3acb09f0a1227e2a737bbbc389ae704594c07c067e6709e6eb6727d')
print('ACCEPTED_NUMBER',n)
print('RESULT: PASS')
