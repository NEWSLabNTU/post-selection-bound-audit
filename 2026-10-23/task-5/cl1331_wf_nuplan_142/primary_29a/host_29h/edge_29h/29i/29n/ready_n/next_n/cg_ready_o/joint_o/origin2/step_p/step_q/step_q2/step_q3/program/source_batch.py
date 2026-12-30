"""Original source custodian process only. Never give this object or its memory to a worker."""
import json
import os
from threading import Lock
import native_s0
from origin_ready import (SEEDS, DECISION, ENGINE, PLAN, POLICY, ORDER, FROZEN_PAGE, FILES,
                          references, basis, canon, digest, need)
from transfer_o import stamp, target, encode, plan_bytes, binding, document_pins

def _identifier(s):
    return type(s) is str and bool(s.strip())

class _Claim:
    """Consume a prior batch reservation. Reuse common immutable bytes only with a fresh witness."""
    def __init__(self,owner,seed,claim,shared):
        self.owner,self.seed,self.claim,self.shared=owner,seed,claim,shared
        self.generation=None
        self.seen=set()
        self.pins=document_pins(owner.sources[seed])
    def reserve_public_inputs(self,seed,source_id):
        need(self.generation is None and seed==self.seed and
             source_id==basis(seed,self.owner.sources[seed]),'pre-claim')
        token=self.owner.keeper.reserve_public_inputs(seed,source_id)
        need(stamp(token) and self.owner.witness.input_scope(
             self.owner.context,self.claim,token) is True,'source occupation')
        self.generation=token
        return token
    def document(self,generation,name):
        need(self.generation==generation and stamp(generation) and name in self.pins and
             name not in self.seen,'document once')
        self.seen.add(name)
        common=name in (*FILES,'manifest','folds','cache_index')
        if common and name in self.shared:
            body=self.shared[name]
        else:
            body=self.owner.keeper.document(generation,name)
            if common:self.shared[name]=body
        need(type(body) is bytes and digest(body)==self.pins[name] and
             self.owner.witness.same_document(self.claim,generation,name,self.pins[name]) is True,
             'document origin')
        return body
    def shard(self,generation,key,sha):
        need(self.generation==generation and stamp(generation) and key not in self.seen
             and self.seen.issuperset(self.pins),'shard once')
        self.seen.add(key)
        return self.owner.keeper.shard(generation,key,sha)
    def verified(self,generation,key,sha):
        return self.owner.keeper.verified(generation,key,sha)
    def attest(self,*args):
        return self.owner.keeper.attest(*args)

