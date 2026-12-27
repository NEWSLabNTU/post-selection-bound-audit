"""Wayformer nuPlan. Custodian-side only. No PC keys or launch capability.
Use inside an authenticated single-attempt service with an exclusive durable lock,
an absolute deadline on its binary handles, and STOP on any failure or ambiguity.
"""
import hashlib
import json
import os
import resource
from contextlib import contextmanager
from cryptography.hazmat.primitives.asymmetric import x25519, ed25519
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

import split
import receive as rx
import relay30 as r
from relay30 import need, wire, sha, token


def pub(k):
    return k.public_key().public_bytes(Encoding.Raw,PublicFormat.Raw).hex()


class Offer:
    """One memory-only pair per stage. Publish only .public via original admin sessions."""
    def __init__(self,host,spec):
        need(host in r.HOSTS and resource.getrlimit(resource.RLIMIT_CORE)[0]==0)
        need('SSLKEYLOGFILE' not in os.environ)
        self.spec=r.validate(spec)
        self.host=host
        self.key=x25519.X25519PrivateKey.generate()
        self.signer=ed25519.Ed25519PrivateKey.generate()
        self.public=dict(host=host,spec_sha256=sha(wire(self.spec)),keys=pub(self.key)+pub(self.signer))
        self.used=False

    def open_once(self,peer_public,pair_sha256,rx,tx,*,prior,prior_links,authenticated_rows,project_pin):
        need(not self.used)
        self.used=True
        s=r.validate(self.spec)
        peer=json.loads(wire(peer_public))
        need(self.public==dict(host=self.host,spec_sha256=sha(wire(s)),keys=pub(self.key)+pub(self.signer)))
        pubs=(self.public,peer) if self.host==241 else (peer,self.public)
        tag=r.pair_sha(s,*pubs)
        need(tag==token(pair_sha256))
        stage=s['stage']
        before=split.PHASES[:split.PHASES.index(stage)]
        need(set(prior)==set(before+(stage,)))
        rows=tuple(tuple(row) for row in authenticated_rows)
        split.stage_link(stage,s['sender'],s['inventory_sha256'],rows,{k:prior[k] for k in before})
        links=[token(h) for h in prior_links]
        need(len(links)==len(before)-2 and len(set(links+[s['link']]))==len(links)+1)
        pin=json.loads(wire(project_pin))
        need(type(pin['windows']) is int and pin['windows']>0)
        need(s['files']==(pin['windows']+1 if stage=='project' else pin['windows']*2+4))
        pk=bytes.fromhex(peer['keys'])
        shared=self.key.exchange(x25519.X25519PublicKey.from_public_bytes(pk[:32]))
        keys=HKDF(algorithm=hashes.SHA256(),length=64,salt=bytes.fromhex(tag),
                  info=r.DOMAIN.encode()).derive(shared)
        self.key=None
        proof=sha(wire([rows,token(prior[stage]),links,pin]))
        return Channel(self.host==s['sender'],s,r.Pipe(rx,tx,s['expires_ns']),tag,
                       keys,self.signer,ed25519.Ed25519PublicKey.from_public_bytes(pk[32:]),
                       rows,pin,links,prior[stage],proof)


class _Write:
    def __init__(self,c):
        self.c=c
        self.buf=bytearray()

    def write(self,data):
        c=self.c
        need(c.state=='sending' and len(data)>0 and c.size+len(self.buf)+len(data)<=c.limit)
        v=memoryview(data)
        while v:
            n=min(len(v),r.BLOCK-len(self.buf))
            self.buf.extend(v[:n])
            v=v[n:]
            if len(self.buf)==r.BLOCK:
                self._flush()
        return len(data)

    def _flush(self):
        if self.buf:
            self.c._send_chunk(r.DATA,bytes(self.buf))
            self.buf.clear()


class _Read:
    def __init__(self,c):
        self.c=c
        self.buf=b''
        self.pos=0
        self.eof=False

    def read(self,n):
        c=self.c
        need(type(n) is int and n>0 and c.state=='receiving')
        if self.pos==len(self.buf) and not self.eof:
            k,data=c._get((r.DATA,r.END))
            if k==r.END:
                c._check_end()
                c._verify(k,data,c.summary)
                self.eof=True
            else:
                need(not self.buf or len(self.buf)==r.BLOCK)
                c._record(data)
                c._confirm()
                self.buf,self.pos=data,0
        b=self.buf[self.pos:self.pos+n]
        self.pos+=len(b)
        return b


