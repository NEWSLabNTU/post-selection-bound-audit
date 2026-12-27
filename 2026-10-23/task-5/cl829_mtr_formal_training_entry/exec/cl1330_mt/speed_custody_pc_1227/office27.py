"""PC authority endpoint. No transport. All credential and measurement inputs from the admitted custodian."""
from admin27 import demand,H
from peer27 import Peer,exclusive,collect,wire,ROLES
from custody27 import allowed,j,CODE

class Office:
    def __init__(self,base,lease,live,record,review):
        self.base,self.a,self.live,self.record=base,lease,live,record
        self.peer=Peer(lease,review)
        self.t=lease['ticket']
        self.identities=[]
        self.has_ref=False
        self.phase='unused'
    def status(self,t):
        return self.live(t)
    def claim(self,scope,code):
        demand(self.phase=='unused' and scope==j.SCOPE==self.a['scope'] and
               tuple(code)==CODE==tuple(self.a['code']),'unavailable')
        self.phase='held'
        self.place=exclusive(self.base,self.t)
        # Negative cases keep the durable mark too.
        allowed(self.t,self)
        self.phase='request'
        return self.a
    def open_role(self,t,r,acks):
        demand(self.phase=='request' and t==self.t and len(self.identities)<3 and
               r==ROLES[len(self.identities)] and len(self.peer.done)==len(self.identities)
               and list(acks)==self.peer.done,'role')
        self.phase='held'
        allowed(t,self)
        body,loc=self.record(r)
        demand(H(wire(body))==self.a['body_pins'][len(self.identities)],'body')
        self.identities.append(r)
        self.phase='review'
        return body,loc
    def primary(self,t,acks):
        demand(self.phase=='review' and len(self.identities)==3 and t==self.t and
               not self.has_ref and list(acks)==self.peer.done and len(acks)==2,'primary')
        self.has_ref=True
        allowed(t,self)
        return self.record('main-reference')
    def verify(self,t,k,z,summary):
        demand(self.phase=='review' and t==self.t and k==len(self.identities)-1
               and self.has_ref==(k==2),'wrong-review')
        self.phase='held'
        allowed(t,self)
        reply=self.peer.verify(t,k,z,summary)
        self.phase='closing' if k==2 else 'request'
        return reply
    def close(self,rc,stdout,stderr,meta):
        demand(self.phase!='closed','terminal')
        ready=self.phase=='closing'
        self.phase='closed'
        def finish(t):
            demand(ready and meta['peak_bytes']>0,'admission')
            live=allowed(t,self)
            demand(live['memory']['peak']>=meta['peak_bytes'] and
                   live['disk']['peak']>=len(stdout)+len(stderr),'peak')
        return collect(self.place,self.t,rc,stdout,stderr,self.peer,finish,meta)
