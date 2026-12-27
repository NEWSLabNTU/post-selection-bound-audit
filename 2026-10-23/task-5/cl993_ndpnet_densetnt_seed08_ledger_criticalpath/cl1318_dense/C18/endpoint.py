"""Original hosts only. Appended to pinned sealed + relay in the public check.
No path, key, ledger, or reading argument. Whole-channel authentication and EOF."""
import sys,pwd,socket,signal

def check_public():
    signal.alarm(75)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    _,host,pair=sys.argv
    need(host in ('118','241') and len(pair)==64 and bytes.fromhex(pair).hex()==pair)
    src=host=='118'
    name='newslab-118-server' if src else 'newslab-server-241'
    role='B2-private-link' if src else 'table-consumer'
    need(socket.gethostname()==name and os.getuid()==os.geteuid()==1000090)
    need(pwd.getpwuid(os.getuid()).pw_name=='thsxw' and os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    spec=dict(profile='DenseTNT-C18-public-pc-memory',pair=pair,seed=0,limits=[4096,4096],seconds=60)
    offer=Offer(spec,src)
    end=time.time()+60
    io=Stream(sys.stdin.buffer,sys.stdout.buffer,end)
    who=dict(host=name,user='thsxw',uid=1000090,role=role,pid=os.getpid(),direct=False)
    io.send(dict(identity=who,public=offer.public),8192,end)
    ep=offer.open_once(io.receive(8192,end),io)
    need(ep.authenticated_pair(pair,0,src))
    def emit(b,last):
        ep.outgoing.write(b+ep.sign(b))
        if last: ep.outgoing.close()
        else: ep.outgoing.flush()
    def accept(b,last):
        v=ep.incoming.read(len(b)+64)
        need(v[:-64]==b and ep.verify_peer(b,v[-64:]))
        if last:need(ep.incoming.read(1)==b'')
    msg=b'DenseTNT CL1318 C public check only\n'
    ack=b'ack '+sha(msg).encode()
    if src:
        accept(b'ready',False)
        emit(msg,True)
        accept(ack,True)
    else:
        emit(b'ready',False)
        accept(msg,True)
        emit(ack,True)
    digests=ep.finish()
    need(sys.stdin.buffer.read(1)==b'' and time.monotonic()<offer.expiry)
    done=dict(identity=who,channel=ep.channel,ciphertext=digests,size=len(msg),
              payload=sha(msg),ack=sha(ack),authenticated_eof=True,stdin_eof=True)
    io.send(done,8192,end)

try:check_public()
except BaseException:os._exit(48)
