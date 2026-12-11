"""Composition run (r2: role-aware, main or swap; one role per process). Verification never reports gains. Formal output is one row/sample.
Original H predictors and metric arithmetic are reused unchanged. Donor future labels are never loaded.
r3 (composition_run_v3): donor input hashes come from the G read manifest (all 994 windows), not H's target-only
manifest; donor and target complete.json are hash-checked too; every listed input is checked before any forward;
new CPU phase 'dryrun' runs every structural/tensor check of all pairs without a model, before the freeze.
"""
import os,sys
sys.dont_write_bytecode=True
check_env=os.environ.get('PYTHONDONTWRITEBYTECODE')=='1'
assert check_env
os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8'
os.environ['OMP_NUM_THREADS']='2';os.environ['MKL_NUM_THREADS']='2'
import csv,json,time,signal,traceback,subprocess,math
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent))
from run_common import *

def gpu():
    def query(cmd):
        p=subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        with (ROOT/'pids.txt').open('a') as f:f.write(utc()+' GPU_QUERY pid='+str(p.pid)+'\n')
        out,err=p.communicate();check(p.returncode==0,'GPU query failed '+err.decode())
        return out.decode()
    used=int(query(['nvidia-smi','--query-gpu=memory.used','--format=csv,noheader,nounits']).split()[0])
    apps=query(['nvidia-smi','--query-compute-apps=pid','--format=csv,noheader']).split()
    return used,apps

