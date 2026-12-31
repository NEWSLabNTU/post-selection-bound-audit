"""Development cursor. No pathname open, split unlock, privilege or fallback data source in this file."""
import hashlib, os, stat
import numpy as np
from origin_ready import need, digest
from projection_ready import snapshot

def identity(file):
    s=os.fstat(file.fileno())
    need(stat.S_ISREG(s.st_mode) and s.st_size>0,'store descriptor')
    return s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns

class DevelopmentCursor:
    def __init__(self,seed,binding_sha256,keys,expected,port,check):
        self.seed=seed
        self.binding_sha256=binding_sha256
        self.keys=keys
        self.expected=expected
        self.port=port
        self.check=check
        self.lookups=self.attempts=self.hashes=self.opens=0
        self.stream=self.reader=None
        self.closed=self.invalid=self.finished=False
        self.opened=False
    def _open(self):
        need(not self.opened,'second open')
        self.opened=True
        self.check('RESERVED_BEFORE_DEV')
        # One leased, regular, already authorized descriptor. No retry by name.
        self.opens+=1
        f=self.stream=self.port.acquire_dev()
        before=self.generation=identity(f)
        need(self.port.same_store(f,before) is True and f.tell()==0,'origin')
        h=hashlib.sha256()
        self.hashes+=1
        size=0
        while size<before[2]:
            piece=f.read(min(1<<20,before[2]-size))
            need(type(piece) is bytes and 0<len(piece)<=before[2]-size,'store coverage')
            size+=len(piece)
            h.update(piece)
        need(size==before[2] and identity(f)==before and h.hexdigest()==self.expected['dev_store'],'store identity')
        f.seek(0)
        group=snapshot(self.port,'groups',self.expected['group_map'])
        need(self.port.confirm_group_keys(group,self.keys) is True,'group order')
        # Holder performs the original dev split check before acquire_dev. No synthetic fallback.
        self.check('OPEN_ONCE')
        self.reader=self.port.open_reader(f,group,self.keys)
        need(self.port.same_reader(self.reader,f,before) is True and type(self.reader.gets) is int and
             self.reader.gets==0,'reader generation')

    def fetch(self,key):
        need(not self.invalid and not self.closed and not self.finished,'cursor spent')
        self.invalid=True
        need(self.attempts<len(self.keys) and key==self.keys[self.attempts],'cursor order')
        if not self.opened:
            self._open()
        self.check('FETCH')
        need(identity(self.stream)==self.generation and self.reader.gets==self.attempts,'reader progress')
        self.attempts+=1
        pair=self.reader.get(key)
        need(type(pair) in (tuple,list) and len(pair)==2,'reader tuple')
        need(type(self.reader.gets) is int and self.reader.gets==self.attempts and
             self.port.confirm_key(self.reader,key,self.attempts) is True,'read acknowledgement')
        x,m=(np.asarray(x) for x in pair)
        need(m.ndim==1 and m.size>=30 and m.dtype.kind in 'biuf' and
             np.isin(m[:30],[0,1]).all() and (m[:30]==1).all(),'validity')
        need(x.ndim==2 and x.shape[0]>=30 and x.shape[1]>=2 and x.dtype.kind in 'fiu','coordinates')
        xy=x[:30,:2].astype(np.float64,copy=True)
        need(np.isfinite(xy).all(),'finite xy')
        self.lookups+=1
        self.invalid=False
        return key,xy,m[:30].copy()

    def _close(self,full):
        if self.closed:
            return
        self.closed=True
        try:
            if self.reader is not None:
                status=self.reader.close()
                need(status is None or status is True,'reader close')
                # An old void close is insufficient without positive independent proof.
                need(self.port.confirm_closed(self.reader,self.keys,self.attempts,full) is True,'close proof')
                if full:
                    need(type(self.reader.gets) is int and self.reader.gets==len(self.keys),'closed coverage')
            if full:
                need(identity(self.stream)==self.generation and self.port.same_store(
                     self.stream,self.generation) is True,'generation changed')
        finally:
            if self.stream is not None:
                status=self.stream.close()
                need((status is None or status is True) and self.stream.closed is True,'descriptor close')

    def finish(self,n):
        need(not self.invalid and not self.finished and not self.closed,'already finished')
        self.invalid=True
        need(type(n) is int and n==len(self.keys)==self.lookups==self.attempts and
             self.opens==self.hashes==1,'coverage')
        self._close(True)
        self.check('CLOSED')
        need(self.port.close_receipt(self.seed,self.binding_sha256,self.opens,self.hashes,
                                     self.attempts,self.lookups) is True,'coverage receipt')
        self.finished=True
        self.invalid=False
        return True

    def abort(self):
        self.invalid=True
        self._close(False)
