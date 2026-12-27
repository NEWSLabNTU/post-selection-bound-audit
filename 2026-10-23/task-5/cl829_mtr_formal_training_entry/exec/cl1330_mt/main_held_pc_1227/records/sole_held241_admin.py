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

import os,stat,types
# Stop report only. No transport or release action. One expected local ticket, no index reads.
def report():
    ck('outer observation',sha((rec/'sole_held241_outer.json').read_bytes()),'04e13f3faea886889d4fcd8f9afaa0177f1a080f1288c3d84470b14ec748f5ad')
    ck('before',sha((rec/'before_held241.txt').read_bytes()),'32e1680449b42a4177c48f34a6f2533793d73fe6e47ef594676009722953dd79')
    for fn,expected in [(root/r'cl131_post_seed2_tools\phase_b\ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'),(home/'request_held.sh','72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3'),(home/'receive_held.py','e4e1a98da89344d11b856a47155c4bf70b3dca33bede2f06d379f0f0c3df91b6')]:
        ck(fn.name,sha(fn.read_bytes()),expected)
    rx=types.ModuleType('sole_local_custody')
    rx.__file__=str(home/'receive_held.py')
    exec(compile(Path(rx.__file__).read_bytes(),rx.__file__,'exec'),rx.__dict__)
    d=rx.PUBLIC/'12742_10.4.42.241'
    private=rx.TARGET/'once'
    say('expected per preflight and sole slot',d,'present',d.is_dir())
    say('private named destination',private,'present',private.is_dir())
    if not d.is_dir() or not (d/'request.txt').is_file():
        say('Ticket not established. No other ticket queried.')
        return
    request=(d/'request.txt').read_bytes()
    ck('exact request LF pin',sha(request.replace(b'\r\n',b'\n')),rx.SP)
    say('request.txt saved bytes sha256',sha(request))
    if not (d/'meta.json').is_file():
        say('No meta in expected ticket; no rc assumed.')
        return
    b=(d/'meta.json').read_bytes()
    say('meta.json sha256',sha(b))
    m=json.loads(b)
    ck('ticket identity',(m['n'],m['host'],m['request_sha256']),(12742,rx.HOST,rx.SP))
    say('administrative time bounds',m['start'],m['end'])
    say('true rc observed',m['rc'],'original success expected 0; outer already stopped')
    for k in ['stdout','stderr']:
        say('meta',k,m[k+'_sha256'])
    if not private.is_dir():return
    files=[private/'stdout.txt',private/'stderr.txt']
    if not all(p.is_file() for p in files):
        say('incomplete trusted streams, not opened')
        return
    ck('private objects prior to digest',rx.inspect(rx.PRIVATE,rx.TARGET,private,*files),5)
    for p in files:
        key=p.stem
        data=p.read_bytes()
        ck(p.name,sha(data),m[key+'_sha256'])
        say(key,'empty',not data,'ordinary log copy present',os.path.lexists(d/p.name))
        if key=='stderr':
            # Only fixed local SSH categories, never print the line.
            matches={
              'connect-timeout':rb'ssh: connect to host 10\.4\.42\.241 port 22: Connection timed out',
              'connect-refused':rb'ssh: connect to host 10\.4\.42\.241 port 22: Connection refused',
              'connect-reset':rb'Connection reset by 10\.4\.42\.241 port 22',
              'banner-timeout':rb'Connection timed out during banner exchange(?:\r?\nConnection to 10\.4\.42\.241 port 22 timed out)?',
              'no-route':rb'ssh: connect to host 10\.4\.42\.241 port 22: No route to host'}
            say('exact stderr category only',next((k for k,v in matches.items() if re.fullmatch(v,data.strip())), 'empty' if not data else 'unclassified'))
    for name in ('MTR_F_MAIN_PRIVATE.tsv','HELD.tsv','proof.json'):
        say('named path presence only',name,os.path.lexists(private/name))
report()
ck('after',sha(src.read_bytes()),sys.argv[1])
say('STOP retained; no resend')
