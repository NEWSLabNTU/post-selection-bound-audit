"""One inherited AF_UNIX socketpair. No address, listener, unpickle, retry or key material."""
import os,socket,struct,json,hashlib
from pathlib import Path
def need(ok):
    if not ok:raise RuntimeError('Q6 channel held')
def C(x):return json.dumps(x,allow_nan=False,separators=(',',':'),sort_keys=True,ensure_ascii=False).encode()
def H(x):return hashlib.sha256(x).hexdigest()
def decode(raw):
    x=json.loads(raw)
    need(C(x)==raw)
    return x
def birth(pid):
    return Path('/proc/sys/kernel/random/boot_id').read_text().strip()+':'+Path('/proc/%d/stat'%pid).read_text().rsplit(')',1)[1].split()[19]
def pair():
    a,b=socket.socketpair(socket.AF_UNIX,socket.SOCK_SEQPACKET)
    for s in (a,b):s.setsockopt(socket.SOL_SOCKET,socket.SO_PASSCRED,1)
    return a,b
def send(s,x):
    blob=C(x)
    need(0<len(blob)<=64*1024*1024)
    for i in range(0,len(blob),32768):
        part=struct.pack('!II',len(blob),i)+blob[i:i+32768]
        need(s.send(part)==len(part))
def recv(s,who):
    data=bytearray()
    size=None
    peer=None
    while size is None or len(data)<size:
        part,aux,flags,_=s.recvmsg(32776,socket.CMSG_SPACE(12))
        need(not flags and len(aux)==1 and aux[0][:2]==(socket.SOL_SOCKET,socket.SCM_CREDENTIALS))
        actual=struct.unpack('3i',aux[0][2])[:2]
        if peer is None:peer=actual
        need(actual==peer and (actual in who if isinstance(who,set) else actual==who))
        total,offset=struct.unpack('!II',part[:8])
        if size is None:size=total
        need(0<size<=64*1024*1024 and total==size and offset==len(data) and len(part)-8==min(32768,size-offset))
        data.extend(part[8:])
    obj=decode(bytes(data))
    return (peer,obj) if isinstance(who,set) else obj
class Link:
    def __init__(self,s,who):
        self.s,self.who=s,who
        self.blocked=False
    def ask(self,kind,data):
        need(not self.blocked)
        self.blocked=True
        nonce=os.urandom(16).hex()
        send(self.s,[nonce,kind,data])
        result=recv(self.s,self.who)
        need(len(result)==3 and result[:2]==[nonce,kind])
        self.blocked=False
        return result[2]
