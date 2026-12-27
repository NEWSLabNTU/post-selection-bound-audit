"""One process, one seed, one lane. Receipts remain in the caller's private domain."""
import os,sys,json,hashlib,math
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np
import site118 as site
from cl1306_keyan10.dense import b12 as m,storage as st,stream
from cl1306_keyan10.dense.b12 import ok

class Control:
    def __init__(self,b,s,lane,meta):
        self.b=b;self.seed=s;self.lane=lane;self.meta=meta
        self.domain=b.domain;self.ticket=b.T;self.root=b.root;self.wave=b.wave
        self.phase='close' if lane==2 else 'forward'
        self.card='' if lane==2 else m.DEVICES[lane]
        ok(meta['card']==os.environ['CUDA_VISIBLE_DEVICES']==self.card)
        self.fds=[os.open(p,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY) for p in b.roots]
        self.roots=tuple(map(st.rootcheck,self.fds))
        ok(list(map(list,self.roots))==b.T['roots'])
        self.save=b.save;self.work=Path.cwd();self.events=[];self.calls=0;self.output=None
        self.weights=m.WEIGHTS[s];self.loaded=None
        self.build=dict(python=sys.version,exe=site.file_sha(Path(sys.executable).resolve()),numpy=np.__version__,
                        dd01=m.ENTRY,generator=m.GENERATOR,sources=site.file_sha(b.CODE/'sources.json'),weight=self.weights)
        ok(self.build['exe']==b.T['python'] and self.build['numpy']==b.T['numpy'])
        ok(os.getppid()==meta['parent'] and not (b.out/'STOP').exists())
        if b.domain=='B2':
            self.setup_training()
        else:
            self.budgets=tuple(st.Budget(**x) for x in b.T['budgets'])
            import floor08
            active_leave=floor08.verify_ticket(b.T,b.roots,False)
            ok(len(self.budgets)==2)
            for i,v in enumerate(self.budgets):
                ok(v.free==min(b.T['available'][i],b.T['quota'][i]) and v.granule==b.T['block'][i])
                ok(v.leave==active_leave[i] and v.scratch+v.manifests>=512_000_000)
                ok(v.training==(0,0 if b.T['training_done'] else 896_234_890)[i])
            self.assignment=b.T['assignment'];self.receipts=[]
    def room(self,i,n):
        ok(not (self.b.out/'STOP').exists() and not (self.b.out/'YIELD').exists())
        v=os.fstatvfs(self.fds[i])
        ok(v.f_bavail*v.f_frsize>=self.ticket['floor'][i]+n and v.f_favail>self.ticket['inode_floor'][i])
        ok(v.f_frsize==self.ticket['block'][i] and self.b.private(self.b.roots[i])==list(self.roots[i]))
    def validated_exclusive_process(self,d,s,c):
        return (d,s,c,self.phase)==(self.domain,self.seed,self.card,'forward') and os.getppid()==self.meta['parent']
    def locked_modules(self):
        import torch as t,n0_ledger_r4 as e
        self.t=t;self.e=e
        self.build.update(torch=str(t.__version__),cuda=t.version.cuda,cudnn=t.backends.cudnn.version(),
                          torch_C=site.file_sha(Path(t._C.__file__)))
        ok(all(self.build[k]==self.ticket[k] for k in ('torch','cuda','cudnn','torch_C')))
        return t,np,e
    def source_context(self,entry,sources,d):
        return (entry,sources,d)==(self.b.CODE/'entry',self.b.SOURCES,self.domain) and Path(self.e.__file__)==self.b.CODE/'n0_ledger_r4.py'
    def authenticated(self,d,s,c,e,g,w):
        return self.validated_exclusive_process(d,s,c) and (e,g,w)==(m.ENTRY,m.GENERATOR,m.WINDOWS)
    def visible_physical_uuid(self):
        t=self.t;t.cuda.init()
        # Physical device identity from the actual CUDA context and from this PID in the driver.
        import ctypes as ct,uuid
        lib=ct.CDLL('libcuda.so.1')
        dev=ct.c_int();buf=ct.create_string_buffer(16)
        ok(lib.cuDeviceGet(ct.byref(dev),0)==0 and lib.cuDeviceGetUuid(buf,dev)==0)
        return 'GPU-'+str(uuid.UUID(bytes=buf.raw))
    def fresh_log_directory(self):
        p=self.work/'model';p.mkdir();return p
    def observe_load(self,path,model):
        ok(self.loaded is None and type(model) is path.VectorNet and not model.training)
        ok(path.dargs.do_eval and not path.dargs.do_train and path.dargs.future_frame_num==60)
        self.loaded=model
        self.origins={}
        for k in ('womd_dense','scenario_to_m2i','modeling.vectornet','modeling.lib','modeling.decoder','utils','utils_cython','globals','structs','shared_actions','registered_pool','womd_roster'):
            p=Path(sys.modules[k].__file__).resolve()
            expected=self.b.CODE/'entry' if k in ('shared_actions','registered_pool','womd_roster') else self.b.SOURCES
            rel=p.relative_to(expected).as_posix()
            approved=json.loads((self.b.CODE/'sources.json').read_bytes()) if expected==self.b.SOURCES else json.loads((self.b.CODE/('MANIFEST.'+self.domain)).read_bytes())
            hx=site.file_sha(p)
            ok(hx==approved[rel if expected==self.b.SOURCES else 'entry/'+rel])
            self.origins[k]=[str(p),hx]
        self.build['modules']={k:v[1] for k,v in self.origins.items()}
    def observe_anchor(self,ctx,r):
        sc=ctx['scene'];a=sc.tracks[sc.sdc_track_index]
        ok(a.id==r['sdc_id']==r['roster'][0])
        v=a.states[20]
        ok(v.valid and list(r['pose'])==[v.center_x,v.center_y,v.heading])
    def confirm_history_inputs(self,item,d):
        return d==self.domain and set(item)=={'matrix','polyline_spans','map_start_polyline_idx','normalizer','speed','goals_2D','labels','labels_is_valid'} and item['labels'].shape==(60,2) and item['labels_is_valid'].shape==(60,)
    def observe_call(self,model,item,x,p):
        ok(model is self.loaded and not model.training)
        sig=[str(item['matrix'].dtype),str(x.dtype),str(p.dtype)]
        if not self.calls:
            self.build['input_xy_score']=sig
            self.live_environment('actual',self.domain,self.card)
        ok(sig==self.build['input_xy_score'])
        self.calls+=1
        if self.calls%256==0:ok(not (self.b.out/'STOP').exists() and os.getppid()==self.meta['parent'])
    def live_environment(self,when,d,c):
        t=self.t
        ok(self.validated_exclusive_process(d,self.seed,c) and self.visible_physical_uuid()==c)
        ok(t.cuda.current_device()==0 and t.cuda.get_device_name(0)=='NVIDIA GeForce RTX 4090')
        props=[t.get_num_threads(),t.get_float32_matmul_precision(),t.backends.cuda.matmul.allow_tf32,
               t.backends.cudnn.allow_tf32,t.backends.cudnn.benchmark,t.are_deterministic_algorithms_enabled(),
               t.backends.cudnn.deterministic,t.is_autocast_enabled(),str(t.get_default_dtype())]
        ok(props==[1,'highest',False,False,False,*self.ticket['determinism'],False,'torch.float32'])
        stats=self.b.smi('compute-apps=gpu_uuid,pid')
        if when!='before_load':
            ok(c+', '+str(os.getpid()) in stats)
            ok(all(v.device==t.device('cuda:0') and (not v.is_floating_point() or v.dtype==t.float32)
                   for v in (*self.loaded.parameters(),*self.loaded.buffers())))
        paths=sorted({l.split(None,5)[-1].strip() for l in Path('/proc/self/maps').read_text().splitlines()
                      if ' /' in l and '.so' in l})
        self.b.put(self.work/when,dict(phase=when,at=self.b.now(),pid=os.getpid(),uuid=c,precision=props,
            build=self.build,origins=getattr(self,'origins',{}),loaded=paths,processes=stats,calls=self.calls))
        self.events.append(when)
        return True
    def authenticated_disk_assignment(self,s,c,w,h):
        ok((s,c,w,h)==(self.seed,self.card,m.WINDOWS,self.weights))
        return self.budgets,self.assignment,self.roots,self.fds,self.wave
    def no_prior_attempt_and_order_bound(self,w,s,c):
        return (w,s,c)==(self.wave,self.seed,self.card) and not self.receipts
    def assignment_and_space(self,s,c,entries,width,used):
        self.items=entries
        ok(width==5845 and list(used)==self.ticket['used'] and st.digest((self.wave,entries))==self.assignment)
        self.owned=[e for e in entries if e[3]==c]
        for j,v in enumerate(self.budgets):
            copies=len(self.wave)-self.wave.index(s)
            ok(self.ticket['floor'][j]>=v.leave+v.training)
            needed=used[j]*copies//len(self.wave)
            self.room(j,needed)
            ok(os.fstatvfs(self.fds[j]).f_favail>=copies*sum(x[-1]==j for x in entries)+self.ticket['inode_floor'][j])
        return True
    def reserve_verified(self,a,s,i,d,length,free,inodes):
        self.room(d,length)
        return self.owned[len(self.receipts)]==self.items[i] and a==self.assignment and s==self.seed
    def match_and_record(self,a,s,i,k,n,c,d,hx):
        ok(self.owned[len(self.receipts)]==(i,k,n,c,d))
        rec=dict(placement=[i,k,n,c,d],assignment=a,seed=s,sha256=hx)
        canonical=self.b.encode(rec)
        with (self.work/'windows').open('ab') as f:
            ok(f.write(canonical+b'\n')==len(canonical)+1);f.flush();os.fsync(f.fileno())
        self.receipts.append(json.loads(canonical))
        return True
    def close_for_independent_readback(self,d,s,c):
        ok(self.events==['before_load','after_load','actual','end'] and self.validated_exclusive_process(d,s,c))
        if d=='B1':
            ok(len(self.receipts)==len(self.owned) and self.calls==sum(x[2] for x in self.owned))
            self.output=dict(receipts=st.digest(self.receipts),assignment=self.assignment)
        else:ok(self.calls==36854 and self.output)
        return True
    def prior(self,s,lane):
        p=self.b.out/('%s.%d'%(s,lane))
        r=json.loads((p/'exit').read_bytes());spawn=json.loads((p/'spawn').read_bytes())
        obj=json.loads(self.b.checked(p/'result',r['result']))
        ok(r['rc']==0 and r['pid']==spawn['pid'] and obj['meta']==spawn and spawn['ticket']==self.b.th)
        ok(spawn['card']==m.DEVICES[lane] and spawn['parent']==os.getppid() and obj['seed']==s)
        ok(obj['events']==['before_load','after_load','actual','end'])
        ok(all(obj['build'][k]==v for k,v in self.build.items()))
        ok(all(obj['build'][k]==self.ticket[k] for k in ('torch','cuda','cudnn','torch_C')))
        return obj
    def permitted_full_readback(self,s,roots,a):
        return (self.phase,s,roots,a)==('close',self.seed,self.roots,self.assignment)
    def validate_receipt(self,r):
        return r==self.receipts[r['placement'][0]] and len(r['sha256'])==64
    def receive(self):
        self.original=site.checked(site.NATIVE,site.NATIVE/'windows.jsonl').read_bytes()
        self.items,used=st.placement(m.layout(self.original),self.budgets,self.wave)
        ok(list(used)==self.ticket['used'])
        for j in (0,1):
            obj=self.prior(self.seed,j)
            if j==0:build=obj['build']
            ok(obj['build']==build)
            p=self.b.out/('%s.%d'%(self.seed,j))/'windows'
            a=[json.loads(l) for l in p.read_bytes().splitlines()]
            ok(st.digest(a)==obj['output']['receipts'] and all(x['placement'][3]==m.DEVICES[j] for x in a))
            self.receipts.extend(a)
        self.receipts.sort(key=lambda x:x['placement'][0])
        self.output=site.receive(self,self.seed,self.original,self,self.receipts)
        return True

def run(b,s,lane,meta):
    if b.domain=='B2':
        from training import TrainingControl
        class Worker(TrainingControl,Control):pass
    else:Worker=Control
    c=Worker(b,s,lane,meta)
    if lane==2:ok((c.receive() if b.domain=='B1' else c.calibrate()) is True)
    else:ok((site.main_ledger if b.domain=='B1' else site.training_predictions)(c,s,c.card) is True)
    ok(os.getppid()==meta['parent'] and c.output)
    b.put(c.work/'result',dict(at=b.now(),seed=s,meta=meta,events=c.events,build=c.build,output=c.output))
