"""Single administrative software installation. No networking, no phase permits.
The assigned operator checks the original decision, period, role, lock and absence
of other calls externally before prepare and again before the single transmission.
A separate coordinator verifies the authenticated SSH receipt once after exit.
"""
import base64,hashlib,json,os,shlex,sys,types
from pathlib import Path
D=Path(__file__).resolve().parent
P=D.parent
def need(x):
    if not x:raise ValueError('STOP')
def H(b):return hashlib.sha256(b).hexdigest()
def module(p,h):
    b=p.read_bytes()
    need(H(b)==h)
    m=types.ModuleType(p.stem)
    m.__file__=str(p)
    exec(compile(b,str(p),'exec'),vars(m))
    return m
desk=module(P/'desk33.py','053f4793b80770ca31a5f3fbf5ec3a0e199da1331870deff45e29e07a030f94e')
kit=module(D/'kit02.py','926c4966f376bcfa8503f892a9fa71fff004d7595b79218f8318a04e0db0ed7a')
host=kit.host
ISSUE=host.NAME
I=D/('issue_'+ISSUE)
pack=host.pack
SSH=desk.B/'ssh_log.py'
ZIP='dea62f66c96a35556edba8fdab0fb03a7455dbaac3769a1a68c24c3c60b10f79'
MAN='02cc1f199772c5ceceaf79c20c35430ba3e8293bc4067abc09be9200a55fca95'
BODY='fd9c4d57b26c80663ef57aa3271a34e41ff7f3cf036c50996d20ad2dc374260c'
def verify():
    payload,manifest,accepted,proposal=kit.assemble()
    need(desk.exact(D/'INSTALL71.zip',ZIP)==payload and desk.exact(D/'INSTALL71.json',MAN)==manifest)
    need(desk.exact(P/'issue_WF7B241_OWN33_A01/accepted.json',host.ACCEPTED)==accepted)
    desk.exact(D/'put241.py',BODY)
    desk.exact(SSH,desk.SSH)
    m=json.loads(accepted)
    raw,meta,_=desk.admin(10444,m['request_sha256'],m['stdout_sha256'])
    need(H(raw)==m['stdout_sha256'] and meta==m['ssh_meta'] and desk.obj(raw)==m['result'])
    need(m['result']['root_id']==[2065,34294090,1000090,448] and m['result']['custody_id']==[2065,34294091,1000090,448])
    print('PC only',ISSUE,'71 exact',H(Path(__file__).read_bytes()),'issue path absent',not os.path.lexists(I))
    return payload,accepted
def ticket(grant):
    return dict(issue=ISSUE,grant=desk.pin(grant),archive=ZIP,manifest=MAN,program=BODY,accepted=host.ACCEPTED,
                item13=host.SCOPE,seal=host.SEAL,truth_join=False,phase_permit=False)
def approval(p,h):
    path=Path(p).resolve(strict=True)
    need(path.parent==kit.O and path.suffix=='.md')
    doc=desk.exact(path,h).decode('utf8')
    claims=path.with_name('CLAIMS_'+path.stem+'.txt').read_text('utf8').splitlines()
    need('draft sha256 after fill: '+h in claims and claims[-1]=='RESULT: PASS')
    for item in (ISSUE,H(Path(__file__).read_bytes()),ZIP,MAN,BODY,host.ACCEPTED,host.SEAL,host.SCOPE,host.CHECK):
        need(item in doc)
    return ticket(h)
