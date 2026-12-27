"""Site adapters for the original custody.DateSide. No authority or remote access.
Only use preverified service modules inside registered custodians with core dumps
disabled. Each method failure leaves this instance closed to retries. The outer
custodians enforce durable single use, absolute deadlines and retained failures.
"""
import hmac
import json
import os
import subprocess
import time
from .relay import binding, check_frame, need, pin, sha, PAD, PREFIX, SIZE, WRAP


def shape(src,data,h):
    need(sha(data)==pin(h) and 0<len(data)<=PAD-2)
    obj=json.loads(data,object_pairs_hook=src.distinct)
    need(src.encode(obj)==data and set(obj)=={'dates','recordings','source_sha256'})
    need(obj['source_sha256']==src.TRAIN and type(obj['recordings']) is int and obj['recordings']==564)
    dates=obj['dates']
    need(type(dates) is list and 1<=len(dates)<=564 and dates==sorted({src.calendar(d) for d in dates}))


def cli(exe,argv,extra,data,until):
    # No sensitive keys, plaintext or private filenames on argv or in environment.
    need(0<len(extra)<1024)
    rd,wr=os.pipe()
    try:
        try:
            need(os.write(wr,extra)==len(extra))
        finally:
            os.close(wr)
        cmd=[exe]+[v.replace('@FD@',str(rd)) for v in argv]
        left=(until-time.time_ns())/1e9
        need(left>0)
        p=subprocess.run(cmd,input=data,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,
                         pass_fds=(rd,),timeout=left,env={'LC_ALL':'C'})
        need(p.returncode==0)
        return p.stdout
    finally:
        os.close(rd)


class Base:
    def __init__(self,service,source13):
        self.s,self.src,self.state=service,source13,'new'

    def step(self,expected,g=None):
        need(self.state==expected)
        self.state='locked'
        if g is not None:
            need(g is self.g and self.b==binding(g))

    def verified_grant_for_this_process(self):
        self.step('new')
        g=self.s.verified_grant_for_this_process()
        need(g.host==self.host and g.source_sha256==self.src.TRAIN)
        self.g,self.b=g,binding(g)
        self.prepare(g)
        self.state='granted'
        return g


class Sender(Base):
    host=243

    def prepare(self,g):
        pub=self.s.authenticated_public(g)
        need(sha(pub)==g.public_sha256 and 0<len(pub)<1024)
        self.pub=pub
        # Original bootstrap pins the existing executable, linked libraries and options.
        self.exe=self.s.verified_openssl(g)
        need(type(self.exe) is str and os.path.isabs(self.exe))
        self.key=os.urandom(64)
        self.wrap=cli(self.exe,['pkeyutl','-encrypt','-pubin','-inkey','/proc/self/fd/@FD@',
            '-pkeyopt','rsa_padding_mode:oaep','-pkeyopt','rsa_oaep_md:sha256',
            '-pkeyopt','rsa_mgf1_md:sha256'],pub,self.key,g.expires_ns)
        need(len(self.wrap)==WRAP)

    def take_registry_once(self,g):
        self.step('granted',g)
        raw=self.s.take_registry_once(g)
        need(sha(raw)==g.source_sha256)
        self.state='read'
        return raw

    def send_verified_dates(self,g,projected,h):
        self.step('read',g)
        shape(self.src,projected,h)
        raw=len(projected).to_bytes(2,'big')+projected+os.urandom(PAD-2-len(projected))
        key=self.key
        del self.key
        ciphertext=cli(self.exe,['enc','-aes-256-cbc','-salt','-pbkdf2','-md','sha256',
            '-iter','100000','-pass','fd:@FD@'],key[:32].hex().encode()+b'\n',raw,g.expires_ns)
        body=PREFIX+bytes.fromhex(self.b)+self.wrap+ciphertext
        packet=body+hmac.digest(key[32:],body,'sha256')
        wh=sha(packet)
        check_frame(packet,self.b,wh)
        need(binding(g)==self.b)
        # Signed metadata goes to the original independent verifier, never inferred from bytes.
        need(self.s.commit_source_proof(g,self.b,h,wh) is True)
        need(binding(g)==self.b and self.s.emit_ciphertext_once(g,packet) is True)
        self.state='sent'
        return True


class Receiver(Base):
    host=241

    def __init__(self,service,source13):
        super().__init__(service,source13)
        from cryptography.hazmat.primitives.asymmetric import rsa
        from cryptography.hazmat.primitives.serialization import Encoding,PublicFormat
        self.key=rsa.generate_private_key(public_exponent=65537,key_size=8*WRAP)
        self.public=self.key.public_key().public_bytes(Encoding.PEM,PublicFormat.SubjectPublicKeyInfo)

    def prepare(self,g):
        need(sha(self.public)==g.public_sha256)

    def authenticated_projection(self,g):
        self.step('granted',g)
        p=self.s.authenticated_projection(g)
        need(p.source_sha256==g.source_sha256 and p.item13_sha256==g.item13_sha256)
        need(p.binding==self.b and p.wire_bytes==SIZE)
        self.proof,self.h,self.wh=p,pin(p.projection_sha256),pin(p.wire_sha256)
        self.state='proof'
        return p

    def receive_verified_dates_once(self,g,proof):
        self.step('proof',g)
        need(proof is self.proof)
        packet=self.s.take_ciphertext_once(g,proof,SIZE)
        check_frame(packet,self.b,self.wh)
        from cryptography.hazmat.primitives.asymmetric.padding import OAEP,MGF1
        from cryptography.hazmat.primitives.hashes import SHA256
        from cryptography.hazmat.primitives.ciphers import Cipher,algorithms,modes
        from cryptography.hazmat.primitives.padding import PKCS7
        from hashlib import pbkdf2_hmac
        key=self.key.decrypt(packet[36:36+WRAP],OAEP(MGF1(SHA256()),SHA256(),None))
        del self.key
        need(len(key)==64 and hmac.compare_digest(hmac.digest(key[32:],packet[:-32],'sha256'),packet[-32:]))
        encrypted=packet[36+WRAP:-32]
        material=pbkdf2_hmac('sha256',key[:32].hex().encode(),encrypted[8:16],100000,48)
        dec=Cipher(algorithms.AES(material[:32]),modes.CBC(material[32:])).decryptor()
        pad=PKCS7(128).unpadder()
        raw=pad.update(dec.update(encrypted[16:])+dec.finalize())+pad.finalize()
        need(len(raw)==PAD)
        data=raw[2:2+int.from_bytes(raw[:2],'big')]
        shape(self.src,data,self.h)
        need(binding(g)==self.b)
        self.state='decoded'
        return data

    def commit_private(self,g,proof,nodes,status):
        self.step('decoded',g)
        need(proof is self.proof and proof.projection_sha256==self.h and proof.wire_sha256==self.wh)
        need(self.s.commit_private(g,proof,nodes,status) is True)
        self.state='sealed'
        return True