class Runner:
    def __init__(self,m,role,phase):
        self.m=m;self.role=role;self.phase=phase;self.e=EXPECT[(m,role)];self.count={};self.calls={};self.started=time.time();self.hook={}
        dry=phase=='dryrun'   # r3: CPU only, before the freeze; no GPU query, no model, no forward
        if dry:disk()
        else:self.freeze=frozen();disk();used,apps=gpu();check(used<200 and not apps,'GPU not idle')
        self.attfile='ledger_attempts/'+time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'_'+m+'_'+role+'_'+phase+'_'+str(os.getpid())+'.json'
        self.att=dict(model=m,role=role,phase=phase,pid=os.getpid(),start_utc=utc(),end_utc=None,status='running',forwards=0,diagnostic_forwards=0,predict_calls=0,counts={},error='',freeze_sha256=None if dry else sha(ROOT/'FREEZE.json'))
        self.save()
        hc=loadcopy('hcommon');self.ctx=hc.Ctx();self.hc=hc
        self.manifest={e['path']:e['sha256'] for e in json.loads((HROOT/'inputs_manifest.json').read_text())['entries']}
        self.gread=read_manifest(m)   # r3: hashes of all 994 windows' inputs as read when G was built
        if not dry:self.model_setup(m)
        self.donors,self.pairs,self.side,self.by=loadG(m,role);self.input_cache={};self.ds_cache={}
        am=self.ctx.npz(HROOT/'structure'/f'action_map_{m}.npz');st=self.ctx.js(HROOT/'structure'/f'structure_{m}.json')
        check(sha(HROOT/'structure'/f'action_map_{m}.npz')==st['action_map']['sha256'],'action map changed')
        self.am=am;self.mapidx={str(s):i for i,s in enumerate(am['scene_ids'])}
        self.oldbases={}
        with (HROOT/'formal'/f'records_{m}.csv').open(newline='') as f:
            for r in csv.DictReader(f):
                if r['ftype']=='base' and r['scene_id'] in self.by:self.oldbases[r['scene_id']]=(float(r['J_top1']),float(r['J_minADE6']) if m=='WF' else None)
        check(len(self.oldbases)==self.e['W'],'H baseline coverage')
        self.listed=coverage(m,self.donors,self.by,self.manifest,self.gread,self.mapidx)   # r3: before any forward
        self.diagnosed=0;self.diagnostic_batches={};self.tensor_checks=0
        for phase_dir in ['verify','formal','diagnostics','ledger_attempts']:(ROOT/phase_dir).mkdir(exist_ok=True)

    def model_setup(self,m):
        """Unchanged r2 model block: anchors, sources, checkpoint, adapter, deterministic runtime, WF decoder observer."""
        self.anchor=json.loads((HROOT/'step1_summary.json').read_text())['models'][m]
        tm=self.ctx.js(SRC/'teacher_manifest.json');spec=tm['specs'][m]
        check(spec['project_root']==self.anchor['project_root'],'project root changed')
        check(spec['checkpoint']==self.anchor['checkpoint']['path'] and spec['checkpoint_sha256']==self.anchor['checkpoint']['sha256'],'checkpoint spec changed')
        for rel,h in self.anchor['source'].items():check(sha(Path(spec['project_root'])/rel)==h,'source changed '+rel)
        for k in ['checkpoint','vae_weights','z_stats']:
            if k in self.anchor:check(sha(self.anchor[k]['path'])==self.anchor[k]['sha256'],'model '+k+' changed')
        sys.path.insert(0,str(SRC));import common
        check(Path(common.__file__).resolve()==SRC/'common.py','wrong native common')
        common.verify_registration();common.vendors()
        self.data=loadcopy('h_data')
        import torch
        self.torch=torch;check(torch.cuda.is_available(),'GPU absent')
        torch.set_num_threads(2);torch.use_deterministic_algorithms(True);torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False;torch.backends.cudnn.benchmark=False
        from cross_backbone.adapters import SkillFormerAdapter,WayformerAdapter
        import cross_backbone.adapters as adm
        check(sha(adm.__file__)==sha(HROOT/'vendor_copies/adapters.py'),'adapter changed')
        self.ad=(SkillFormerAdapter if m=='SF' else WayformerAdapter)(spec,'cuda:0',20261006);torch.set_num_threads(2)
        pl=self.ad.native.pl if m=='SF' else self.ad.model
        check(not pl.training and all(not p.requires_grad and p.dtype==torch.float32 for p in pl.parameters()),'model not frozen FP32')
        check(self.ad.get_K()==self.e['K'],'K changed')
        self.runtime=dict(torch=torch.__version__,numpy=np.__version__,GPU=torch.cuda.get_device_name(0),threads=torch.get_num_threads(),deterministic=torch.are_deterministic_algorithms_enabled(),matmul_tf32=torch.backends.cuda.matmul.allow_tf32,cudnn_tf32=torch.backends.cudnn.allow_tf32,cudnn_benchmark=torch.backends.cudnn.benchmark,CUBLAS_WORKSPACE_CONFIG=os.environ['CUBLAS_WORKSPACE_CONFIG'],seed=20261006,batch_size=1,precision='FP32')
        check(self.runtime['torch']=='2.7.1+cu118' and self.runtime['GPU']=='NVIDIA GeForce RTX 4090','runtime changed')
        if m=='WF':self.ad.model.model.decoder.register_forward_hook(self.observe)

    def observe(self,module,inputs,output):
        self.hook={'scores':output[0].detach().float().cpu().numpy(),'trajs':output[1].detach().float().cpu().numpy()}
        check(all(np.isfinite(a).all() for a in self.hook.values()),'nonfinite WF raw decoder output')

    def save(self):
        self.att.update(forwards=int(sum(self.count.values())),diagnostic_forwards=int(self.count.get('diagnostic',0)),counts=dict(self.count),predict_calls=sum(self.calls.values()))
        write(self.attfile,self.att,replace=True)

    def window(self,sid):
        if sid in self.input_cache:return self.input_cache[sid]
        check(sid in self.by,'target outside frozen main subset')
        p=SRC/'data'/self.m/sid/'native.npz'
        keys=['pool','ego','matrix','baseline_agents','labels']
        a=self.ctx.npz(p,sid,keys);check(sha(p)==self.manifest[str(p)],'target input changed')
        check(a['pool'].dtype==np.float32 and a['baseline_agents'].shape==(self.e['K']+1,20,9),'target shape')
        check(a['labels'].shape[0]==30 and np.isfinite(a['labels']).all(),'target labels invalid')
        q=SRC/'data'/self.m/sid/'complete.json'
        info=self.ctx.js(q,sid);check(sha(q)==self.manifest[str(q)],'target tokens changed');a['tokens']=[str(t) for t in info['tokens']]
        a['rec']=self.ctx.qgroup[sid]
        a['Jst']=self.ctx.npz(SRC/'data'/self.m/sid/'gains.npz',sid,['J1']+(['minADE'] if self.m=='WF' else []))
        check(sha(SRC/'data'/self.m/sid/'gains.npz')==self.manifest[str(SRC/'data'/self.m/sid/'gains.npz')],'stored gains changed')
        self.input_cache[sid]=a;return a

    def source(self,r):
        sid=r['d_window_id']
        if sid not in self.ds_cache:
            p=SRC/'data'/self.m/sid/'native.npz';q=SRC/'data'/self.m/sid/'complete.json'
            d=self.ctx.npz(p,sid,['pool']);check(sha(p)==self.gread[str(p)],'donor input changed')   # r3: G read manifest
            info=self.ctx.js(q,sid);check(sha(q)==self.gread[str(q)],'donor tokens changed')
            d['tokens']=[str(t) for t in info['tokens']];self.ds_cache[sid]=d
        d=self.ds_cache[sid];pos=int(r['d_pool_pos']);check(d['tokens'][pos]==r['d_token'],'donor identity');row=d['pool'][pos]
        check(self.hc.valid_frames(row).all() and np.isfinite(row).all(),'donor history invalid')
        return row

    def inputs(self,sid,p):
        a=self.window(sid);rid=int(p['donor_row_id']);d=self.donors[rid];sc=self.side[rid];k=self.e['K'];o=int(p['o_rank'])-1;i=int(p['i_rank'])-1
        check(d['window_id']==sid and int(d['i_rank'])==i+1 and d['i_token']==p['i_token']==a['tokens'][i] and p['o_token']==a['tokens'][o],'pair identity')
        check(self.ctx.qgroup[d['d_window_id']]==d['d_recording'] and a['rec']==d['recording'],'recording identity')
        aw=self.mapidx[sid];off=int(self.am['offsets'][aw]);N=int(self.am['N'][aw]);index=o*(N-k)+(i-k)
        check(int(self.am['out_rank0'][off+index])==o and int(self.am['in_rank0'][off+index])==i,'H action mapping')
        row=self.source(d);check(arraybits(row[:,5:8],a['pool'][i,:,5:8]),'type mismatch')
        check(int(sc['row_id'])==rid and sc['d_token']==d['d_token'] and sc['d_window_id']==d['d_window_id'],'sidecar identity')
        check(arraybits(row[:,8],np.array(sc['original_g'],np.float32)) and float(row[0,4])==float(sc['original_col4']),'source sidecar fields')
        real,rr=assemble(a,k,o,i);donor,dd=assemble(a,k,o,i,row[:,:4]);check(rr==dd,'rank paths differ')
        # G generation checked full original time/screening; per action assert its immutable constraints.
        check(float(d['E_m'])<=3 and float(d['dt_grid_s'])<=.005 and float(d['dt_anchor_s'])<=.005 and float(d['key_d'])>float(d['key_K']),'G constraint changed')
        self.tensor_checks+=1
        return a,real,donor,rr,index,d

    def predict(self,a,ranks,sid,kind):
        check(kind in ('baseline','repeat','real','donor','diagnostic'),'forward kind')
        nr=len(ranks);self.count[kind]=self.count.get(kind,0)+nr;self.calls[kind]=self.calls.get(kind,0)+1;self.save()
        t=time.perf_counter();y=self.data.modes_batch(self.ad,self.m,a,ranks,sid);seconds=time.perf_counter()-t
        check(y.dtype==np.float32 and y.shape==(nr,6 if self.m=='WF' else 1,30,2) and np.isfinite(y).all(),'prediction shape/finite')
        j=self.data.gains_J(self.ad,self.m,y,a['labels'])
        minade=np.array([self.data.metrics(v,a['labels'])['minADE'] for v in y]) if self.m=='WF' else None
        check(np.isfinite(j).all() and (minade is None or np.isfinite(minade).all()),'nonfinite metric')
        self.save();return y,j,minade,seconds

    def jone(self,a,ranks,sid,kind):
        y,j,jm,sec=self.predict(a,[tuple(ranks)],sid,kind)
        return y,(float(j[0]),float(jm[0]) if jm is not None else None),sec

    def dryrun(self):
        """r3: every target and donor input, identity, mapping, sidecar, G constraint and tensor assertion of every pair, no model."""
        target=ROOT/'dryrun'/f'dryrun_{self.m}_{self.role}.json';check(not target.exists(),'dry run already passed')
        n=0
        for wi,sid in enumerate(sorted(self.by)):
            self.window(sid)
            for p in self.by[sid]:self.inputs(sid,p);n+=1
            if wi%50==0:print('DRYRUN_PROGRESS',self.m,self.role,wi+1,'/',len(self.by),flush=True)
        check(n==self.e['P']==self.tensor_checks and len(self.input_cache)==self.e['W'] and not self.count,'dry run counts')
        check(len(self.ds_cache)==self.listed['donor_windows'],'donor windows read')
        code={rel:sha(ROOT/rel) for rel in DRYRUN_CODE}
        out=dict(model=self.m,role=self.role,passed=True,forwards=0,windows=len(self.input_cache),pairs=n,tensor_checks=self.tensor_checks,
                 donor_windows_read=len(self.ds_cache),listed=self.listed,code_sha256=code,ended=utc())
        write('dryrun/dryrun_'+self.m+'_'+self.role+'.json',out)
        print('DRYRUN',self.m,self.role,'PASSED pairs',n,'donor windows',len(self.ds_cache),'outside H',self.listed['donor_windows_outside_H'],flush=True)

    def verify(self):
        target=ROOT/'verify'/f'verify_{self.m}_{self.role}.json';check(not target.exists(),'verification already passed')
        rows=[];repeat=[];K=self.e['K']
        for wi,sid in enumerate(sorted(self.by)):
            a=self.window(sid);y,b,sec=self.jone(a,tuple(range(K)),sid,'baseline');old=self.oldbases[sid]
            check(all(floatbits(b[t],old[t]) for t in range(2 if self.m=='WF' else 1)),'baseline not bitwise equal to H '+sid)
            rows.append(dict(sid=sid,bitwise_equal=True))
            # Full G structural/tensor check, no extra forward.
            for p in self.by[sid]:self.inputs(sid,p)
            if wi<10:
                check(len(self.by[sid])>=5,'not enough repeat pairs')
                for p in self.by[sid][:5]:
                    orig,real,donor,ranks,index,d=self.inputs(sid,p)
                    for role,aa in [('real',real),('donor',donor)]:
                        _,j1,_=self.jone(aa,ranks,sid,'repeat');_,j2,_=self.jone(aa,ranks,sid,'repeat')
                        dif=[abs(j1[t]-j2[t]) for t in range(2 if self.m=='WF' else 1)]
                        check(max(dif)<=1e-5,'repeat mismatch')
                        repeat.append(dict(sid=sid,donor_row_id=p['donor_row_id'],o_rank=p['o_rank'],role=role,max_difference_m=max(dif)))
            if wi%10==0:print('VERIFY_PROGRESS',self.m,wi+1,'/',len(self.by),flush=True)
        check(sum(self.count.values())==self.e['verify'] and self.count==dict(baseline=self.e['W'],repeat=200),'verification count')
        out=dict(model=self.m,role=self.role,passed=True,baseline_windows=len(rows),baseline_bitwise_all=True,repeat_inputs=len(repeat),repeat_max_difference_m=max(r['max_difference_m'] for r in repeat),tensor_checks=self.tensor_checks,forwards=sum(self.count.values()),counts=self.count,runtime=self.runtime,freeze_sha256=self.att['freeze_sha256'],ended=utc())
        write('verify/verify_'+self.m+'_'+self.role+'.json',out);write('verify/checks_'+self.m+'_'+self.role+'.json',dict(baseline=rows,repeat=repeat))
        print('VERIFY',self.m,self.role,'PASSED',out['forwards'],flush=True)

    def diagnose(self,a,rr,sid,index,actual,d):
        stored=[float(a['Jst']['J1'][index])]+([float(a['Jst']['minADE'][index])] if self.m=='WF' else [])
        if all(abs(actual[t]-stored[t])<=2e-5 for t in range(len(stored))):return
        self.diagnosed+=1;check(self.diagnosed<=math.floor(.01*self.e['P']),'diagnostic action count exceeds 1%')
        hook={k:v.copy() for k,v in self.hook.items()};N=len(a['pool']);K=self.e['K'];count=K*(N-K);start=(index//8)*8;key=(sid,start)
        if key not in self.diagnostic_batches:
            ranks=[]
            for idx in range(start,min(start+8,count)):
                o,i=divmod(idx,N-K);ranks.append(tuple(sorted((set(range(K))-{o})|{K+i})))
            y,j,jm,sec=self.predict(a,ranks,sid,'diagnostic')
            for pos,idx in enumerate(range(start,min(start+8,count))):
                check(floatbits(float(j[pos]),float(a['Jst']['J1'][idx])),'original batch replay not bitwise equal Top1')
                if self.m=='WF':check(floatbits(float(jm[pos]),float(a['Jst']['minADE'][idx])),'original batch replay not bitwise equal minADE6')
            self.diagnostic_batches[key]=True
        payload=dict(sid=sid,original_index=index,batch_start=start,stored=stored,singleton=list(actual),reason='batch composition difference: original batch replay bitwise matched',donor_row_id=int(d['row_id']),diagnosed_actions=self.diagnosed)
        if self.m=='WF':
            scores=hook['scores'][0].astype(float);prob=np.exp(scores-scores.max());prob/=prob.sum()
            payload.update(decoder_raw_logits=scores.tolist(),softmax_diagnostic_only=prob.tolist(),native_returned6_ADE=np.linalg.norm(rr[0].astype(float)-a['labels'][None,:,:2].astype(float),axis=-1).mean(-1).tolist())
        write('diagnostics/'+self.m+'_'+self.role+'_'+sid+'_'+str(index)+'.json',payload)

    def formal(self):
        frozen();v=json.loads((ROOT/'verify'/f'verify_{self.m}_{self.role}.json').read_text())
        check(v['passed'] and v['freeze_sha256']==self.att['freeze_sha256'],'formal code not same as verification')
        final=ROOT/'formal'/f'records_{self.m}_{self.role}.csv';done=ROOT/'formal'/f'COMPLETE_{self.m}_{self.role}.json';partial=final.with_suffix('.csv.partial')
        check(not final.exists() and not done.exists() and not partial.exists(),'formal is once only')
        n=0;K=self.e['K'];started=utc()
        with partial.open('w',newline='',encoding='utf8') as f:
            w=csv.writer(f);w.writerow(FIELDS)
            for wi,sid in enumerate(sorted(self.by)):
                a=self.window(sid);rec=a['rec'];g=self.donors[int(self.by[sid][0]['donor_row_id'])]['group_id'];before=sum(v for k,v in self.count.items() if k!='diagnostic')
                y,j,sec=self.jone(a,tuple(range(K)),sid,'baseline')
                check(all(floatbits(j[t],self.oldbases[sid][t]) for t in range(2 if self.m=='WF' else 1)),'formal baseline not bitwise H')
                n+=1;w.writerow([n,'formal','baseline',sid,rec,g,-1,-1,-1,repr(j[0]),'' if j[1] is None else repr(j[1]),repr(sec)])
                for p in self.by[sid]:
                    orig,real,donor,ranks,index,d=self.inputs(sid,p)
                    yr,jr,secr=self.jone(real,ranks,sid,'real')
                    self.diagnose(orig,yr,sid,index,jr,d)
                    yd,jd,secd=self.jone(donor,ranks,sid,'donor')
                    for role,jj,tt in [('real',jr,secr),('donor',jd,secd)]:
                        n+=1;w.writerow([n,'formal',role,sid,rec,g,int(p['donor_row_id']),int(p['o_rank']),int(p['i_rank']),repr(jj[0]),'' if jj[1] is None else repr(jj[1]),repr(tt)])
                expected=1+2*len(self.by[sid]);check(sum(v for k,v in self.count.items() if k!='diagnostic')-before==expected,'per-window forward count')
                f.flush();write('formal/progress_'+self.m+'_'+self.role+'.json',dict(model=self.m,role=self.role,pid=os.getpid(),windows_done=wi+1,windows=self.e['W'],formal_forwards=n,planned=self.e['formal'],diagnostic_actions=self.diagnosed,diagnostic_forwards=self.count.get('diagnostic',0),all_finite=True,utc=utc(),elapsed_s=round(time.time()-self.started,1)),replace=True)
                if wi%10==0:print('FORMAL_PROGRESS',self.m,self.role,wi+1,'/',self.e['W'],'forwards',n,'/',self.e['formal'],flush=True)
        check(n==self.e['formal'] and self.count.get('baseline')==self.e['W'] and self.count.get('real')==self.e['P'] and self.count.get('donor')==self.e['P'],'formal totals')
        with partial.open(newline='') as f:rd=csv.reader(f);check(next(rd)==FIELDS and sum(1 for _ in rd)==n,'formal CSV verification')
        partial.replace(final)
        write('formal/COMPLETE_'+self.m+'_'+self.role+'.json',dict(model=self.m,role=self.role,complete=True,registered=self.e['formal'],formal_forwards=n,diagnostic_forwards=self.count.get('diagnostic',0),diagnostic_actions=self.diagnosed,predict_calls=sum(self.calls.values()),all_finite=True,records_sha256=sha(final),windows=self.e['W'],counts=self.count,runtime=self.runtime,start_utc=started,end_utc=utc(),freeze_sha256=self.att['freeze_sha256']))
        print('FORMAL_COMPLETE',self.m,self.role,n,'diagnostic',self.count.get('diagnostic',0),flush=True)

def main():
    m,role,phase=sys.argv[1:4];check((m,role) in EXPECT and phase in ('dryrun','verify','formal'),'arguments: MODEL ROLE PHASE');r=None
    def stop(sig,frame):raise KeyboardInterrupt('signal '+str(sig))
    signal.signal(signal.SIGINT,stop);signal.signal(signal.SIGTERM,stop)
    try:
        r=Runner(m,role,phase)
        dict(dryrun=r.dryrun,verify=r.verify,formal=r.formal)[phase]();r.att.update(status='passed',end_utc=utc());r.save()
    except BaseException as e:
        if r is not None:r.att.update(status='failed' if not isinstance(e,KeyboardInterrupt) else 'interrupted',end_utc=utc(),error=repr(e),traceback=traceback.format_exc());r.save()
        write('STOPPED_'+m+'_'+role+'_'+phase+'.json',dict(model=m,role=role,phase=phase,error=repr(e),traceback=traceback.format_exc(),utc=utc()))
        raise
if __name__=='__main__':main()
