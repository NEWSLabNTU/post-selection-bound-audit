"""A single read of the original PC issuance record, no remote access or PID check."""
import contextlib,sys,datetime,hashlib,json,io
from pathlib import Path
D=Path(__file__).resolve().parent
W=D.parent/'work'
G='5bf7dffa8c9f0faca5ba7ea73039c9e9069efa52e7b59813b28f77671c90d607'
def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok):
    if not ok:raise ValueError('notice')
def main():
    need(Path.cwd()==D.parents[9] and sha(Path(__file__).read_bytes())==sys.argv[1])
    need(sys.flags.isolated and sys.dont_write_bytecode and sys.flags.utf8_mode)
    for name,pin in [["private_o.py","9b65ba396ff4473bbb4746ec92d59c428eaa6717abcad44d0291b23767c2e648"],["seal_o.py","fe74fcf5e88c0795619c76c046a1212dacb205779e43de1089497c29604837ea"],["custody_o.py","52a6c25112e23a5a8dbfaaabd1d4c632a3171ec9dfa20e1584c6d8eef7d38358"],["journal_o.py","fe69abb209e625991177bec78e8fa57d546d190c0aa8f059be23f71fe16d249e"]]:
        need((W/name).resolve()==W/name and sha((W/name).read_bytes())==pin)
    sys.path.insert(0,str(W))
    import custody_o as x
    p,j=x.p,x.j
    need(p.D==W and j.DOMAIN=='P12_DT_31B_AUDIT03')
    u=p.s.owner()
    with p.chain(u) as (root,seq):
        # Do not take the running foreground's prepared.json lock or inspect its processes.
        issued=x.read(root,u,'issued2.json')
        reg=x.read(root,u,'registration2.json')
        request=x.read(root,u,'CONTROL_AND_RUN.sh')
        k=j.key(2,'P12_DT_31B03','control-supervise')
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
print('P12_DT_31B03 2 wrapper request exact observed=True expected=True',when,'pending at check',pending,'server start not inferred')
