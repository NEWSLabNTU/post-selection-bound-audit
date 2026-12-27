"""One authenticated supervisory connection, no listener, reconnect, fallback or arbitrary dispatch."""
import json
from site_entry import canonical,need
def decode(raw):
    need(type(raw) is bytes and 0<len(raw)<=65536)
    body=json.loads(raw)
    need(canonical(body)==raw)
    return body

class Remote:
    def __init__(self,b,exchange):
        self.fp=b.fingerprint()
        self.exchange=exchange
        self.serial=0
    def call(self,name,data):
        need(self.serial>=0)
        i=self.serial+1
        self.serial=-1
        body=decode(self.exchange(canonical([self.fp,i,name,data])))
        need(len(body)==4 and body[:2]==[self.fp,i] and type(body[1]) is int)
        proof=bytes.fromhex(body[3])
        need(len(proof)==64)
        self.serial=i
        return body[2],proof
    def start(self,messages):return self.call('start',[m.hex() for m in messages])
    def link_reader(self,record):return self.call('link_reader',record)
    def reserve_once(self,message,signature):return self.call('reserve_once',[message.hex(),signature.hex()])
    def acknowledge(self,event):return self.call('acknowledge',event.hex())

class Endpoint:
    """External receiver only. Pass the independently authenticated Desk, never to the child."""
    def __init__(self,desk):
        self.desk=desk
        self.fp=desk.g.binding.fingerprint()
        self.serial=0
    def invoke(self,raw):
        need(self.serial>=0)
        i=self.serial+1
        self.serial=-1
        fp,num,name,data=decode(raw)
        need(fp==self.fp and type(num) is int and num==i)
        if name in ('start','reserve_once'):
            need(type(data) is list and len(data)==2)
            pair=tuple(map(bytes.fromhex,data))
            args=(pair,) if name=='start' else pair
        elif name=='link_reader':
            need(type(data) is dict)
            args=(data,)
        else:
            need(name=='acknowledge')
            args=(bytes.fromhex(data),)
        ack,sig=self.desk.invoke(name,*args)
        result=canonical([fp,i,ack,sig.hex()])
        self.serial=i
        return result
