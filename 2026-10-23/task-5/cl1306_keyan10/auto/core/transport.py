"""One unidirectional trajectory stream per system. Fixed binary frames, no pickle or disk.
Use inside the same restricted domain. Channel ownership is verified by the independent supervisor.
"""
import hashlib,json,struct
import numpy as np
from .pair import need
ARMS=('N6','S',2,3,5)
VERSIONS=('H','Fo','Fu','U','O')
HEADER=struct.Struct('!8s32sIIB')
MAGIC=b'CL1303v1'
WIDTH=5*30*2*8
def context(grant,seed,roster):
    # grant binds both code manifests, seed anchors, weight & support, scope and nonce.
    need(len(grant)==64 and len(bytes.fromhex(grant))==32 and len(roster)==4817)
    return hashlib.sha256(json.dumps([grant,seed,roster,ARMS,VERSIONS],
        ensure_ascii=False,allow_nan=False,separators=(',',':')).encode()).digest()
def exact(sock,n):
    b=bytearray()
    while len(b)<n:
        v=sock.recv(n-len(b))
        need(bool(v))
        b.extend(v)
    return bytes(b)
def encode(x):
    need(set(x)==set(ARMS))
    for v in x.values():
        need(v.dtype==np.dtype('<f8') and v.shape==(30,2) and np.isfinite(v).all())
    return b''.join(x[a].tobytes('C') for a in ARMS)
def send(sock,seed,roster,grant,paths):
    ctx=context(grant,seed,roster)
    need(len(paths)==len(roster))
    for i,(w,_,_) in enumerate(roster):
        v=paths[seed,w]
        need(set(v)==set(VERSIONS))
        n=4 if v['O'] is None else 5
        data=HEADER.pack(MAGIC,ctx,seed,i,n)+b''.join(encode(v[k]) for k in VERSIONS[:n])
        ctx=hashlib.sha256(data).digest()
        sock.sendall(data+ctx)
    sock.shutdown(1)
    return ctx.hex()
def receive(sock,seed,roster,grant,h_checks):
    ctx=context(grant,seed,roster)
    out={}
    need(len(h_checks)==len(roster))
    for i,(w,_,_) in enumerate(roster):
        header=exact(sock,HEADER.size)
        magic,prev,s,j,n=HEADER.unpack(header)
        need((magic,prev,s,j)==(MAGIC,ctx,seed,i) and n in (4,5))
        payload=exact(sock,n*WIDTH)
        ctx=hashlib.sha256(header+payload).digest()
        need(exact(sock,32)==ctx and (s,w) not in out)
        need(hashlib.sha256(payload[:WIDTH]).hexdigest()==h_checks[w])
        ar=np.frombuffer(payload,dtype='<f8').reshape(n,5,30,2)
        need(np.isfinite(ar).all())
        versions={k:dict(zip(ARMS,ar[j])) for j,k in enumerate(VERSIONS[:n])}
        if n==4:versions['O']=None
        out[s,w]=versions
    need(sock.recv(1)==b'')
    return out,ctx.hex()
