"""Inert PC stand-in. No original event, no SSH, no remote command or server data."""
from pathlib import Path
from types import SimpleNamespace as NS
import contextlib,io,sys,os,json,hashlib,tempfile,subprocess,base64,shlex
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d))
import owner_only as acl,build_local as b
assert __debug__
for name,source in b.render().items():
    assert (d/name).read_bytes()==source.encode()
def audit(event,args):
    if event=='subprocess.Popen':
        assert args[0] is None and args[1].lower()==r'c:\windows\system32\whoami.exe /user /fo csv /nh'
sys.addaudithook(audit)
wire=lambda obj:json.dumps(obj,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()
def body(tag,go,home):
    data=wire(dict(go=go))
    return ("set -eu\numask 077\nulimit -c 0\n"+"printf '%s' '"+base64.b32encode(data).decode()+"' | base32 -d | "+
       shlex.join(['/usr/bin/python3','-IB',home+'/code/admin24.py','exit','241',tag,b.sha(data)])+'\n').encode()
H='e5a34ccf9b948988a10abb1c97f9d3ca87e5f4d4b80960d66e592f2493060e53'
assert b.sha(body(b.HS,b.HJ,'/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1'))==H
safe=Path(tempfile.mkdtemp(prefix='inert-',dir=d))
ev=safe/'event30'; log=safe/'ssh_log'
for x in (ev,log): x.mkdir()
(log/'index.jsonl').write_bytes(b'')
dummy={'issue':{'test':'not a go'},'stage241':{'test':'not a session'},'permit':{'dummy':True}}
for k,v in dummy.items():(ev/(k+'.json')).write_bytes(wire(v))
intent=body(b.sha(wire(dummy['stage241'])),b.sha(wire(dummy['issue'])),'/synthetic')
def fixture(fname):
    src=(d/fname).read_text(encoding='utf8')
    for k,v in [(b.HU,'permit'),(b.HJ,'issue'),(b.HS,'stage241')]:
        src=src.replace(k,b.sha(wire(dummy[v])))
    src=src.replace(H,b.sha(intent)).replace('require(time.time()<1798043981)','require(True)')
    # As in the production tree, the next number has five digits.
    # Model the existing 10000 directories without creating any of them.
    src=src.replace('p for p in LOG.iterdir() if p.is_dir()', 'p for p in (LOG,)*10000 if p.is_dir()')
    ns=dict(__name__='synthetic',__file__=str(d/fname))
    old=sys.excepthook
    try: exec(compile(src,fname,'exec'),ns)
    finally:sys.excepthook=old
    ns.update(EV=ev,WORK=ev,LOG=log,L=safe/'ssh_log.py')
    return NS(**ns),ns
pc,pg=fixture('exit_pc.py')
lg,g=fixture('exit_log.py')
pg.update(ssh_log=lg,ROOT={'241':'/synthetic'})
def reject(fn):
    try:fn()
    except (RuntimeError,FileExistsError):return
    raise AssertionError('unexpectedly accepted')
pc.local_order()
reject(lambda:acl.private(ev,True))
prior=acl.sddl(log)
acl.protect(ev,fresh=False)
assert (ev/'issue.json').read_bytes()==wire(dummy['issue'])
reject(lambda:acl.protect(ev,fresh=True))
target=log/'10001_10.4.42.241'
calls=[]
sample=b'T1_ADMIN '+wire(dict(status='closed',paper='dummy_only'))+b'\n'
def pretend_ssh(cmd,**kw):
    assert cmd[0]=='ssh' and kw['input']==intent and kw['timeout']==160
    assert cmd[-2:] == ['thsxw@10.4.42.241','bash --noprofile --norc -s']
    acl.private(ev,True);acl.private(target,True);acl.private(target/'request.txt',False)
    calls.append('fixture')
    return NS(returncode=0,stdout=sample,stderr=b'dummy_error')
g.update(subprocess=NS(run=pretend_ssh))
def pretend_cmd(cmd,**kw):
    assert cmd[:3]==[sys.executable,'-IB',str(d/'exit_log.py')] and kw['capture_output']
    save=sys.argv
    try:
        out,err=io.StringIO(),io.StringIO()
        sys.argv=cmd[2:]
        with contextlib.redirect_stdout(out),contextlib.redirect_stderr(err):
            assert lg.main()==0
            reject(lg.main)
        assert 'dummy' not in out.getvalue() and not err.getvalue()
        return NS(returncode=0,stdout=out.getvalue().encode(),stderr=b'')
    finally:sys.argv=save
pg.update(subprocess=NS(run=pretend_cmd))
with contextlib.redirect_stdout(io.StringIO()) as capture:
    value=pc.admin('241','exit',dict(go=b.sha(wire(dummy['issue']))))
assert value['status']=='closed' and 'dummy' not in capture.getvalue()
assert json.loads((ev/'exit241.json').read_bytes())==value
assert (target/'stdout.txt').read_bytes()==sample
assert (target/'stderr.txt').read_bytes()==b'dummy_error'
meta=json.loads((target/'meta.json').read_bytes())
assert meta==json.loads((log/'index.jsonl').read_bytes()) and meta['n']==10001
assert meta['stdout_sha256']==b.sha(sample) and meta['request_sha256']==b.sha(intent)
for f in ('exit241.sh','exit241.sent','exit241.json'):acl.private(ev/f,False)
for f in target.iterdir():acl.private(f,False)
reject(pc.local_order)
assert calls==['fixture'] and prior==acl.sddl(log)
print('PASS inert',safe.name,'unique',len(calls),'protected new files 3+4, index and parent unchanged ACL, no echo, no SSH')
