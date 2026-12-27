"""Single stream per reviewed endpoint pair. Public offers travel only over the original authenticated administration links."""
import datetime, hashlib, ipaddress, json, os, re, resource, socket, ssl, struct, time
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import NameOID

def require(ok):
    if not ok: raise ValueError('HOLD')

def wire(x):
    return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()

def sha(b):return hashlib.sha256(b).hexdigest()

class Offer:
    def __init__(self, *, source, addresses, port, pair, seed, limits, seconds):
        require(type(source) is bool and type(seed) is int and re.fullmatch('[a-f0-9]{64}',pair))
        require(len(addresses)==2 and addresses[0]!=addresses[1])
        for ip in addresses:
            addr=ipaddress.IPv4Address(ip)
            require(str(addr)==ip and addr.is_private and not addr.is_loopback and not addr.is_unspecified)
        require(type(port) is int and 1024<=port<=65535 and type(seconds) is int and 0<seconds<=86400)
        require(len(limits)==2 and all(type(n) is int and n>0 for n in limits))
        require(resource.getrlimit(resource.RLIMIT_CORE)[0]==0 and 'SSLKEYLOGFILE' not in os.environ)
        self.spec=dict(ips=list(addresses),port=port,pair=pair,seed=seed,limits=list(limits),seconds=seconds)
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

    def connect_once(self, authenticated_peer, on_listening):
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
        a,b=self.spec['ips']
        port=self.spec['port']
        with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as raw:
            raw.settimeout(min(90,self.end-time.monotonic()))
            if self.source:
                raw.bind((a,0))
                raw.connect((b,port))
                conn=raw
            else:
                raw.bind((b,port))
                raw.listen(1)
                on_listening(channel)
                conn,addr=raw.accept()
                raw.close()
                require(addr[0]==a)
            with conn:
                conn.settimeout(min(30,self.end-time.monotonic()))
                sock=self.ctx.wrap_socket(conn,server_side=not self.source,suppress_ragged_eofs=False)
        try:
            require(sock.version()=='TLSv1.3' and not sock.session_reused and sock.selected_alpn_protocol()==channel)
            require(sock.getpeercert(binary_form=True)==der)
            require(sock.getpeername()[0]==(b if self.source else a))
            require(sock.getsockname()[0]==(a if self.source else b))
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
        self.sock.settimeout(t)
    def authenticated_pair(self,pair,seed,source):
        self.timeout()
        return (pair==self.o.spec['pair'] and seed==self.o.spec['seed'] and source is self.o.source)
    def sign(self,msg):
        return self.o.key.sign(bytes.fromhex(self.channel)+msg,ec.ECDSA(hashes.SHA256()))
    def verify_peer(self,msg,sig):
        self.peer.verify(sig,bytes.fromhex(self.channel)+msg,ec.ECDSA(hashes.SHA256()))
        return True
    def finish(self):
        require(self.incoming.eof and self.outgoing.closed and not self.sock.pending())
        self.timeout()
        self.sock.unwrap().close()
