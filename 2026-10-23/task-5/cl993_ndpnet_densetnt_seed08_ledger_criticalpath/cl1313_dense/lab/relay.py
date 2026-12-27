"""Binary stdio reserved to original authenticated sessions. No payload logging."""
import hashlib,struct,json,time,os
def ensure(value):
    if not value:raise ValueError('HOLD')
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def digest(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,allow_nan=False).encode()).hexdigest()
class Stream:
    def __init__(self,rx,tx,deadline):
        self.rx,self.tx,self.deadline=rx,tx,deadline
    def get(self,size):
        ensure(0<size<=1048576+32)
        out=bytearray()
        while len(out)<size:
            ensure(time.time()<self.deadline)
            part=self.rx.read(size-len(out))
            ensure(part)
            out.extend(part)
        return bytes(out)
    def put(self,data):
        ensure(0<len(data)<=1048576+32)
        v=memoryview(data)
        while v:
            ensure(time.time()<self.deadline)
            n=self.tx.write(v)
            ensure(n and n>0)
            v=v[n:]
        self.tx.flush()
    def send(self,msg,bound,end):
        b=canon(msg)
        ensure(0<len(b)<=bound<=8192 and time.time()<end)
        self.put(len(b).to_bytes(4,'big')+b)
    def receive(self,bound,end):
        n=int.from_bytes(self.get(4),'big')
        ensure(0<n<=bound<=8192)
        b=self.get(n)
        msg=json.loads(b)
        ensure(canon(msg)==b and time.time()<end)
        return msg
    def exchange(self,msg,end):
        self.send(msg,8192,end)
        return self.receive(8192,end)

def relay(a,b,limits,deadline):
    # A signed ready, downstream payload/footer, upstream signed ack.
    h=[hashlib.sha256(),hashlib.sha256()]
    count=[0,0]
    left=list(limits)
    for j,stop in ((1,1),(0,2),(1,2)):
        rx,tx=(a,b) if j==0 else (b,a)
        while True:
            ensure(time.time()<deadline)
            head=rx.get(13)
            n,kind,i=struct.unpack('>IBQ',head)
            ensure(i==count[j]<100000)
            ensure((kind==0 and 0<n<=min(1048576,left[j])) or (kind==stop and n==0))
            frame=head+rx.get(n+16)
            h[j].update(frame)
            tx.put(frame)
            left[j]-=n
            count[j]+=1
            if kind:break
    return [x.hexdigest() for x in h]