class Channel:
    def __init__(self,source,s,pipe,tag,keys,signer,peer,rows,pin,links,done,proof):
        self.source,self.spec,self.pipe,self.tag=source,s,pipe,tag
        self.boxes=(AESGCM(keys[:32]),AESGCM(keys[32:]))
        self.signer,self.peer=signer,peer
        self.rows,self.pin,self.links,self.done,self.proof=rows,pin,links,done,proof
        self.state='new' if s['stage']=='project' else 'prior'
        self.ids=[0,0]
        self.h=[hashlib.sha256(),hashlib.sha256()]
        self.totals=[0,0]
        self.limit=s['limit_bytes']+8*s['files']
        self.size=0
        self.content=hashlib.sha256()

    def _enter(self,state,src):
        need(self.state==state and self.source is src)
        self.state='locked'
        self.pipe.left()

    def _message(self,k,body):
        return bytes.fromhex(self.tag)+bytes([k])+bytes.fromhex(self.proof)+body

    def _sign(self,k,body=b''):
        return self.signer.sign(self._message(k,body))

    def _verify(self,k,sig,body=b''):
        self.peer.verify(sig,self._message(k,body))

    def _count(self,d,frame):
        self.ids[d]+=1
        self.totals[d]+=len(frame)
        self.h[d].update(frame)
        need(sum(self.totals)<=r.bound(self.spec))

    def _aad(self,d,head):
        return bytes.fromhex(self.tag)+bytes([d])+head

    def _put(self,k,b):
        d=int(not self.source)
        i=self.ids[d]
        need(0<len(b)<=r.BLOCK and len(b)==r.FIXED.get(k,len(b)))
        head=r.HEADER.pack(len(b),k,i)
        frame=head+self.boxes[d].encrypt(i.to_bytes(12,'big'),b,self._aad(d,head))
        self._count(d,frame)
        self.pipe.put(frame)

    def _get(self,kinds):
        d=int(self.source)
        head=self.pipe.get(r.HEADER.size)
        n,k,i=r.HEADER.unpack(head)
        need(i==self.ids[d] and k in kinds and 0<n<=r.BLOCK and n==r.FIXED.get(k,n))
        ct=self.pipe.get(n+16)
        b=self.boxes[d].decrypt(i.to_bytes(12,'big'),ct,self._aad(d,head))
        self._count(d,head+ct)
        return k,b

    def send_prior(self,permit_bytes,access_bytes,done_bytes):
        self._enter('prior',True)
        import prior30
        body=prior30.pack((permit_bytes,access_bytes,done_bytes))
        need(sha(done_bytes)==self.done)
        self.original=prior30.decode(done_bytes)['private']
        self._put(r.PRIOR,self._sign(r.PRIOR,body)+body)
        self._verify(r.PRIOR_ACK,self._get((r.PRIOR_ACK,))[1],body)
        self.state='new'

    def receive_prior(self,install):
        self._enter('prior',False)
        import prior30
        raw=self._get((r.PRIOR,))[1]
        body=raw[64:]
        self._verify(r.PRIOR,raw[:64],body)
        parts=prior30.unpack(body)
        need(sha(parts[2])==self.done)
        self.original=prior30.decode(parts[2])['private']
        result=install(parts)
        need(wire(result[self.spec['stage']])==wire(self.original))
        self._put(r.PRIOR_ACK,self._sign(r.PRIOR_ACK,body))
        self.state='new'
        return result

    def _record(self,b):
        self.size+=len(b)
        need(self.size<=self.limit)
        self.content.update(b)

    def _send_chunk(self,k,b):
        if k==r.DATA:
            self._record(b)
        self._put(k,b)
        need(self._get((r.GOT,))[1]==self.h[0].digest())

    def _confirm(self):
        # Transport receipt only, never a durable or scientific acceptance.
        self._put(r.GOT,self.h[0].digest())

    def _validate(self,env):
        s=self.spec
        stage=s['stage']
        base={'manifest','manifest_sha256','link'}
        manifest=env['manifest']
        rx.layout(stage,manifest)
        need(len(manifest)==s['files'] and split.canonical_hash(manifest)==env['manifest_sha256'])
        need(s['link']==env['link']==split.handoff_link(s['item13_sha256'],s['inventory_sha256'],
                              stage,self.done,self.pin,manifest,self.links))
        if stage=='project':
            need(set(env)==base|{'pin','bytes'} and wire(env['pin'])==wire(self.pin))
            need(type(env['bytes']) is int and 0<env['bytes']<=s['limit_bytes'])
            self.limit=env['bytes']+8*s['files']
        else:
            need(set(env)==base|{'done','pins','remote'} and env['done']==self.done)
            need(env['remote']['seed']==int(stage[1:]) and wire(env['remote'])==wire(self.original))
        self.manifest=env['manifest_sha256']

    @contextmanager
    def send(self,offer):
        self._enter('new',True)
        self._validate(offer)
        body=wire(offer)
        self.offer_digest=sha(body)
        raw=self._sign(r.OFFER,body)+body
        need(len(raw)<=r.OFFER_MAX)
        self._verify(r.READY,self._get((r.READY,))[1])
        for off in range(0,len(raw),r.BLOCK):
            self._send_chunk(r.LAST if off+r.BLOCK>=len(raw) else r.OFFER,raw[off:off+r.BLOCK])
        stream=_Write(self)
        self.state='sending'
        try:
            yield stream
            stream._flush()
        finally:
            self.state='locked'
        self._check_end()
        self._put(r.END,self._sign(r.END,self.summary))
        self.state='sent'

    def checked_offer(self):
        self._enter('new',False)
        self._put(r.READY,self._sign(r.READY))
        raw=bytearray()
        while True:
            k,b=self._get((r.OFFER,r.LAST))
            need((k==r.LAST or len(b)==r.BLOCK) and len(raw)+len(b)<=r.OFFER_MAX)
            raw.extend(b)
            if k==r.LAST:
                break
            self._confirm()
        body=bytes(raw[64:])
        self._verify(r.OFFER,bytes(raw[:64]),body)
        obj=json.loads(body)
        need(wire(obj)==body)
        self._validate(obj)
        self.offer_digest=sha(body)
        self._confirm()
        self.state='offered'
        return obj

    def checked_prefix(self):
        # attach142 asks before checked_offer; these are already authenticated local rows.
        need(not self.source and self.state in ('new','offered','receiving'))
        return self.rows

    @contextmanager
    def receive(self):
        self._enter('offered',False)
        stream=_Read(self)
        self.state='receiving'
        try:
            yield stream
        finally:
            self.state='locked'
        need(stream.eof and stream.pos==len(stream.buf))
        self.state='received'

    def _check_end(self):
        s=self.spec
        amount=self.size-8*s['files']
        need(s['files']<=amount<=s['limit_bytes'])
        if s['stage']=='project':
            need(self.size==self.limit)
        self.ack=dict(stage=s['stage'],link=s['link'],manifest=self.manifest,files=s['files'],bytes=amount)
        self.summary=wire([self.offer_digest,self.content.hexdigest(),self.ack])

    def send_ack(self,ack):
        self._enter('received',False)
        need(wire(ack)==wire(self.ack))
        self._put(r.ACK,self._sign(r.ACK,self.summary))
        self.state='ack'

    def checked_ack(self):
        self._enter('sent',True)
        self._verify(r.ACK,self._get((r.ACK,))[1],self.summary)
        self.state='ack'
        return dict(self.ack)

    def finish(self,ack):
        self._enter('ack',self.source)
        need(wire(ack)==wire(self.ack))
        if self.source:
            self._put(r.SEAL,self._sign(r.SEAL,self.summary))
            self._verify(r.FINAL,self._get((r.FINAL,))[1],self.summary)
        else:
            self._verify(r.SEAL,self._get((r.SEAL,))[1],self.summary)
            self._put(r.FINAL,self._sign(r.FINAL,self.summary))
        self.pipe.left()
        self.state='closed'
        self.receipt=dict(session=self.tag,stage=ack['stage'],link=ack['link'],files=ack['files'],
                    bytes=ack['bytes'],ack_sha256=sha(rx.encode(ack)),frames=list(self.ids),
                    wire_bytes=list(self.totals),wire_sha256=[h.hexdigest() for h in self.h])
        return json.loads(wire(self.receipt))


