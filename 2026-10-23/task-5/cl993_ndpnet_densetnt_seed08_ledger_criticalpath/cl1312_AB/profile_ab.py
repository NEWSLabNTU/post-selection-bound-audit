"""Dense A only. No connection creation. Adapt an approved one-use mutual TLS channel."""
import hashlib, socket, ssl, struct
from contextlib import contextmanager
from bridge.channel import exact, LIMIT
from bridge.transfer import need, pinned, SIZE, SEEDS, sha, compact
from bridge.reader import ident
from registry_ab import A,I

IPS={A:'10.2.15.118', I:'10.4.42.241'}
OTHER={A:I,I:A}
PROFILE='DenseTNT-CL1312-A-R9-118-241'
# Handle one ordered stream per direction. A zero frame closes the logical writer.
# Both writers must signal end, followed by TLS close_notify, before success.
class Writer:
    def __init__(self,tls,source):
        self.tls=tls
        self.left=(SIZE if source else 0)+2*(LIMIT+8192+8)
        self.closed=False
    def write(self,b):
        n=len(b)
        need(not self.closed and 0<n<=min(self.left,LIMIT))
        self.tls.sendall(struct.pack('!I',n))
        self.tls.sendall(b)
        self.left-=n
        return n
    def flush(self):need(not self.closed)
    def close(self):
        need(not self.closed)
        self.tls.sendall(bytes(4))
        self.closed=True

class Reader:
    def __init__(self,tls,source):
        self.tls=tls
        self.left=(0 if source else SIZE)+2*(LIMIT+8192+8)
        self.n=0
        self.ended=False
    def read(self,n):
        need(n>0 and not self.ended)
        if self.n==0:
            self.n=struct.unpack('!I',exact(self.tls,4))[0]
            if self.n==0:
                self.ended=True
                return b''
            need(self.n<=min(self.left,LIMIT))
        b=self.tls.recv(min(n,self.n))
        need(bool(b))
        self.n-=len(b)
        self.left-=len(b)
        return b

class Endpoint:
    def __init__(self,binding,session):
        self.binding=binding
        self.session=session
        tls=session.tls
        role=binding['role']
        need(isinstance(tls,ssl.SSLSocket) and tls.version()=='TLSv1.3')
        need(not tls.session_reused and tls.context.verify_mode==ssl.CERT_REQUIRED)
        need(tls.getsockname()[0]==IPS[role] and tls.getpeername()[0]==IPS[OTHER[role]])
        need(tls.gettimeout() is not None and 0<tls.gettimeout()<=binding['timeout'])
        need(sha(tls.getpeercert(binary_form=True))==binding['certs'][OTHER[role]])
        need(sha(session.local_der)==binding['certs'][role])
        self.incoming=Reader(tls,role==A)
        self.outgoing=Writer(tls,role==A)
        self.prefix=compact([PROFILE,binding['seed'],binding['pair'],binding['certs'][A],binding['certs'][I]])+b'\n'
        self.used=False

    def authenticated_pair(self,pair,seed,source):
        need(not self.used and self.binding['pair']==pair and self.binding['seed']==seed)
        self.used=True
        return source==(self.binding['role']==A)

    def sign(self,msg):
        return self.session.sign(self.prefix+msg)

    def verify_peer(self,msg,sig):
        return self.session.verify_peer(self.prefix+msg,sig) is True

class DenseRoutes:
    def __init__(self,profile,secure):
        self.profile=profile
        self.secure=secure
        self.order=[]
        self.pins=set()

    @contextmanager
    def open_once(self,pin,role,seed,pair):
        plan=self.profile
        need(role in OTHER and role==plan['stage'] and ident(plan)==pin)
        need(seed==SEEDS[len(self.order)] and pair==plan['pair'][str(seed)])
        self.order.append(seed)
        q=dict(profile=PROFILE,role=role,peer=OTHER[role],local=IPS[role],remote=IPS[OTHER[role]],
               plan=pin,pair=pair,seed=seed,bytes=SIZE,timeout=plan['io_timeout'])
        # The operator binds these fresh public pins via the original authenticated
        # administrative sessions, independently of the data connection.
        certs=self.secure.authenticated_peer_pins(q)
        need(set(certs)=={A,I})
        for hx in certs.values():
            pinned(hx)
            need(hx not in self.pins)
            self.pins.add(hx)
        binding=dict(q,certs=dict(certs))
        with self.secure.mutual_once(binding) as sess:
            ep=Endpoint(binding,sess)
            yield ep
            need(ep.incoming.ended and ep.outgoing.closed)
            # Any more TLS application data, truncation or missing shutdown is a hold.
            raw=sess.tls.unwrap()
            raw.close()
            need(sess.confirm_clean_close(ident(binding)) is True)
