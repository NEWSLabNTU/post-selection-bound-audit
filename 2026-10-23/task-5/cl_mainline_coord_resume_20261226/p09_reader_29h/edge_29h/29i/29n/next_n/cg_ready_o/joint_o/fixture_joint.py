"""Fictional PC fixtures for the new junction only. Never deploy."""
import csv
import io
import json
from pathlib import Path
import numpy as np
import cg_single as cg
import origin_ready as native
import reader_ready as rr
import cg_supervisor_o as sup

N = 6
STORE = b'fiction, no H5 or research inputs'
KEYS = tuple('toy-%d'%i for i in range(N))
H, W = sup.digest, sup.wire


def csv_data(rows):
    out = io.StringIO()
    wr = csv.DictWriter(out,fieldnames=list(rows[0]))
    wr.writeheader()
    wr.writerows(rows)
    return out.getvalue().encode()


def array(a):
    stream = io.BytesIO()
    np.save(stream,a,allow_pickle=False)
    return stream.getvalue()


class Fiction:
    def __init__(self,seed):
        d = self.docs = {}
        days = ['d'+str(i) for i in range(N)]
        ranks = sorted(days,key=lambda x:H(('selector-fold-v1|'+x).encode()))
        folds = {day:ranks.index(day)%5 for day in days}
        d['folds'] = csv_data([dict(vehicle_day=x,sha256=H(('selector-fold-v1|'+x).encode()),
                        city_stratum='toy',rank_in_stratum=ranks.index(x),fold=folds[x]) for x in days])
        ev,wi,idx,windows,independent = [],[],[],[],[]
        self.s0 = {}
        for i,key in enumerate(KEYS):
            day,rec = days[i],'rec'+str(i)
            count = int(i<N-1)
            ev.append(dict(window_id=key,vehicle_day=day,city_stratum='toy',recording_id=rec,
                           fold=folds[day],N_w=31+count,L_w=count,replaceable=count,
                           widx=i,ego_speed_t0_mps=2))
            pairs = tuple((s,0) for s in range(1,32)) if count else ()
            if count:
                wi.append(dict(window_id=key,widx=i,n_rows=31,row_offset=i*31,cand_offset=i))
                idx.extend((i,s,j) for s,j in pairs)
            windows.append(dict(window_id=key,vehicle_day=day,key=dict(recording_id=rec),
                slot_ids=list(range(32)),candidate_ids=[42] if count else [],
                actions=[dict(kind='S0')]+[dict(kind='R',slot=s,candidate=j) for s,j in pairs]))
            modes=np.full((6,30,2),.01*(seed-cg.SEEDS[0]+i))
            prob=np.array([.5,.1,.1,.1,.1,.1])
            self.s0[key]=(key,H(W([seed,key])),modes,prob,0)
            independent.append(cg.Window(key,day,'toy',rec,folds[day],2.,31+count,
                ('000000000000:42',) if count else (),pairs,(0.,)*18,modes,prob,0))
        self.windows=windows
        d['eval_windows.csv']=csv_data(ev)
        d['windows_index.csv']=csv_data(wi)
        d['index_oi.npy']=array(np.array(idx,dtype=np.int64))
        d['x_o.npy']=array(np.zeros((31*(N-1),43)))
        for k in ('hcv_m_o.npy','hcv_m_i.npy'):
            d[k]=array(np.zeros(1))
        d['columns_v1_0.csv']=b'fiction\n'
        members={k:H(d[k]) for k in native.FILES}
        d['manifest']=W({k:dict(sha256=v) for k,v in members.items()})
        d['groups']=W(KEYS)
        d['cache_index']=W(dict(bindings=dict(h5_sha256=H(STORE)),windows=windows))
        model=dict(checkpoint_sha256=H(W(['checkpoint',seed])))
        d['ledger_header']=W(dict(packing='formal',batch_size=1,cache_sha256=H(d['cache_index']),model=model))
        d['ledger_index']=W([seed,KEYS])
        common=dict(features=H(d['manifest']),folds=H(d['folds']),cache_index=H(d['cache_index']),
                    eval_list=members['eval_windows.csv'],dev_store=H(STORE),group_map=H(d['groups']))
        system=dict(checkpoint=model['checkpoint_sha256'],ledger_header=H(d['ledger_header']),
                    ledger_index=H(d['ledger_index']))
        counts=[sum(f==k for f in folds.values()) for k in range(5)]
        self.src=dict(shared=dict(common=common,members=members,fold_counts=[
            [n,n,n,n-int(folds[days[-1]]==k)] for k,n in enumerate(counts)]),
            system=system,model=model,batch=1,historical_index=H(b'fictional old'))
        projection=cg.project(tuple(independent))
        self.raw=W(dict(arm=cg.ARM,seed=seed,profile='PC_SYNTHETIC',windows=N,days=N,
            common=dict(common,scope=native.ORDER,registration=native.PLAN,program=native.ENGINE,
                        runtime=H(b'pc'),columns=projection['columns'],roster=projection['roster']),
            system=dict(system,projection=projection['projection'],reservation=H(W(['r',seed])),
                        authorization=H(W(['a',seed])))))
        self.seed=seed