@contextmanager
def verified_channel(ctx,inventory_sha,permit_sha,*,local,peer_public,pair_sha256,rx,tx,
                     authenticated_rows,project_pin,permit_pins,persist):
    """Inside the custodians' authenticated phase only. All keyword inputs independently
    bound by the issuer. persist atomically seals the local receipt, checks readback
    and returns True. The caller owns STOP, binary EOF, session and time enforcement.
    """
    a=ctx.permit
    s=r.validate(local.spec)
    stage=s['stage']
    role='send_' if local.host==s['sender'] else 'receive_'
    phase=role+('history' if stage=='project' else stage)
    need(a['phase']==phase and a['truth_join'] is False and type(a['attempt']) is int and a['attempt']==1)
    need(a['scope']=='Wayformer-nuPlan-7b' and a['accepted_comparison']==project_pin['comparison_sha256'])
    need(a['inventory_sha256']==inventory_sha==s['inventory_sha256'])
    need(a['item13_sha256']==s['item13_sha256'] and a['transfer_limit_bytes'][stage]==s['limit_bytes'])
    need(set(permit_pins)=={'241','142'} and token(permit_pins['241'])!=token(permit_pins['142']))
    need(permit_sha==permit_pins[str(local.host)])
    if stage!='project' or local.host==142:
        need(a['transfer_links'][stage]==s['link'])
    earlier=[a['transfer_links'][k] for k in r.STAGES[:r.STAGES.index(stage)]]
    ch=local.open_once(peer_public,pair_sha256,rx,tx,prior=a['prior'],prior_links=earlier,
                       authenticated_rows=authenticated_rows,project_pin=project_pin)
    yield ch
    need(ch.state=='closed' and persist(dict(ch.receipt)) is True)
    ch.pipe.left()
