"""In-domain bridge. No ability to obtain real credentials, open by name, score, fit or seal.
Trusted handles are supplied only by the independently authenticated development holder.
"""
import json
import numpy as np
from origin_ready import ENGINE, ORDER, DECISION, PLAN, ARM, POLICY, SEEDS, basis, canon, digest, is_sha, need, references
from reader_ready import identity
from native_s0 import Snapshot, View, indices

ROOT='/home/thsxw/wf_cg_dev_29o_a01'
ADMIN=ROOT+'/admin'
PRIVATE=ROOT+'/private'
FIELDS=(('center_gt_trajs',0,30,0,2),('center_gt_trajs_mask',0,30))

def _pair(pair):
    need(type(pair) is tuple and len(pair)==2,'two targets')
    xy,mask=pair
    need(xy is not mask and tuple(xy.shape[:1]) and len(xy.shape)==2 and xy.shape[0]>=30 and
         xy.shape[1]>=2 and len(mask.shape)==1 and mask.shape[0]>=30,'target layout')
    for d,kinds in ((xy,'fiu'),(mask,'biuf')):
        need(d.dtype.kind in kinds and d.is_virtual is False and d.external is None,'target dataset')
    return xy,mask

def _direct(ds,shape,where):
    # HDF5 source selection, not a slice on a materialized value. No fallback get, [()] or second read.
    out=np.empty(shape,dtype=ds.dtype,order='C')
    need(ds.read_direct(out,source_sel=where) is None,'limited transfer')
    return out

class Limited:
    def __init__(self,session,table,proof):
        self.session,self.table,self.proof=session,table,proof
        self.gets=0
        self.closed=self.stuck=False
    def get(self,key):
        need(not self.closed and not self.stuck and self.gets<len(self.table),'read spent')
        self.stuck=True
        expected,ref=self.table[self.gets]
        n=self.gets+1
        need(expected==key and self.proof.begin(n,key,FIELDS) is True,'read attempt')
        # resolve may only return authenticated native dataset handles. No bulk getters.
        xy,mask=_pair(self.session.resolve(ref,key))
        need(self.proof.same_pair(self.session,ref,key,xy,mask,FIELDS) is True,'dataset generation')
        a=_direct(xy,(30,2),np.s_[0:30,0:2])
        b=_direct(mask,(30,),np.s_[0:30])
        need(self.proof.complete(n,key,FIELDS) is True,'physical selection receipt')
        self.gets=n
        self.stuck=False
        return a,b
    def close(self):
        need(not self.closed,'duplicate close')
        self.closed=True
        result=self.session.close()
        need(result is None or result is True,'session close')
        return True

class _Meter:
    """One hash pass counted at the stream, then hand the same descriptor to the limited session."""
    def __init__(self,stream):
        self.raw=stream
        self.n=0
        self.starts=0
        self.reset=False
    def fileno(self):return self.raw.fileno()
    def tell(self):return self.raw.tell()
    def read(self,n):
        need(not self.reset and self.tell()==self.n and type(n) is int and n>0,'identity range')
        if self.n==0:self.starts+=1
        data=self.raw.read(n)
        need(type(data) is bytes and 0<len(data)<=n,'identity bytes')
        self.n+=len(data)
        return data
    def seek(self,n):
        need(not self.reset and n==0 and self.starts==1 and self.n==identity(self)[2] and
             self.tell()==self.n,'identity completion')
        self.reset=True
        self.raw.seek(0)
        need(self.tell()==0,'rewind')
    def close(self):return self.raw.close()
    @property
    def closed(self):return self.raw.closed

