"""A single read of the original PC issuance record, no remote access or PID check."""
import contextlib,sys,datetime,hashlib,json,io
from pathlib import Path
D=Path(__file__).resolve().parent
W=D.parent/'work'
G='a69d760d630416e230055f0699da80316cc7971faa175254565421b57af137c0'
def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok):
    if not ok:raise ValueError('notice')
def main():
    need(Path.cwd()==D.parents[9] and sha(Path(__file__).read_bytes())==sys.argv[1])
    need(sys.flags.isolated and sys.dont_write_bytecode and sys.flags.utf8_mode)
    for name,pin in [["private_o.py","9d355a29621cb6b893c4f2cf8fe24ef16c5cb1bbea09aeed26893097a6732a81"],["seal_o.py","47d196d8cdacad58df7effa4abf5e46dd507fe25cf124010e46c8e702fba911b"],["custody_o.py","6a4fd08e13a7baaf5a84f864906be0c4d24ebd75db52bd51b2b492bec9e2412e"],["journal_o.py","93639411884a996c982759b963af1931b52080e6dfa723f3b9bad07688ecf0c4"]]:
        need((W/name).resolve()==W/name and sha((W/name).read_bytes())==pin)
    sys.path.insert(0,str(W))
    import custody_o as x
    p,j=x.p,x.j
    need(p.D==W and j.DOMAIN=='P12_DT_30A_AUDIT01')
    u=p.s.owner()
    with p.chain(u) as (root,seq):
        # Do not take the running foreground's prepared.json lock or inspect its processes.
        issued=x.read(root,u,'issued2.json')
        reg=x.read(root,u,'registration2.json')
        request=x.read(root,u,'CONTROL_AND_RUN.sh')
        k=j.key(2,'P12_DT_30A01','control-supervise')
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
print('P12_DT_30A01 2 wrapper request exact observed=True expected=True',when,'pending at check',pending,'server start not inferred')
