"""Private in-namespace I/O. No role receives the complete set of capabilities."""
import hashlib,json,os,sys
from contextlib import contextmanager
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from cpu_origin import pack,sha,create,stable
from history import need
from transfer import BrokerStream,ModelStream
OUT=Path('/out')

def bound(path,d):
    with path.open('rb') as f:
        before=stable(f.fileno())
        data=f.read()
        need(stable(f.fileno())==before and sha(data)==d)
    return json.loads(data)

class ClosedIndex:
    def __init__(self,pin,origin,history):
        self.pin=pin
        self.count=origin['ego']
        self.keys=[tuple(k) for k in bound(Path('/index/roster.private'),origin['roster'])]
        need(len(self.keys)==self.count==len(set(self.keys)))
        if history:
            self.ids=bound(Path('/index/identity.private'),origin['projection'])
    def projected_pairs(self,rid):return self.ids[rid].items()
    @contextmanager
    def ordered_keys(self,pin):
        need(pin==self.pin)
        yield iter(self.keys)

class Sink:
    def __init__(self,request,grant,name):
        self.request=request
        self.grant=grant
        self.name=name
        self.f=(OUT/name).open('xb')
        self.digest=hashlib.sha256()
        self.keys=[]
        self.done=False
    def write(self,row):
        b=pack(row)
        need(self.f.write(b)==len(b))
        self.digest.update(b)
    def publish(self,other):
        need(not self.done)
        self.f.flush()
        os.fsync(self.f.fileno())
        self.f.close()
        files={self.name:self.digest.hexdigest(),**other}
        self.done=True
        return create(OUT/'candidate.json',pack(dict(request=self.request,grant=self.grant,files=files)))

class Predictions(Sink):
    def append(self,key,top,mix,j,kept,miss):
        ids=list(map(int,kept))
        need(len(set(ids))==len(ids)==6 and all(0<=i<64 for i in ids))
        need(0<=j<64 and bool(miss)==(j not in ids))
        need(top.shape==mix.shape==(30,2) and np.isfinite(top).all() and np.isfinite(mix).all())
        self.keys.append(key)
        self.write([key,top.tolist(),mix.tolist(),int(j),ids,bool(miss)])
        return True
    def seal(self):
        need(self.completion() is True and len(self.keys)==self.request['ego'])
        need(sha(pack(self.keys))==self.request['roster'])
        return self.publish({})

class Residuals(Sink):
    def append(self,key,speed,top,mix,cv,ade):
        self.write([key,float(speed),top.tolist(),mix.tolist(),cv.tolist(),float(ade)])
        return True
    def close_with_table(self,cuts,values,n):
        need(self.site.pair_counts['all']==self.request['ego'])
        summary=pack(dict(cuts=cuts.tolist(),values=values.tolist(),support=n.tolist(),
                          eligibility=self.site.pair_counts))
        return self.publish({'fit.private':create(OUT/'fit.private',summary)})

class BrokerIO:
    @contextmanager
    def private_history_pipe(self,pin):
        need(pin==self.pin)
        stream=BrokerStream(self.binding)
        yield stream
        need(stream.complete())

class ModelIO:
    @contextmanager
    def projected_history(self,pin):
        need(pin==self.pin)
        stream=ModelStream(self.binding)
        yield stream
        need(stream.complete())
    @contextmanager
    def exclusive_sink(self,pin,completion):
        need(pin==self.pin)
        sink=Predictions(self.request,self.grant,'predictions.private')
        sink.completion=completion
        try:
            yield sink
            need(sink.done)
        finally:sink.f.close()

class PairIO:
    def private_pair_counts(self,pin,counts):
        need(pin==self.pin and not hasattr(self,'pair_counts'))
        self.pair_counts=dict(counts)
    @contextmanager
    def closed_predictions(self,pin):
        need(pin==self.pin and self.prediction_closed(pin) is True)
        with Path('/input/predictions.private').open('rb') as f:
            before=stable(f.fileno())
            h=hashlib.sha256()
            def records():
                for line in f:
                    h.update(line)
                    k,top,mix,j,kept,miss=json.loads(line)
                    need(0<=j<64 and len(kept)==len(set(kept))==6 and miss==(j not in kept))
                    top,mix=np.asarray(top,dtype=np.float64),np.asarray(mix,dtype=np.float64)
                    need(top.shape==mix.shape==(30,2) and np.isfinite(top).all() and np.isfinite(mix).all())
                    yield SimpleNamespace(key=tuple(k),top=top,mix=mix)
            yield records()
            need(f.tell()==before[2] and stable(f.fileno())==before and h.hexdigest()==self.request['predictions'])
    @contextmanager
    def exclusive_residuals(self,pin):
        need(pin==self.pin)
        sink=Residuals(self.request,self.grant,'residuals.private')
        sink.site=self
        try:
            yield sink
            need(sink.done)
        finally:sink.f.close()
