"""Training only. No checkpoint, store scan or second target stream in the calibration worker."""
import io, os, json, re, sys
from types import SimpleNamespace as NS
from pathlib import Path
import numpy as np
from cl1306_keyan10.dense import stream,b12
from cl1306_keyan10.dense.b12 import ok,h
from site118 import PACKS,MODEL
ok(os.environ['CL1148_SET']=='full_v1')
import ctrain_lib as L
import build_table as B
import independent
ok(B.L is L and L.SET=='full_v1' and L.OUT==Path('/mnt/renegade/thsxw/cl1148_ctrain/full_v1'))

class Branch(stream.B2):
    def ordered_training_pairs(self,seed):
        for key,g,p in super().ordered_training_pairs(seed):
            self.control.branch.append((key,p,g))
            yield key,g,p

class TrainingControl:
    def setup_training(self):
        ok(self.domain=='B2' and self.root.parent==L.BASE and self.root.name=='dense_B2_cl1306_a02')
        self.branch=[];self.order=[];self.common={};self.called=False
        self.roster=tuple(self.ticket['training'])
        ok(len(self.roster)==100 and self.roster==tuple(sorted(self.roster)))
        for r in self.roster:
            ok(re.fullmatch('training-[0-9]{5}',r))
            info=self.ticket['training'][r]
            p=L.OUT/'common'/(r+'.npz')
            receipt=L.receipt(p)
            ok(receipt.resolve(strict=True)==receipt and p.resolve(strict=True)==p)
            data=receipt.read_bytes()
            ok(h(data)==info['receipt'])
            rec=json.loads(data)
            ok(rec['root']==r and rec['limit'] is None and rec['sha256']==info['common'])
            # Forward projects only key arrays. Only calibration consumes the common file as a whole.
            st=p.stat()
            ok([st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns]==info['common_stat'])
            source=p
            if self.phase=='close':
                blob=p.read_bytes()
                ok(h(blob)==rec['sha256']);source=io.BytesIO(blob)
            with np.load(source,allow_pickle=False) as z:
                scenes,ids=z['scene'],z['sdc']
                keys=[(r,str(a),int(b)) for a,b in zip(scenes,ids,strict=True)]
                ok(len(keys)==rec['records'] and keys==sorted(keys) and len(set(scenes))==len(keys))
                self.order.extend(keys)
                if self.phase=='close':
                    self.common[r]={k:z[k] for k in ('v0','pose','selected','y','hist_valid','future_valid')}
                    ok(all(len(v)==len(keys) for v in self.common[r].values()))
        self.order=tuple(self.order)
        ok(len(self.order)==len(set(self.order))==36854)
        ok(L.WEIGHTS['densetnt',self.seed]==(MODEL[self.seed],b12.WEIGHTS[self.seed]))
    def training_projection_keys_only(self,s):
        ok(self.phase=='forward' and s==self.seed);return self.order
    def authenticated_root_roster(self,s):
        ok(self.seed==s);return self.roster
    def training_input_module(self):
        import dense_input as D
        ok(D.L is L and D.VectorNet is sys.modules['womd_dense'].VectorNet)
        return D
    def bound_original_training_pack(self,r,p):
        ok(self.phase=='forward' and p==PACKS/(r+'.sqlite') and p.resolve(strict=True)==p)
        self.room(0,0)
        # Pinned original pack identity. No walk through unrelated roots or reads of other records.
        st=p.stat()
        return [st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns]==self.ticket['training'][r]['pack']
    def bound_training_output(self,s):
        return self.fds[0],self.roots[0],self.training_projection_keys_only(s)
    def capacity_and_private_scope(self,s,root,n):
        self.room(0,n)
        return self.seed==s and root==self.roots[0] and n==36854*5845
    def training_cohort_complete(self,n,seen):
        return n==100 and set(self.order)==seen
    def record_closed(self,s,root,hx,n):
        ok(self.seed==s and root==self.roots[0] and n==36854*5845)
        self.output=dict(sha=hx,bytes=n,keys=stream.digest(self.order))
        return True
    def reconcile_same_loaded_build_and_model(self,s):
        self.forward=self.prior(s,0)
        return self.forward['output']['keys']==stream.digest(self.order) and self.forward['output']['bytes']==36854*5845
    def separate_training_calibration_grant(self,s,w):
        return self.phase=='close' and s==self.seed and w==b12.WEIGHTS[s] and self.card=='' and not self.called
    def checked_calibration_modules(self):
        return np,L,B
    def bound_private_receipt(self,s):
        ok(not self.called and s==self.seed);self.called=True
        return self.fds[0],self.roots[0],self.order,self.forward['output']['sha']
    def approved_training_targets(self,s,order):
        ok(self.called and s==self.seed and self.phase=='close' and self.order==order)
        offsets={r:0 for r in self.roster}
        for k in order:
            r=k[0];j=offsets[r];offsets[r]+=1
            a=self.common[r]
            selected=bool(a['hist_valid'][j,19] and a['hist_valid'][j,20] and a['future_valid'][j,:30].all())
            ok(selected==a['selected'][j])
            yield NS(key=k,v0=float(a['v0'][j]),pose=a['pose'][j],selected=selected,y=a['y'][j])
    def check_training_member(self,key,i):return self.order[i]==key
    def same_runtime_and_load_identity(self):
        return self.prior(self.seed,0)==self.forward
    def approved_training_only(self):
        return self.domain=='B2' and self.phase=='close' and self.called and L.SET=='full_v1'
    def compare_and_retire_private_only(self):
        ok(len(self.branch)==36854)
        self.branch.clear();self.common.clear()
        return True
    def private_table_and_independent_check(self,s,cuts,values,counts,mask):
        ok(s==self.seed and self.approved_training_only())
        v=np.asarray([g.v0 for k,p,g in self.branch])
        ok(np.array_equal(mask,[g.selected and g.v0>=.5 for k,p,g in self.branch]))
        membership=np.searchsorted(cuts,v[mask],side='right')
        ok(np.array_equal(np.bincount(membership,minlength=10),counts))
        table=NS(cuts=cuts,values=values,counts=counts,membership=membership)
        ok(independent.verify(self,iter(self.branch),self.order,table,0.,0.) is True)
        buf=io.BytesIO();np.savez(buf,cuts=cuts,values=values,support=counts.astype('<i8',copy=False))
        raw=buf.getvalue();self.room(0,len(raw))
        self.save(self.root/('C_TRAIN_densetnt_%d.npz'%s),raw)
        self.output=dict(table=h(raw),prediction=self.forward['output']['sha'],independent=True)
        return True
    def calibrate(self):
        return b12.b2_table(Branch(self),self.seed)
