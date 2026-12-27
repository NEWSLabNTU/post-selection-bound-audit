"""Public sample only. Write sealed sample, ACK, close records and empty markers under DenseTNT_AB."""
import sys,pwd,socket,signal
signal.alarm(75)
resource.setrlimit(resource.RLIMIT_CORE,(0,0))
source=sys.argv[1]=='118'
name='newslab-118-server' if source else 'newslab-server-241'
need(socket.gethostname()==name and pwd.getpwuid(os.getuid()).pw_name=='thsxw' and os.getuid()==1000090)
spec=dict(profile='DenseTNT-CL1313-LabDrive-detached-public-sample',pair=sys.argv[2],seed=0,limits=[4096,4096],seconds=60)
offer=Offer(spec,source)
end=time.time()+60
io=Stream(sys.stdin.buffer,sys.stdout.buffer,end)
io.send(dict(host=name,user='thsxw',public=offer.public),8192,end)
peer=io.receive(8192,end)
def exchange():
    vault=Vault(source,spec['pair'],end,True)
    ep=offer.open_once(peer,vault)
    msg=b'DenseTNT CL1313 public sample only\n'
    receipt=b'ack '+hashlib.sha256(msg).hexdigest().encode()
    def emit(body,close):
        ep.outgoing.write(body+ep.sign(body))
        ep.outgoing.flush()
        if close:ep.outgoing.close()
    def accept(body,close):
        b=ep.incoming.read(len(body)+64)
        need(b[:-64]==body and ep.verify_peer(body,b[-64:]))
        if close:need(ep.incoming.read(1)==b'')
    if source:
        accept(b'ready',False)
        emit(msg,True)
        accept(receipt,True)
    else:
        emit(b'ready',False)
        accept(msg,True)
        emit(receipt,True)
    summary=vault.close_pair(ep,sha(receipt))
    summary.update(bytes=len(msg),payload=sha(msg))
    return summary

# The original SSH parent reports real child status. Data and ACK need no SSH pipe after peer pinning.
rd,wr=os.pipe()
pid=os.fork()
if pid==0:
    os.setsid()
    os.close(rd)
    with open('/dev/null','r+b',buffering=0) as dev:
        for i in (0,1,2):os.dup2(dev.fileno(),i)
    signal.alarm(65)
    try:
        b=wire(exchange())
        need(len(b)<4096 and os.write(wr,b)==len(b))
    except BaseException as err:
        import traceback
        detail=[(x.name,x.lineno) for x in traceback.extract_tb(err.__traceback__)]
        os.write(wr,wire([type(err).__name__,detail]))
        os._exit(1)
    os._exit(0)
os.close(wr)
who,status=os.waitpid(pid,0)
result=json.loads(os.read(rd,4096))
if status!=0:raise RuntimeError(result)
need(who==pid and status==0)
io.send(result,8192,end)
