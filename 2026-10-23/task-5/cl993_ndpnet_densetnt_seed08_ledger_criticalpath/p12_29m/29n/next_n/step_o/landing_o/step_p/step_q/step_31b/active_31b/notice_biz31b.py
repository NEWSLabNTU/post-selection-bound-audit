"""A single read of the original PC issuance record, no remote access or PID check."""
import contextlib,sys,datetime,hashlib,json,io
from pathlib import Path
D=Path(__file__).resolve().parent
W=D.parent/'work'
G='dd03791fbece2616ef646a6f5995a6d34f46b5405369010c1a79ae108d50aa22'
def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok):
    if not ok:raise ValueError('notice')
def main():
    need(Path.cwd()==D.parents[9] and sha(Path(__file__).read_bytes())==sys.argv[1])
    need(sys.flags.isolated and sys.dont_write_bytecode and sys.flags.utf8_mode)
    for name,pin in [["private_o.py","d8fc4ff65da2cbff56730319242817fa1a161c80b6bd42d905f4da5fb4b758aa"],["seal_o.py","fcf6cec345843e65ff4077a93711548255cbe2fd92c1a63950f7c37dc5fb505f"],["custody_o.py","cb8a653ad2021e064ca927bde8e703f4ec7273b46ce5f344f3da9f1f3f6d4978"],["journal_o.py","e2c855c132d31e96eb197880065341ab8e0a46dfdac000a69856e7c27e08e068"]]:
        need((W/name).resolve()==W/name and sha((W/name).read_bytes())==pin)
    sys.path.insert(0,str(W))
    import custody_o as x
    p,j=x.p,x.j
    need(p.D==W and j.DOMAIN=='P12_DT_31B_AUDIT01')
    u=p.s.owner()
    with p.chain(u) as (root,seq):
        # Do not take the running foreground's prepared.json lock or inspect its processes.
        issued=x.read(root,u,'issued2.json')
        reg=x.read(root,u,'registration2.json')
        request=x.read(root,u,'CONTROL_AND_RUN.sh')
        k=j.key(2,'P12_DT_31B01','control-supervise')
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
print('P12_DT_31B01 2 wrapper request exact observed=True expected=True',when,'pending at check',pending,'server start not inferred')