def render(t,payload,accepted):
    need(H(payload)==ZIP and H(accepted)==host.ACCEPTED and pack(t)==pack(ticket(t['grant'])))
    source=desk.exact(D/'put241.py',BODY)
    # Bash builtin writes a single archive to stdin. No temporary staging file or SSH credential is packaged.
    code='\n'.join(['import base64,sys,hashlib', 'try:',
        '    raw='+repr(source),'    bits='+repr(accepted),'    t='+repr(t),
        '    if hashlib.sha256(raw).hexdigest()!=t["program"]:raise ValueError()',
        '    m={}','    exec(compile(raw,"put241.py","exec"),m)',
        '    out=m["run"](t,base64.b64decode(sys.stdin.buffer.read(),validate=True),bits)',
        '    sys.stdout.buffer.write(m["pack"](out)+b"\\n")',
        'except BaseException:','    print("HOLD",flush=True)','    sys.exit(1)'])
    compile(code,'<software-only>','exec')
    header='set -euo pipefail\numask 077\nulimit -c 0\nexport CUDA_VISIBLE_DEVICES=""\n'
    body="builtin printf '%s' '"+base64.b64encode(payload).decode('ascii')+"' | "+host.PY+' -IB -c '+shlex.quote(code)+'\n'
    script=(header+body).encode('ascii')
    wrapper=module(SSH,desk.SSH)
    need(not wrapper.DENY.search(script.decode()) and not wrapper.RM.findall(script.decode()))
    return script
def prepare(t,b):
    need(not os.path.lexists(I))
    I.mkdir()
    desk.put(I/'ticket.json',pack(t))
    desk.put(I/'request.sh',b)
    print('one installation prepared',ISSUE,H(b))
def checked(raw,t,payload):
    y=desk.obj(raw)
    need(raw==pack(y)+b'\n' and set(y)=={'ticket','reservation','host','status','files','directories','logical_bytes',
                                      'allocated_bytes','check','extra','completed_ns','done'})
    need(pack(t)==pack(y['ticket']) and y['host']==host.HOST and y['status']=='SOFTWARE_ONLY')
    files,_=host.unpack(payload)
    dirs=set(str(p) for n in files for p in host.PurePosixPath(n).parents if str(p)!='.')
    need(y['files']==len(files)==71 and y['logical_bytes']==sum(map(len,files.values())) and y['directories']==len(dirs))
    need(type(y['allocated_bytes']) is int and y['allocated_bytes']>0)
    need(set(y['extra'])==set(host.EXTRA))
    for k,v in y['extra'].items():
        if k!=host.EXTRA[-1] or v is not None:desk.pin(v)
    expected=dict(inventory_sha256=None,models_installed=True,meter_sha256=host.CHECK)
    env=desk.obj(files['config/environment.json'])
    c=y['check']
    need(type(c['measured_ns']) is type(y['completed_ns']) is int and y['completed_ns']>=c['measured_ns']>1797913055584047000)
    need(pack(c)==pack(dict(status='SOFTWARE_MATCHED',host=host.HOST,accepted=host.ACCEPTED,expected_sha256=H(pack(expected)),
          code=54,assets=64,runtime_files=796,e_files=7,packages=166,exe_sha256=env['exe_sha256'],recordset=env['recordset'],
          measured_ns=c['measured_ns'])))
    done=y.pop('done')
    need(desk.pin(y['reservation'])!=done and done==H(pack(y)))
    return dict(y,done=done)
def accept(t,b,n,h,payload):
    need(n>10444 and I.resolve(strict=True)==I and (I/'ticket.json').read_bytes()==pack(t) and (I/'request.sh').read_bytes()==b)
    desk.put(I/'accept.reserved',pack(dict(n=n,stdout_sha256=desk.pin(h),ticket_sha256=H(pack(t)))))
    raw,meta,m=desk.admin(n,H(b),h)
    y=checked(raw,t,payload)
    result=pack(dict(result=y,ssh_meta=meta,n=n,stdout_sha256=h,request_sha256=H(b),end=m['end'],exit_code=m['rc']))
    desk.put(I/'accepted.json',result)
    print('software receipt accepted',n,H(result))
def main(a):
    need(sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode and not sys.flags.optimize)
    pay,acc=verify()
    if a==['verify']:return
    need((len(a)==3 and a[0]=='prepare') or (len(a)==5 and a[0]=='accept'))
    t=approval(a[1],a[2])
    b=render(t,pay,acc)
    if a[0]=='prepare':prepare(t,b)
    else:accept(t,b,int(a[3]),a[4],pay)
if __name__=='__main__':main(sys.argv[1:])
