"""CL1313 DenseTNT. Endpoint-only key material. Peer public keys MUST arrive over the original pinned administrative sessions."""
import hashlib,json,os,resource,struct,time
from cryptography.hazmat.primitives.asymmetric import x25519,ed25519
from cryptography.hazmat.primitives.serialization import Encoding,PublicFormat
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def need(ok):
    if not ok:raise ValueError('HOLD')
def wire(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def public(k):return k.public_key().public_bytes(Encoding.Raw,PublicFormat.Raw).hex()
BLOCK=1048576
# Independent directional keys. Each clear header (payload length, phase, counter)
# is authenticated. Empty records end ready (1) or close the direction (2).
HEADER=struct.Struct('>IBQ')
class Offer:
    def __init__(self,spec,source):
        need(resource.getrlimit(resource.RLIMIT_CORE)[0]==0 and 'SSLKEYLOGFILE' not in os.environ)
        need(type(source) is bool and type(spec['seconds']) is int and 0<spec['seconds']<=86400)
        self.expiry=time.monotonic()+spec['seconds']
        self.key=x25519.X25519PrivateKey.generate()
        self.signer=ed25519.Ed25519PrivateKey.generate()
        self.public=dict(source=source,spec=spec,keys=public(self.key)+public(self.signer))
        self.used=False
    def open_once(self,peer,stream):
        need(not self.used)
        self.used=True
        a=self.public
        need(set(peer)==set(a) and peer['source'] is (not a['source']) and wire(a['spec'])==wire(peer['spec']))
        need(len(peer['keys'])==128 and bytes.fromhex(peer['keys']).hex()==peer['keys'])
        need(len({x['keys'][j:j+64] for x in (a,peer) for j in (0,64)})==4)
        ordered=[a,peer] if a['source'] else [peer,a]
        tag=sha(wire(ordered))
        pk=bytes.fromhex(peer['keys'])
        shared=self.key.exchange(x25519.X25519PublicKey.from_public_bytes(pk[:32]))
        keys=HKDF(algorithm=hashes.SHA256(),length=64,salt=bytes.fromhex(tag),
                  info=b'DenseTNT-CL1313-pc-memory-v1').derive(shared)
        self.key=None
        return Endpoint(self,tag,keys,ed25519.Ed25519PublicKey.from_public_bytes(pk[32:]),stream)

class Pipe:
    def __init__(self,ep,key,index):
        self.ep,self.box,self.direction=ep,AESGCM(key),index
        self.left=ep.offer.public['spec']['limits'][index]
        self.n=0
        self.closed=False
        self.ready=False
        self.buf=bytearray()
        self.h=hashlib.sha256()
    def check(self,size,kind):
        need(not self.closed and self.n<100000 and time.monotonic()<self.ep.offer.expiry)
        if kind==0:need(0<size<=min(self.left,BLOCK))
        else:
            need(size==0 and kind in (1,2))
            if kind==1:
                need(self.direction==1 and not self.ready)
                self.ready=True
            else:
                need(self.direction==0 or self.ready)
                self.closed=True
        self.left-=size
        self.n+=1
    def aad(self,head):return bytes.fromhex(self.ep.channel)+bytes([self.direction])+head
    def emit(self,data,kind):
        head=HEADER.pack(len(data),kind,self.n)
        nonce=self.n.to_bytes(12,'big')
        self.check(len(data),kind)
        frame=head+self.box.encrypt(nonce,bytes(data),self.aad(head))
        self.ep.stream.put(frame)
        self.h.update(frame)
    def write(self,data):
        need(data and not self.closed and len(data)+len(self.buf)<=self.left)
        self.buf.extend(data)
        while len(self.buf)>=BLOCK:
            self.emit(self.buf[:BLOCK],0)
            del self.buf[:BLOCK]
        return len(data)
    def flush(self):
        need(not self.closed)
        if self.buf:
            self.emit(self.buf,0)
            self.buf.clear()
        if self.direction==1 and not self.ready:self.emit(b'',1)
    def close(self):
        self.flush()
        self.emit(b'',2)
    def pull(self):
        head=self.ep.stream.get(HEADER.size)
        n,kind,i=HEADER.unpack(head)
        need(i==self.n)
        self.check(n,kind)
        ct=self.ep.stream.get(n+16)
        data=self.box.decrypt(i.to_bytes(12,'big'),ct,self.aad(head))
        self.h.update(head+ct)
        self.buf.extend(data)
        return kind
    def read(self,n):
        need(n>0)
        if not self.buf and not self.closed:
            need(self.pull()!=1)
        out=bytes(self.buf[:n])
        del self.buf[:n]
        if out and not self.buf and self.direction==1 and not self.ready:need(self.pull()==1)
        return out

class Endpoint:
    def __init__(self,offer,tag,keys,peer,stream):
        self.offer,self.channel,self.peer,self.stream=offer,tag,peer,stream
        self.pipes=[Pipe(self,keys[i*32:i*32+32],i) for i in (0,1)]
        self.incoming=self.pipes[int(offer.public['source'])]
        self.outgoing=self.pipes[int(not offer.public['source'])]
    def authenticated_pair(self,pair,seed,source):
        a=self.offer.public
        return source is a['source'] and pair==a['spec']['pair'] and seed==a['spec']['seed']
    def sign(self,msg):return self.offer.signer.sign(bytes.fromhex(self.channel)+msg)
    def verify_peer(self,msg,sig):
        self.peer.verify(sig,bytes.fromhex(self.channel)+msg)
        return True
    def finish(self):
        need(time.monotonic()<self.offer.expiry and all(p.closed and not p.buf for p in self.pipes))
        return [p.h.hexdigest() for p in self.pipes]