class Batch:
    """No license generation or standalone entry. External custody holds the authoritative journal."""
    def __init__(self,*,original_code,review_bytes,batch,runtime,keeper,witness):
        need(_identifier(batch) and stamp(runtime) and keeper is not witness,'custody roles')
        self.sources=references(original_code,review_bytes)
        self.code,self.review=original_code,review_bytes
        self.batch,self.runtime,self.keeper,self.witness=batch,runtime,keeper,witness
        self.context=canon(dict(batch=batch,owner=DECISION,scope=ORDER,page=FROZEN_PAGE,
                           program=ENGINE,registration=PLAN,policy=POLICY,runtime=runtime,
                           sources=[[s,basis(s,self.sources[s])] for s in SEEDS]))
        self._lock=Lock()
        self._pid=os.getpid()
        self._state='NEW'
        self._queue={}
        self._delivered=[]
    def __reduce__(self):
        raise TypeError('no batch export')
    def _begin(self,stage):
        need(os.getpid()==self._pid and self._state==stage,'custody stage')
        self._state='STOP'
    def prepare(self):
        with self._lock:
            self._begin('NEW')
            # The independent side checks original references, software, coverage, protection and
            # isolation before the one durable reservation. No new binding exists at this point.
            need(self.witness.preflight(self.context) is True,'capabilities')
            rows=self.keeper.reserve_batch(self.context)
            need(type(rows) is tuple and len(rows)==3,'batch occupation')
            issued=set()
            anchors=set()
            claims=[]
            for seed,row in zip(SEEDS,rows):
                need(type(row) is tuple and len(row)==4 and type(row[0]) is int
                     and row[0]==seed and _identifier(row[1]) and row[1] not in issued
                     and row[1] not in {'wf%d_a01'%s for s in SEEDS},'ordered new issues')
                _,issue,auth,slot=row
                issued.add(issue)
                need(type(auth) is bytes and type(slot) is bytes and auth and slot,'prior originals')
                a,b=digest(auth),digest(slot)
                need(a!=b and not anchors.intersection((a,b)) and
                     all(x['historical_index'] not in (a,b) for x in self.sources.values()),
                     'prior uniqueness')
                anchors.update((a,b))
                claims.append((seed,issue,a,b))
            need(self.witness.reservations(self.context,rows) is True,'prior evidence')
            shared={}
            entries=[]
            common=None
            for claim in claims:
                s=claim[0]
                scoped=_Claim(self,s,claim,shared)
                snap=native_s0.capture(seed=s,original_code=self.code,review_bytes=self.review,keeper=scoped)
                need(snap.seed==s and len(snap.keys)==2915 and snap.generation==scoped.generation,
                     'member capture')
                summary,frames=encode(snap,self.sources[s])
                identity=(snap.keys,snap.pins['columns'],snap.pins['roster'])
                if common is not None:need(identity==common,'shared roster')
                common=identity
                need(self.witness.captured(self.context,claim,summary) is True,'projection evidence')
                self._queue[s]=(summary,frames)
                entries.append((claim,summary))
            self.entries=tuple(entries)
            need(self.witness.projections(self.context,self.entries) is True,'all projections')
            # No provisional binding, placeholder pin, unlock, group or development source above.
            out=[]
            for (s,issue,a,b),summary in self.entries:
                raw=binding(s,self.sources[s],summary,self.runtime,a,b)
                need(digest(raw) not in anchors,'distinct final binding')
                out.append((s,issue,raw))
            self._bindings=tuple(out)
            self._state='PENDING'
            return self._bindings
    def accept(self,plan):
        with self._lock:
            self._begin('PENDING')
            raw=plan_bytes(plan)
            targets=tuple((s,i,digest(b)) for s,i,b in self._bindings)
            need((plan.batch,plan.runtime)==(self.batch,self.runtime) and
                 tuple((t.seed,t.issue,t.expected_sha256) for t in plan.tickets)==targets,'final tickets')
            need(self.witness.bindings(self.context,self.entries,self._bindings,raw) is True
                 and plan_bytes(plan)==raw,'independent ticket check')
            self._plan,self._plan_raw=plan,raw
            self._state='READY'
            return True
    def deliver(self,seed,pid,sender):
        """Called inside the original custody process, on an authenticated child-only endpoint."""
        with self._lock:
            try:
                self._begin('READY')
                pos=len(self._delivered)
                need(pos<3 and type(seed) is int and seed==SEEDS[pos] and
                     type(pid) is int and pid>0 and pid!=self._pid and
                     all(other!=pid for _,other in self._delivered),'isolated target')
                need(plan_bytes(self._plan)==self._plan_raw,'plan unchanged')
                address=target(self._plan,seed,pid,self._bindings[pos][2])
                summary,frames=self._queue[seed]
                need(self.witness.previous(address,tuple(self._delivered)) is True,'predecessors')
                need(self.witness.release(address,summary,sender) is True,'child release')
                del self._queue[seed]
                for frame in frames:sender.send_bytes(frame)
            finally:
                sender.close()
            self._delivered.append((seed,pid))
            self._state='READY' if self._queue else 'SENT'
            # Delivery is never evidence of acceptance, exit, sealing or permission for another member.
            return True
