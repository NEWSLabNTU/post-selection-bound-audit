"""A single read of the original PC issuance record, no remote access or PID check."""
import contextlib,sys,datetime,hashlib,json,io
from pathlib import Path
D=Path(__file__).resolve().parent
W=D.parent/'work'
G='e95d889f63fdba8594a332c6179ffc037675b65c5ceff40284acddc0d45611b2'
def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok):
    if not ok:raise ValueError('notice')
def main():
    need(Path.cwd()==D.parents[9] and sha(Path(__file__).read_bytes())==sys.argv[1])
    need(sys.flags.isolated and sys.dont_write_bytecode and sys.flags.utf8_mode)
    for name,pin in [["private_o.py","5480049a80040ffd4ac63eb949f7df22c735a55db87ff2945c9653cc7bcd39a5"],["seal_o.py","9e6d534492aeab70fac854333e3e9a9f8e730ae0f329571e62719c35c0a1fe88"],["custody_o.py","637d2c66f960b553b9ea70336f37562cdcc80482c78060c4c496b62dd5f90705"],["journal_o.py","7241c35ee97e1f6dfd314519cc8091292e636420685905f3a65b4fe51b1e432b"]]:
        need((W/name).resolve()==W/name and sha((W/name).read_bytes())==pin)
    sys.path.insert(0,str(W))
    import custody_o as x
    p,j=x.p,x.j
    need(p.D==W and j.DOMAIN=='P12_DT_29Q_AUDIT05')
    u=p.s.owner()
    with p.chain(u) as (root,seq):
        # Do not take the running foreground's prepared.json lock or inspect its processes.
        issued=x.read(root,u,'issued2.json')
        reg=x.read(root,u,'registration2.json')
        request=x.read(root,u,'CONTROL_AND_RUN.sh')
        k=j.key(2,'P12_DT_29Q05','control-supervise')
        need(issued==j.wire(dict(key=k,release=G,request=sha(request),wrapper=j.BASE,timeout=172800)))
        a=json.loads(reg)
        need(j.wire(a)==reg and a['order']==G and a['binding']['key']==k and a['binding']['request']==sha(request))
        folder=root/'ssh_log'/j.serial(2)
        with x.inherited(folder,u,True),x.inherited(folder/'request.txt',u,False):
            need((folder/'request.txt').read_bytes()==j.win(request))
            stamp=(folder/'request.txt').stat().st_mtime_ns
            pending=not ((root/'wait2.json').exists() or (folder/'meta.json').exists())
    return datetime.datetime.fromtimestamp(stamp/10**9,datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='milliseconds'),pending
try:
    with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
        when,pending=main()
except BaseException as exc:
    print('LOCAL ADMIN STATUS UNKNOWN',type(exc).__name__)
    sys.exit(1)
print('P12_DT_29Q05 2 wrapper request exact observed=True expected=True',when,'pending at check',pending,'server start not inferred')