class Port:
    """A single independently released snapshot, binding, development lease and append-only witness."""
    def __init__(self,*,snapshot,src,expected_sha256,binding_bytes,authority,dev,proof):
        need(type(snapshot) is Snapshot and type(binding_bytes) is bytes and
             digest(binding_bytes)==expected_sha256,'new binding')
        b=json.loads(binding_bytes)
        c,r=b['common'],b['system']
        seed=snapshot.seed
        need(b['seed']==seed and b['arm']==ARM and b['windows']==len(snapshot.keys) and
             snapshot.source_id==basis(seed,src) and is_sha(snapshot.generation),'input generation')
        need(canon(snapshot.pins)==canon(dict(roster=c['roster'],columns=c['columns'],
                                               projection=r['projection'])),'projection commitment')
        self.receipt=dict(seed=seed,binding_sha256=expected_sha256,generation=snapshot.generation)
        self.envelope=canon(dict(arm=ARM,owner=DECISION,order=ORDER,registration=PLAN,seed=seed,
            profile=b['profile'],binding_sha256=expected_sha256,basis=snapshot.source_id,program=ENGINE,
            runtime=c['runtime'],reservation=r['reservation'],authorization=r['authorization'],
            prior=list(SEEDS[:SEEDS.index(seed)]),projection_rule=POLICY))
        self.seed,self.binding_sha256=seed,expected_sha256
        self.snap,self.src,self.auth,self.dev,self.proof=snapshot,src,authority,dev,proof
        self.phase=None
        self.seen=set()
        self.stream=self.reader=self.table=self.group_bytes=self.view=None
        self.active=self.proved=self.audited=self.taken=self.hash_verified=False
        self.next_key=0
    def confirm(self,phase,raw):
        following={None:'RESERVED_BEFORE_INPUTS','RESERVED_BEFORE_INPUTS':'PROJECTION_VERIFIED',
                   'PROJECTION_VERIFIED':'START','START':'RESERVED_BEFORE_DEV',
                   'RESERVED_BEFORE_DEV':'OPEN_ONCE','OPEN_ONCE':'FETCH',
                   'FETCH':'CLOSED' if self.next_key==len(self.snap.keys) else 'FETCH',
                   'CLOSED':'BEFORE_PRIVATE_WRITE','BEFORE_PRIVATE_WRITE':'RETURN'}
        need(phase==following.get(self.phase) and raw==self.envelope,'stage order')
        if phase=='PROJECTION_VERIFIED':
            need(self.view is not None and self.view.closed and self.view.finished,'projection close')
        if phase=='CLOSED':
            need(self.reader.closed and self.stream.closed and self.next_key==len(self.snap.keys),'source close')
        if phase=='BEFORE_PRIVATE_WRITE':need(self.proved and self.audited,'witness first')
        self.phase='STOP'
        need(self.auth.confirm(phase,raw,self.snap.generation) is True,'authority')
        if phase=='RESERVED_BEFORE_INPUTS':
            need(self.auth.projection(self.receipt.copy(),self.snap.source_id,canon(self.snap.pins),
                                      digest(canon(self.snap.keys))) is True,'external pins')
        self.phase=phase
        return True
    def document(self,name):
        need(name not in self.seen,'repeat document')
        self.seen.add(name)
        if name=='groups':
            need(self.phase=='RESERVED_BEFORE_DEV' and self.stream.reset and self.hash_verified is False,
                 'groups time')
            need(self.proof.whole_file(self.stream.raw,self.generation,self.stream.n,
                                       self.src['shared']['common']['dev_store']) is True,'hash witness')
            self.hash_verified=True
            raw=self.dev.groups()
            need(type(raw) is bytes and digest(raw)==self.src['shared']['common']['group_map'],'groups digest')
            self.group_bytes=raw
            return raw
        need(self.phase=='RESERVED_BEFORE_INPUTS' and name in self.snap.docs,'snapshot only')
        return self.snap.docs[name]
    def cache(self,raw):
        need(self.phase=='RESERVED_BEFORE_INPUTS' and raw is self.snap.docs['cache_index'],'cache origin')
        return indices(self.snap.docs,self.src)[0]
    def open_s0(self,header,index):
        need(self.phase=='RESERVED_BEFORE_INPUTS' and self.view is None and
             header is self.snap.docs['ledger_header'] and index is self.snap.docs['ledger_index'],'S0 view')
        self.view=View(json.loads(index),self.snap,self.auth)
        return self.view
    def acquire_dev(self):
        need(self.phase=='RESERVED_BEFORE_DEV' and not self.active,'source time')
        self.active=True
        # Holder must execute the original development split gate and durable access reservation here.
        gate=self.dev.admit(self.receipt.copy(),PLAN,FIELDS)
        need(type(gate) is dict and canon(gate)==canon(dict(split='dev',purpose='scoring',
             unlocked=True,registration_sha256=PLAN)) and
             self.proof.admission(self.receipt.copy(),gate,FIELDS) is True,'development split')
        self.stream=_Meter(self.dev.acquire())
        return self.stream
    def same_store(self,f,ident):
        need(f is self.stream and identity(f)==ident,'descriptor')
        if not hasattr(self,'generation'):
            self.generation=ident
        return self.generation==ident and self.proof.same_store(f.raw,ident) is True
    def confirm_group_keys(self,raw,keys):
        need(self.phase=='RESERVED_BEFORE_DEV' and raw is self.group_bytes and keys==self.snap.keys and
             self.table is None and self.hash_verified,'group scope')
        # Only the original resolver knows the registered group encoding. No fallback or fabricated group path.
        table=tuple(self.dev.resolve_groups(raw,keys))
        need(len(table)==len(keys) and all(type(pair) is tuple and len(pair)==2 and pair[0]==key
             and pair[1] is not None for pair,key in zip(table,keys)),'group alignment')
        need(self.proof.mapping(raw,table,keys) is True,'group proof')
        self.table=table
        return True
    def open_reader(self,f,raw,keys):
        need(self.phase=='OPEN_ONCE' and self.reader is None and self.table is not None and
             self.stream is f and self.group_bytes is raw and keys==self.snap.keys and
             f.reset and f.tell()==0 and identity(f)==self.generation,'reader arguments')
        session=self.dev.open_limited(f.raw,raw,self.table,FIELDS)
        self.reader=Limited(session,self.table,self.proof)
        return self.reader
    def same_reader(self,reader,f,gen):
        return (reader is self.reader and self.stream is f and self.generation==gen and
                self.proof.same_reader(reader.session,f.raw,gen,FIELDS) is True)
    def confirm_key(self,reader,key,n):
        need(reader is self.reader and self.phase=='FETCH' and self.next_key+1==n==reader.gets
             and self.snap.keys[self.next_key]==key and self.proof.key(n,key) is True,'ordered read')
        self.next_key=n
        return True
    def confirm_closed(self,reader,keys,attempts,full):
        return (reader is self.reader and reader.closed and keys==self.snap.keys and
                self.proof.closed(reader.session,attempts,full) is True)
    def close_receipt(self,seed,pin,opens,hashes,attempts,lookups):
        need(not self.proved and self.phase=='CLOSED' and (seed,pin)==(self.seed,self.binding_sha256)
             and self.stream.closed and self.reader.closed and self.hash_verified and
             self.stream.starts==opens==hashes==1 and
             attempts==lookups==self.reader.gets==self.next_key==len(self.snap.keys),'accounting')
        need(self.proof.end(self.receipt.copy()) is True,'journal close')
        self.proved=True
        return True
    def audit_source(self,seed,binding_sha256):
        need(self.proved and not self.taken and self.phase=='CLOSED' and
             (seed,binding_sha256)==(self.seed,self.binding_sha256),'audit once')
        self.taken=True
        # Independently authenticated observation. No expected counts are supplied to journal().
        record=self.proof.journal(self.receipt.copy())
        need(type(record) is dict and set(record)=={'scope','activations','h5_checks','attempts',
            'completed','closed','generation'} and canon(record['scope'])==canon(self.receipt) and record['closed'] is True,
            'journal identity')
        attempted,done=record['attempts'],record['completed']
        need(type(attempted) in (list,tuple) and type(done) in (list,tuple) and
             all(type(k) is str and k for seq in (attempted,done) for k in seq) and
             tuple(attempted)==tuple(done)==self.snap.keys,'journal key order')
        need(type(record['activations']) is type(record['h5_checks']) is int and
             record['activations']==record['h5_checks']==1,'journal passes')
        # The witness supplies the five descriptor fields independently of the snapshot hash in scope.
        observed=record['generation']
        need(type(observed) in (list,tuple) and len(observed)==5 and
             type(self.generation) is tuple and
             all(type(x) is int for seq in (observed,self.generation) for x in seq) and
             tuple(observed)==self.generation,'journal descriptor')
        result=dict(seed=seed,binding_sha256=binding_sha256,activations=record['activations'],
                    h5_checks=record['h5_checks'],fetches=len(done),unique=len(set(done)),
                    keys_sha256=digest(canon(done)),closed=record['closed'],
                    attempts=len(attempted),lookups=len(done),generation=tuple(observed))
        self.audited=True
        return result

def bind(*,snapshot,original_code,review_bytes,expected_sha256,binding_bytes,authority,dev,proof):
    need(type(snapshot) is Snapshot and type(snapshot.seed) is int and snapshot.seed in SEEDS and
         len(snapshot.keys)==2915 and json.loads(binding_bytes)['profile']=='BOUND_DEV','registered profile')
    src=references(original_code,review_bytes)[snapshot.seed]
    return Port(snapshot=snapshot,src=src,expected_sha256=expected_sha256,binding_bytes=binding_bytes,
                authority=authority,dev=dev,proof=proof)
