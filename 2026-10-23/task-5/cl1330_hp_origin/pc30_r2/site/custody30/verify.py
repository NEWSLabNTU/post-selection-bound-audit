"""Ed25519 verify only, via OpenSSL 3 EVP. No provider search or fallback to toy keys."""
import ctypes as c
from .channel import need
class Public:
    def __init__(self,hexkey):
        self.raw=bytes.fromhex(hexkey)
        need(len(self.raw)==32)
        lib=c.CDLL('/usr/lib/x86_64-linux-gnu/libcrypto.so.3')
        def api(name,result,*args):
            f=getattr(lib,name)
            f.restype=result
            f.argtypes=list(args)
            return f
        P,B,N,I=c.c_void_p,c.c_char_p,c.c_size_t,c.c_int
        self.key=api('EVP_PKEY_new_raw_public_key_ex',P,P,B,B,B,N)
        self.free=api('EVP_PKEY_free',None,P)
        self.newctx=api('EVP_MD_CTX_new',P)
        self.endctx=api('EVP_MD_CTX_free',None,P)
        self.init=api('EVP_DigestVerifyInit',I,P,P,P,P,P)
        self.check=api('EVP_DigestVerify',I,P,B,N,B,N)
    def public_bytes_raw(self):return self.raw
    def verify(self,sig,msg):
        need(type(sig) is bytes and len(sig)==64 and type(msg) is bytes)
        k=self.key(None,b'ED25519',None,self.raw,len(self.raw))
        need(k)
        try:
            ctx=self.newctx()
            need(ctx)
            try:
                need(self.init(ctx,None,None,None,k)==1)
                need(self.check(ctx,sig,len(sig),msg,len(msg))==1)
            finally:self.endctx(ctx)
        finally:self.free(k)
