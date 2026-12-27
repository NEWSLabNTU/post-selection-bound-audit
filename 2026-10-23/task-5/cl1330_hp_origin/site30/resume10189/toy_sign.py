"""Only for the temporary isolated toy harness, no key input or persistence."""
import os,ctypes as c
from custody30.verify import Public
lib=c.CDLL('/usr/lib/x86_64-linux-gnu/libcrypto.so.3')
P,B,N,I=c.c_void_p,c.c_char_p,c.c_size_t,c.c_int
def api(name,r,*a):
    f=getattr(lib,name)
    f.restype=r
    f.argtypes=list(a)
    return f
new=api('EVP_PKEY_new_raw_private_key_ex',P,P,B,B,P,N)
rawpub=api('EVP_PKEY_get_raw_public_key',I,P,P,P)
ctx=api('EVP_MD_CTX_new',P)
init=api('EVP_DigestSignInit',I,P,P,P,P,P)
sign=api('EVP_DigestSign',I,P,P,P,P,N)
release=api('EVP_MD_CTX_free',None,P)
class Ed25519PrivateKey:
    @classmethod
    def generate(cls):return cls()
    def __init__(self):
        self.k=new(None,b'ED25519',None,os.urandom(32),32)
        a=c.create_string_buffer(32)
        n=N(32)
        assert self.k and rawpub(self.k,a,c.byref(n))==1 and n.value==32
        self.pk=a.raw
    def public_key(self):return Ed25519PublicKey.from_public_bytes(self.pk)
    def sign(self,b):
        q=ctx()
        a=c.create_string_buffer(64)
        n=N(64)
        try:
            assert q and init(q,None,None,None,self.k)==1
            assert sign(q,a,c.byref(n),b,len(b))==1 and n.value==64
            return a.raw
        finally:release(q)
class Ed25519PublicKey(Public):
    @classmethod
    def from_public_bytes(cls,b):return cls(b.hex())
    def public_bytes(self,*args):return self.public_bytes_raw()
class Encoding:Raw='raw'
class PublicFormat:Raw='raw'
