"""Private broker stdout -> model stdin. No filesystem paths or model imports."""
import hashlib, io, json, struct, sys
import numpy as np
from history import AG,MP,META,need,shape_check
from cpu_origin import pack,sha

def send(out,b):
    need(0<len(b)<=16384 and out.write(struct.pack('!I',len(b))+b)==4+len(b))

def take(src):
    n,=struct.unpack('!I',src.read(4))
    need(0<n<=16384)
    b=src.read(n)
    need(len(b)==n)
    return json.loads(b)

class Chain:
    def __init__(self,binding):
        self.binding=binding
        self.keys=[]
        self.seen=set()
        self.expected_count=binding['ego']
        self.done=False
    def key(self,k):
        need(type(k) is tuple and len(k)==3 and all(type(v) is str and v for v in k))
        need(k not in self.seen and len(self.keys)<self.expected_count)
        self.seen.add(k)
        self.keys.append(k)
    def check(self):
        need(len(self.keys)==self.expected_count and sha(pack(self.keys))==self.binding['roster'])
    def complete(self):return self.done

class BrokerStream(Chain):
    def __init__(self,binding):
        super().__init__(binding)
        self.out=sys.stdout.buffer
        send(self.out,pack(binding))
    def append(self,k,item):
        need(not self.done and shape_check(item))
        self.key(k)
        send(self.out,pack([k,[item[x] for x in META]]))
        for field in AG+MP:
            a=np.ascontiguousarray(item[field])
            send(self.out,pack([a.shape,a.dtype.str]))
            need(self.out.write(memoryview(a).cast('B'))==a.nbytes)
        return True
    def finish(self,n):
        need(n==self.expected_count and not self.done)
        self.check()
        send(self.out,pack(['END',n,self.binding['roster']]))
        self.out.flush()
        self.done=True
        return n

class ModelStream(Chain):
    def __init__(self,binding):
        super().__init__(binding)
        self.src=sys.stdin.buffer
        need(take(self.src)==binding)
    def __iter__(self):
        need(not self.keys and not self.done)
        for _ in range(self.expected_count):
            key,metadata=take(self.src)
            self.key(tuple(key))
            need(len(metadata)==3 and all(type(v) in (str,int,float) for v in metadata))
            item=dict(zip(META,metadata))
            for field in AG+MP:
                shape,kind=take(self.src)
                need(kind==np.dtype(np.bool_ if field.endswith('_mask') else np.float32).str)
                need(1<=len(shape)<=3 and all(type(x) is int and x>0 for x in shape))
                size=np.dtype(kind).itemsize
                for dim in shape:size*=dim
                # Format bound, obtained from the reviewed layout in the site binding.
                need(size==self.binding['sizes'][field])
                data=self.src.read(size)
                need(len(data)==size)
                item[field]=np.frombuffer(data,dtype=kind).reshape(shape)
            need(shape_check(item))
            yield tuple(key),item
        self.check()
        need(take(self.src)==['END',self.expected_count,self.binding['roster']])
        # Parent, which retains a writer until it has waited on the broker, sends this last.
        need(self.src.read(1)==b'\x01' and self.src.read(1)==b'')
        self.done=True
