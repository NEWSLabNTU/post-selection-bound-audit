import signal,socket,pwd,sys
signal.alarm(95)
sys.path.append('/usr/lib/python3/dist-packages')
"""CL1313 two authenticated SSH sessions joined by anonymous PC pipes. Public offers travel only over the original authenticated administration links."""
import datetime, hashlib, json, os, re, resource, ssl, struct, time
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import NameOID

def require(ok):
    if not ok: raise ValueError('HOLD')

def wire(x):
    return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()

def sha(b):return hashlib.sha256(b).hexdigest()

class CipherStream:
    """Only encoded TLS records cross the dedicated descriptors. No network sockets."""
    def __init__(self,ctx,source,rx,tx,deadline):
        require(rx!=tx and min(rx,tx)>2)
        self.rx,self.tx,self.end=rx,tx,deadline
        self.input,self.output=ssl.MemoryBIO(),ssl.MemoryBIO()
        self.tls=ctx.wrap_bio(self.input,self.output,server_side=not source)
        self.drive(self.tls.do_handshake)
    def flush(self):
        while self.output.pending:
            v=memoryview(self.output.read(65536))
            while v:
                n=os.write(self.tx,v)
                require(n>0)
                v=v[n:]
    def drive(self,fn,*args):
        while True:
            require(time.monotonic()<self.end)
            try:
                result=fn(*args)
            except ssl.SSLWantReadError:
                self.flush()
                block=os.read(self.rx,65536)
                require(block and self.input.write(block)==len(block))
                continue
            self.flush()
            return result
    def sendall(self,data):
        v=memoryview(data)
        while v:
            n=self.drive(self.tls.write,v[:65536])
            require(n>0)
            v=v[n:]
    def recv(self,n):return self.drive(self.tls.read,n)
    def close(self):
        for name in ('tx','rx'):
            fd=getattr(self,name)
            if fd is not None:
                setattr(self,name,None)
                os.close(fd)
    def finish(self):
        self.drive(self.tls.unwrap)
        require(self.input.pending==self.output.pending==0)
        self.close()

class Offer:
    def __init__(self, *, source, identities, pair, seed, limits, seconds):
        require(type(source) is bool and type(seed) is int and re.fullmatch('[a-f0-9]{64}',pair))
        require(identities==['arm-a100','newslab-server-241'])
        require(type(seconds) is int and 0<seconds<=86400)
        require(len(limits)==2 and all(type(n) is int and n>0 for n in limits))
        require(resource.getrlimit(resource.RLIMIT_CORE)[0]==0 and 'SSLKEYLOGFILE' not in os.environ)
        self.spec=dict(hosts=identities,route="pc-pipes-tls13",pair=pair,seed=seed,limits=list(limits),seconds=seconds)
        self.source=source
        self.used=False
        self.end=time.monotonic()+seconds
        self.key=ec.generate_private_key(ec.SECP256R1())
        name=x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,sha(wire([self.spec,source])))])
        now=datetime.datetime.utcnow()
        cert=(x509.CertificateBuilder().subject_name(name).issuer_name(name)
              .public_key(self.key.public_key()).serial_number(x509.random_serial_number())
              .not_valid_before(now-datetime.timedelta(minutes=2))
              .not_valid_after(now+datetime.timedelta(seconds=seconds))
              .add_extension(x509.BasicConstraints(ca=False,path_length=None),critical=True)
              .sign(self.key,hashes.SHA256()))
        self.public=dict(spec=self.spec,source=source,der=cert.public_bytes(serialization.Encoding.DER).hex())
        ctx=ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT if source else ssl.PROTOCOL_TLS_SERVER)
        ctx.minimum_version=ctx.maximum_version=ssl.TLSVersion.TLSv1_3
        ctx.check_hostname=False
        ctx.verify_mode=ssl.CERT_REQUIRED
        ctx.options|=ssl.OP_NO_TICKET
        if not source:ctx.num_tickets=0
        fd=os.memfd_create('session',os.MFD_CLOEXEC)
        try:
            with os.fdopen(fd,'wb',closefd=False) as f:
                f.write(cert.public_bytes(serialization.Encoding.PEM))
                f.write(self.key.private_bytes(serialization.Encoding.PEM,serialization.PrivateFormat.PKCS8,serialization.NoEncryption()))
            ctx.load_cert_chain('/proc/self/fd/'+str(fd))
        finally:os.close(fd)
        self.ctx=ctx

    def connect_once(self, authenticated_peer, rx, tx):
        require(not self.used)
        self.used=True
        peer=authenticated_peer
        require(peer['source'] is (not self.source) and wire(peer['spec'])==wire(self.spec))
        der=bytes.fromhex(peer['der'])
        require(peer['der']!=self.public['der'])
        self.ctx.load_verify_locations(cadata=der)
        values=[self.public,peer] if self.source else [peer,self.public]
        channel=sha(wire(values))
        self.ctx.set_alpn_protocols([channel])
        sock=CipherStream(self.ctx,self.source,rx,tx,self.end)
        try:
            require(sock.tls.version()=='TLSv1.3' and not sock.tls.session_reused and sock.tls.selected_alpn_protocol()==channel)
            require(sock.tls.getpeercert(binary_form=True)==der)
            tag=bytes.fromhex(channel)
            sock.sendall(tag)
            require(exact(sock,32)==tag)
            return Endpoint(self,sock,channel,x509.load_der_x509_certificate(der).public_key())
        except BaseException:
            sock.close()
            raise

