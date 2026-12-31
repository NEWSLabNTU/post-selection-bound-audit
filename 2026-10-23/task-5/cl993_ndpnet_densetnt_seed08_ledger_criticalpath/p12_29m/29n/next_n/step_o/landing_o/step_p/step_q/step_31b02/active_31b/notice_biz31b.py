"""A single read of the original PC issuance record, no remote access or PID check."""
import contextlib,sys,datetime,hashlib,json,io
from pathlib import Path
D=Path(__file__).resolve().parent
W=D.parent/'work'
G='ffc63c100d8daf24570056f03eb84c17b57a774a0016be21f06f3445dd3ba900'
def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok):
    if not ok:raise ValueError('notice')
def main():
    need(Path.cwd()==D.parents[9] and sha(Path(__file__).read_bytes())==sys.argv[1])
    need(sys.flags.isolated and sys.dont_write_bytecode and sys.flags.utf8_mode)
    for name,pin in [["private_o.py","882377793d0d30fa257d5ceda589b4dea15730c65bd3c8754bb68af8d9182fc9"],["seal_o.py","df87bb98ffad275a8eaff5dbe9d942d1c2e253ac3878b4fc94d995014ff30cba"],["custody_o.py","dcec562494eca3b640cc1568f0a1e26b7897dd7719615cfddd82991311a309f3"],["journal_o.py","0705aa7b747625a9c7fbbc24d8c50cb2b572d5bb248d7445b8bf3ff10fa5f2ea"]]:
        need((W/name).resolve()==W/name and sha((W/name).read_bytes())==pin)
    sys.path.insert(0,str(W))
    import custody_o as x
    p,j=x.p,x.j
    need(p.D==W and j.DOMAIN=='P12_DT_31B_AUDIT02')
    u=p.s.owner()
    with p.chain(u) as (root,seq):
        # Do not take the running foreground's prepared.json lock or inspect its processes.
        issued=x.read(root,u,'issued2.json')
        reg=x.read(root,u,'registration2.json')
        request=x.read(root,u,'CONTROL_AND_RUN.sh')
        k=j.key(2,'P12_DT_31B02','control-supervise')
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
print('P12_DT_31B02 2 wrapper request exact observed=True expected=True',when,'pending at check',pending,'server start not inferred')
