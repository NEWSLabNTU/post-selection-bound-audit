"""Separate CL1313 public sample only. No bridge, data, filesystem writes or issued registry."""
import sys,pwd,socket,signal
signal.alarm(75)
resource.setrlimit(resource.RLIMIT_CORE,(0,0))
source=sys.argv[1]=='118'
name='newslab-118-server' if source else 'newslab-server-241'
need(socket.gethostname()==name and pwd.getpwuid(os.getuid()).pw_name=='thsxw' and os.getuid()==1000090)
spec=dict(profile='DenseTNT-CL1313-LabDrive-public-sample',pair=sys.argv[2],seed=0,limits=[4096,4096],seconds=60)
offer=Offer(spec,source)
end=time.time()+60
io=Stream(sys.stdin.buffer,sys.stdout.buffer,end)
vault=Vault(io,source,spec['pair'],end,True)
io.send(dict(host=name,user='thsxw',public=offer.public),8192,end)
ep=offer.open_once(io.receive(8192,end),vault)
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
io.send(dict(drive=vault.finish(),channel=ep.channel,ciphertext=ep.finish(),bytes=len(msg),payload=sha(msg),ack=sha(receipt)),8192,end)