def exact(sock,n):
    buf=bytearray()
    while len(buf)<n:
        part=sock.recv(n-len(buf))
        require(part)
        buf.extend(part)
    return bytes(buf)

class Incoming:
    def __init__(self,e,limit):
        self.e,self.limit,self.left,self.eof=e,limit,0,False
    def read(self,n):
        require(type(n) is int and n>0)
        if self.eof:return b''
        self.e.timeout()
        if not self.left:
            self.left=struct.unpack('>I',exact(self.e.sock,4))[0]
            require(self.left<=min(1048576,self.limit))
            if not self.left:
                self.eof=True
                return b''
        data=exact(self.e.sock,min(n,self.left))
        self.left-=len(data)
        self.limit-=len(data)
        return data

class Outgoing:
    def __init__(self,e,limit):
        self.e,self.limit,self.closed=e,limit,False
    def write(self,b):
        require(not self.closed and 0<len(b)<=self.limit)
        v=memoryview(b)
        for i in range(0,len(v),1048576):
            self.e.timeout()
            chunk=v[i:i+1048576]
            self.e.sock.sendall(struct.pack('>I',len(chunk)))
            self.e.sock.sendall(chunk)
        self.limit-=len(b)
        return len(b)
    def flush(self):require(not self.closed)
    def close(self):
        require(not self.closed)
        self.e.timeout()
        self.e.sock.sendall(bytes(4))
        self.closed=True

class Endpoint:
    def __init__(self,offer,sock,channel,peer):
        self.o,self.sock,self.channel,self.peer=offer,sock,channel,peer
        i=int(offer.source)
        self.incoming=Incoming(self,offer.spec['limits'][i])
        self.outgoing=Outgoing(self,offer.spec['limits'][1-i])
    def timeout(self):
        t=self.o.end-time.monotonic()
        require(t>0)

    def authenticated_pair(self,pair,seed,source):
        self.timeout()
        return (pair==self.o.spec['pair'] and seed==self.o.spec['seed'] and source is self.o.source)
    def sign(self,msg):
        return self.o.key.sign(bytes.fromhex(self.channel)+msg,ec.ECDSA(hashes.SHA256()))
    def verify_peer(self,msg,sig):
        self.peer.verify(sig,bytes.fromhex(self.channel)+msg,ec.ECDSA(hashes.SHA256()))
        return True
    def finish(self):
        require(self.incoming.eof and self.outgoing.closed and not self.sock.tls.pending())
        self.timeout()
        self.sock.finish()

def administrative(x):
    line=wire(x)+b'\n'
    require(os.write(2,line)==len(line))
def sample():
    _,role,session=sys.argv
    names=['arm-a100','newslab-server-241']
    source=role=='export'
    require(role in ('export','receive') and socket.gethostname()==names[0 if source else 1])
    require(os.getuid()==os.geteuid()==1000090 and pwd.getpwuid(os.getuid()).pw_name=='thsxw')
    require(os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    offer=Offer(source=source,identities=names,pair=session,seed=0,limits=[4096,66],seconds=90)
    who=dict(role=role,pid=os.getpid(),uid=os.getuid(),host=socket.gethostname(),session=session)
    administrative(dict(identity=who,offer=offer.public,at=time.time_ns()))
    line=bytearray()
    while len(line)<8192:
        b=os.read(3,1)
        require(b)
        if b==b'\n':break
        line+=b
    peer=json.loads(line)
    ep=offer.connect_once(peer,3,4)
    require(ep.authenticated_pair(session,0,source))
    data=hashlib.shake_256(b'CL1313 PUBLIC ONLY'+bytes.fromhex(session)).digest(4096)
    mark=bytes.fromhex(sha(data))
    def get(n):
        b=bytearray()
        while len(b)<n:
            part=ep.incoming.read(n-len(b))
            require(part)
            b+=part
        return bytes(b)
    if source:
        require(get(33)==b'R'+mark)
        ep.outgoing.write(data)
        ep.outgoing.close()
        require(get(33)==b'A'+mark and ep.incoming.read(1)==b'')
    else:
        ep.outgoing.write(b'R'+mark)
        require(get(4096)==data and ep.incoming.read(1)==b'')
        ep.outgoing.write(b'A'+mark)
        ep.outgoing.close()
    ep.finish()
    administrative(dict(identity=who,at=time.time_ns(),channel=ep.channel,sample=sha(data),ack=True,closed=True))
try:sample()
except BaseException:os._exit(48)
