"""One seed and one role per process. F process identity comes from sealed START and HEADER."""
from __main__ import APP, OUT, PY, GPU, NAME, RUN, EXE, VERSIONS, need, read, now, sha, wire, tally, private
from pathlib import Path
import os
import sys
import json
import subprocess as sp
import torch
import ref_xy30 as R
from bound_origin import origin
from wayformer import site
from wayformer.binding import PINS
from wayformer.facts import ORIGINS
from wayformer.order_origin import SOURCE
from wfledger import adapter as A, history as H, ledger as L


class Parent:
    def __init__(self,s,j,meta,prev,f,files):
        self.s,self.job,self.meta,self.prev,self.f,self.files=s,j,meta,prev,f,files
        self.dest=OUT/str(s)
        self.key=dict(run=RUN,seed=s,pid=os.getpid(),gpu=GPU,started=meta['started'],argv_sha=meta['argv_sha'])
        self.opened=self.ready=self.closed=False
        self.last=-1
        self.refs=self.rows=0
        self.summary=dict(references=0,top_changed=0,max30_mm=0.,max60_mm=0.,max_probability=0.,max_top_ade_between_mm=0.)
        self.result=None
        self.spec=SOURCE[s]
        self.pin=PINS[s]
        need(meta['seed']==s and meta['job']==j and f['seed']==s and f['path']==ORIGINS[s]['F'])
        need(f['device']==NAME and f['batch']==128 and f['cache']==self.spec['action_cache_index_sha256'])
        need(f['waiter_reference']['python']==PY and origin.O_PY==PY and origin.O==OUT)
        need(f['params']==self.spec['params'] and f['header']['HEADER.json']==self.spec['header'])
        need(f['code']==L.code_sha256() and str(torch.__version__)==f['model']['torch']==VERSIONS['torch'])
        need(all(f['model'][k+'_sha256']==self.pin[k] for k in ('checkpoint','config','source')))
        if j=='ORDER':
            need(not os.path.lexists(self.dest) and os.environ['CUDA_VISIBLE_DEVICES']==GPU)
            need(torch.cuda.device_count()==1 and torch.cuda.get_device_name(0)==NAME)
            need(torch.version.cuda=='12.8')
            self.producer=self.key
        else:
            need(j=='REREAD' and os.environ['CUDA_VISIBLE_DEVICES']=='' and not torch.cuda.is_initialized())
            need(prev['seed']==s and prev['job']=='ORDER' and prev['pid']!=os.getpid())
            private(self.dest)
            self.producer=prev['producer']
            need(self.producer['pid']==prev['pid'] and self.producer['gpu']==GPU and self.producer['seed']==s)
            need(self.producer['argv_sha']==prev['argv_sha'])
        self.fkey=dict(pid=f['pid'],start=f['time'],seed=s,start_sha=f['header']['START.json'],
                       header_sha=f['header']['HEADER.json'],params=f['params'],device=f['device'])
        self.header=dict(seed=s,pins=self.pin,F=self.fkey,O=self.producer,cache=f['cache'],
                         F_index=f['header']['ledger/INDEX.json'],model=f['model'])

    def verified_session(self,j):
        return self.job==j and not self.opened

    def check_seed_order(self,j,s):
        need(self.verified_session(j) and s==self.s)
        f=self.f
        root=Path(f['path'])
        seal=read(root/'SEAL.json',self.pin['F_seal'])
        need(seal['status']=='sealed' and seal['shards']==5858)
        need(all(seal['files'][n]['sha256']==h for n,h in f['header'].items()))
        start=read(root/'START.json',f['header']['START.json'])
        header=read(root/'HEADER.json',f['header']['HEADER.json'])
        ledger=read(root/'ledger/HEADER.json',f['header']['ledger/HEADER.json'])
        need(start['pid']==f['pid'] and start['time']==f['time'] and header['finished']==f['finished'])
        need(start['params_sha256']==f['params']==header['params_sha256'])
        p=start['params']
        need(sha(json.dumps(p,sort_keys=True).encode())==f['params'])
        need(p['seed']==header['seed']==s and p['output']==str(root))
        need(all(p[k]==self.spec[k] for k in ('landing','checkpoint','config','action_cache','action_cache_index_sha256')))
        need(p['landing_manifest_sha256']==ORIGINS[s]['sha'] and p['checkpoint_sha256']==self.pin['checkpoint'])
        need(p['config_sha256']==self.pin['config'])
        need(header['model']==ledger['model']==f['model'] and header['device_name']==NAME)
        need(header['ledger_index_sha256']==f['header']['ledger/INDEX.json'])
        need(header['action_cache_index_sha256']==ledger['cache_sha256']==f['cache'])
        need(ledger['batch_size']==128 and ledger['code_sha256']==f['code'])
        need(header['windows']==5858 and header['actions']==3150786 and header['actions_by_kind']['D']==148468)
        need(all(header['code'][n]==h for n,h in self.files.items() if n.startswith('wfledger/') or n=='ref_xy30.py'))
        self.opened=True
        return True

    def accepted_cache_and_code(self,j,s):
        need(self.opened and j==self.job and s==self.s)
        return H,A,L,self.spec['action_cache'],self.f['cache']

    def verified_context(self,j,s,pins):
        return self.opened and j==self.job=='ORDER' and s==self.s and pins==self.pin and not self.ready

    def verified_p6_code(self,j):
        need(self.verified_context(j,self.s,self.pin))
        return R,A

    def verify_live_model(self,j,s,m):
        need(self.verified_context(j,s,self.pin) and m==self.f['model'])
        self.ready=True
        self.model=m.copy()
        return True

    def prove_same_model_and_origin(self,m,ledger):
        return self.ready and m==ledger['model']==self.f['model'] and ledger['code_sha256']==self.f['code']

    def order_destination(self,s):
        need(self.ready and s==self.s and not os.path.lexists(self.dest))
        return self.dest,self.header

    def live_batch_evidence(self,s,i,n,m):
        need(self.ready and s==self.s and self.last<i<5858 and 1<=n<=31 and self.model==m)
        need(os.getpid()==self.key['pid'] and torch.cuda.current_device()==0 and os.environ['CUDA_VISIBLE_DEVICES']==GPU)
        need(torch.get_float32_matmul_precision()=='highest' and torch.are_deterministic_algorithms_enabled())
        need(torch.backends.cudnn.deterministic and not torch.backends.cudnn.benchmark)
        self.last=i
        self.refs+=1
        self.rows+=n
        return True

    def original_F_process_reference(self,s,i):
        need(s==self.s and i==self.last)
        return self.fkey

    def process_id(self):
        return self.key

    def final_process_receipt(self,s):
        need(self.ready and not self.closed and self.rows==148468 and self.s==s)
        active=sp.check_output(['/usr/bin/nvidia-smi','-i','0','--query-compute-apps=pid',
                               '--format=csv,noheader,nounits'],timeout=30).decode().split()
        uuid=sp.check_output(['/usr/bin/nvidia-smi','-i','0','--query-gpu=uuid',
                             '--format=csv,noheader,nounits'],timeout=30).decode().strip()
        need(uuid==GPU and active.count(str(os.getpid()))==1 and all(x.isdigit() for x in active))
        need(os.getpid()==self.key['pid'] and torch.cuda.current_device()==0)
        self.gpu_proof=dict(uuid=uuid,own_pid=os.getpid(),others=len(active)-1)
        self.closed=True
        return True

    def commit_order(self,s,result):
        need(self.closed and self.s==s and self.result is None)
        index,t=result
        tally(t)
        need(t['references']==self.refs and t['actions']==self.rows)
        self.result=(index,t)
        return True

    def exit_receipt(self):
        need(self.result is not None)
        return self.result

    def accepted_order(self,s):
        need(self.job=='REREAD' and self.opened and s==self.s)
        return self.dest,self.prev['index'],self.header

    def check_both_placements(self,ref,batch,n,i):
        need(self.job=='REREAD' and self.last<i<5858 and 1<=n<=31)
        a=self.summary
        a['references']+=1
        a['top_changed']+=int(ref['top_changed'])
        for k in ('max30_mm','max60_mm','max_probability'):
            a[k]=max(a[k],ref[k])
        a['max_top_ade_between_mm']=max(a['max_top_ade_between_mm'],ref['top_ade_between_mm'])
        need(ref['F_origin']==self.fkey and ref['O_origin']==self.producer)
        need(ref['F_batch']==batch and batch[0]==ref['F_row']==0 and ref['O_batch']==[0,n] and ref['O_row']==n-1)
        self.last=i
        self.refs+=1
        self.rows+=n
        return True

    def evidence(self,index,t):
        tally(t)
        need(self.rows==t['actions'] and self.refs==t['references'])
        modules={}
        for name,mod in tuple(sys.modules.items()):
            if name.split('.')[0] not in ('wfledger','wayformer','ref_xy30','bound_origin','parent','unitraj'):continue
            if not getattr(mod,'__file__',None):continue
            p=Path(mod.__file__).resolve(strict=True)
            if name.split('.')[0]=='unitraj':
                need(self.job=='ORDER')
                source=Path(self.spec['landing'])/'files'
                rel=p.relative_to(source).as_posix()
                need(rel.startswith('source/') and self.sources[rel]==R.sha_file(p))
            else:
                rel=p.relative_to(APP).as_posix()
                need(self.files[rel]==R.sha_file(p))
            modules[name]=[str(p),R.sha_file(p)]
        libs=sorted({l.split()[-1] for l in Path('/proc/self/maps').read_text().splitlines()
                     if '.so' in l and any(k in l for k in ('torch','cuda','cublas','cudnn','numpy'))})
        ev=dict(seed=self.s,job=self.job,pid=os.getpid(),producer=self.producer,reference=self.fkey,index=index,
                tally=t,argv_sha=self.meta['argv_sha'],utc=now(),python=sys.version,exe=sys.executable,
                interpreter=EXE,modules=modules,libraries=libs,packages=VERSIONS,visible=self.meta['visible'])
        if self.job=='ORDER':
            need('unitraj.models.wayformer.wayformer' in modules)
            ev.update(gpu_proof=self.gpu_proof,model=self.model,device=NAME,cuda=torch.version.cuda,cudnn=torch.backends.cudnn.version(),
                      peak=torch.cuda.max_memory_allocated(),reserved=torch.cuda.max_memory_reserved())
        else:
            need(not torch.cuda.is_initialized() and self.summary['references']==self.refs)
            ev['same_input']=self.summary
        return ev

def execute(seed,job,meta,prev,f,files):
    p=Parent(seed,job,meta,prev,f,files)
    if job=='ORDER':
        root=Path(p.spec['landing'])
        m=read(root/'MANIFEST.json',ORIGINS[seed]['sha'])
        p.sources={r['name']:r['sha256'] for r in m['files'] if r['name'].startswith('source/')}
        for n in (*p.sources,p.spec['config'],p.spec['checkpoint']):
            path=root/'files'/n
            need(path.resolve(strict=True)==path and path.is_file())
        index,t=origin.produce_one(p,seed)
    else:
        t=site.verify_one(p,seed)
        need(t==prev['tally'])
        index=prev['index']
    return p.evidence(index,t)