class File:
    def __init__(self,path,log):
        self.f=path.open('rb')
        self.log=log
        log.append('open')
    def __getattr__(self,k):
        return getattr(self.f,k)
    def read(self,n):
        piece=self.f.read(n)
        if piece==STORE:
            self.log.append('whole')
        return piece
    def close(self):
        self.f.close()
        self.log.append('descriptor closed')


class Reader:
    def __init__(self,op):
        self.op=op
        self.gets=0
        self.closed=False
    def get(self,key):
        self.op.calls.append(key)
        if len(self.op.calls)==3 and self.op.case in ('get','get_no_proof'):
            raise ValueError('third get')
        self.gets+=1
        self.op.returned.append(key)
        return np.zeros((30,2)),np.ones(30,dtype=int)
    def close(self):
        self.closed=True
        self.op.log.append('reader closed')


class Port:
    def __init__(self,plan,fixture):
        self.plan,self.f,self.case=plan,fixture,plan.batch
        self.names,self.log,self.calls,self.returned=[],[],[],[]
        self.phases=[]
        self.file=self.reader=None
        self.closed=[]
        self.windows=self.f.windows
        self.s0closed=False
        self.origin=None
    def document(self,name):
        return self.f.docs[name]
    def confirm(self,phase,envelope):
        seed=self.f.seed
        b=json.loads(self.f.raw)
        expected=dict(arm=cg.ARM,owner=native.DECISION,order=native.ORDER,registration=native.PLAN,
            seed=seed,profile='PC_SYNTHETIC',binding_sha256=H(self.f.raw),basis=native.basis(seed,self.f.src),
            program=sup.PROGRAM,runtime=self.plan.runtime,reservation=b['system']['reservation'],
            authorization=b['system']['authorization'],prior=list(cg.SEEDS[:cg.SEEDS.index(seed)]),
            projection_rule=native.POLICY)
        self.phases.append(phase)
        return (envelope==W(expected) and self.case!=phase
                and sup._record(self.plan,seed,'consumed')['scope']['ticket']['seed']==seed)
    def cache(self,body):
        return json.loads(body)
    def open_s0(self,raw,index):
        sup.need(raw==self.f.docs['ledger_header'] and index==self.f.docs['ledger_index'],'source')
        return self
    def read_s0(self,row):
        key=row['window_id']
        self.names.append(key)
        return self.f.s0[key]
    def verified(self,row,seal):
        return seal==H(W([self.f.seed,row['window_id']]))
    def finish(self,keys):
        return keys==tuple(self.names)==KEYS
    def close(self):
        self.s0closed=True
        return self.s0closed
    def acquire_dev(self):
        sup.need(sup._record(self.plan,self.f.seed,'opening')['ticket']['seed']==self.f.seed,'early')
        self.file=File(Path(self.plan.admin.path)/'synthetic.stream',self.log)
        self.origin=rr.identity(self.file)
        return self.file
    def same_store(self,f,g):
        return f is self.file and g==self.origin
    def confirm_group_keys(self,raw,keys):
        return raw==W(KEYS) and keys==KEYS
    def open_reader(self,f,groups,keys):
        sup.need(f is self.file and groups==W(KEYS) and keys==KEYS,'reader')
        self.reader=Reader(self)
        return self.reader
    def same_reader(self,r,f,g):
        return r is self.reader and self.same_store(f,g)
    def confirm_key(self,r,key,n):
        return r is self.reader and key==KEYS[n-1] and n==len(self.returned)
    def confirm_closed(self,r,keys,n,full):
        self.closed.append((r is self.reader and r.closed,full,n))
        return (self.case!='get_no_proof' and r is self.reader and r.closed and keys==KEYS
                and n==len(self.calls))
    def close_receipt(self,s,d,o,h,a,n):
        return (s==self.f.seed and d==H(self.f.raw) and o==self.log.count('open')==1
                and h==self.log.count('whole')==1 and a==len(self.calls)
                and n==len(self.returned) and self.closed==[(True,True,N)])
    def audit(self,s,d):
        # Counts from the simulated operator at the descriptor/get boundary.
        return dict(seed=self.f.seed,binding_sha256=H(self.f.raw),activations=self.log.count('open'),
                    h5_checks=self.log.count('whole'),fetches=len(self.returned),
                    unique=len(set(self.returned)),keys_sha256=H(W(self.returned)),
                    closed=self.file.closed and self.reader.closed,
                    attempts=len(self.calls)+int(self.case=='audit'),lookups=len(self.returned),
                    generation=self.origin)
