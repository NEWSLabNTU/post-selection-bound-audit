"""Optional in-process budget port for the previous connect29.run.
No independent access, serialization, body retention, output or retry here.
Lengths are internal. They cannot confer authority or prove a receipt.
"""
import struct
from types import SimpleNamespace as NS
from budget29d import FIXED, KINDS


class AccountingError(RuntimeError):
    pass


class LengthMeter:
    __slots__ = ('_sizes','_next','_bad','_entered','_done')

    def __init__(self):
        self._sizes=bytearray(FIXED)
        self._next=0
        self._bad=self._entered=self._done=False

    def _note(self,kind,value,read):
        if self._bad or not self._entered or self._done:
            raise AccountingError('closed')
        self._bad=True
        i=self._next
        if (i>=2*len(KINDS) or i%2!=int(read) or kind!=KINDS[i//2]
                or type(value) is not bytes or not value):
            raise AccountingError('slot')
        n=len(value)
        if read and struct.unpack_from('<Q',self._sizes,(i-1)*8)[0]!=n:
            raise AccountingError('length')
        struct.pack_into('<Q',self._sizes,i*8,n)
        self._next+=1
        self._bad=False

    def run(self, connect, service, lib, scope, packs, day, versions, observed, site, emit,
            *,authority,directory,writer_id,reader):
        """Preserve connect29 arguments, data identities, checks and return value."""
        if self._entered:
            raise AccountingError('spent')
        self._entered=True
        meter=self
        class Proxy:
            def __getattr__(self,key):
                return getattr(site,key)
            def encode(self,k,obj):
                data=site.encode(k,obj)
                meter._note(k,data,False)
                return data

        class Observer:
            @property
            def identity(self):
                return reader.identity
            def lookup(self,b,k):
                result=reader.lookup(b,k)
                meter._note(k,result[4],True)
                return result
        try:
            out=connect.run(service,lib,scope,packs,day,versions,observed,Proxy(),emit,
                            authority=authority,directory=directory,writer_id=writer_id,
                            reader=Observer())
            if self._bad or self._next!=2*len(KINDS):
                raise AccountingError('incomplete')
            self._done=True
            return out
        except BaseException:
            self._bad=True
            raise

    def lengths(self):
        if self._bad or not self._done:
            raise AccountingError('unavailable')
        return {k:struct.unpack_from('<Q',self._sizes,i*16)[0] for i,k in enumerate(KINDS)}
