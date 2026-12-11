"""mode_forward_v1 (r5) forward runner. One model and one phase per process:
  precheck  CPU, no model: launch conditions (round-1 files, table/checkpoint/source hashes) and every structural
            check of every action (H action map, tokens, assemble rule), before the freeze.
  verify    step 1: first 10 windows (sid order), S0 twice, bitwise H base, repeat tolerances.
  formal    step 2: every main window: S0, oracle a* (G>0), 3 random; saves outputs_{m}.npz.
Model loading, runtime settings, input assembly, modes_batch/gains_J/metrics are the composition_run_v3 / H code
unchanged. WF records the decoder output through a read-only forward hook on model.model.decoder (same as
composition_run_v3 observe); SF records the 8-d latent through a read-only forward pre-hook on the frozen VAE's
decoder MLP (the input of SF utils.py:593-595 decode -> _TrajectoryVAE.decode, utils.py:508-511)."""
import os,sys
sys.dont_write_bytecode=True
assert os.environ.get('PYTHONDONTWRITEBYTECODE')=='1'
os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8'
os.environ['OMP_NUM_THREADS']='2';os.environ['MKL_NUM_THREADS']='2'
import json,time,signal,traceback,subprocess,math
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mf_common import *

def gpu():
    def query(cmd):
        p=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE); check(p.returncode==0,'GPU query failed '+p.stderr.decode())
        return p.stdout.decode()
    used=int(query(['nvidia-smi','--query-gpu=memory.used','--format=csv,noheader,nounits']).split()[0])
    apps=query(['nvidia-smi','--query-compute-apps=pid','--format=csv,noheader']).split()
    return used,apps

def assemble(a,K,o,inpos):
    """composition_run_v3 assemble (real input): drop out-rank o, add pool position inpos, ranks sorted."""
    check(0<=o<K<=inpos<len(a['pool']),'action indices')
    ranks=tuple(sorted((set(range(K))-{o})|{inpos})); tensor=np.concatenate([a['ego'][None],a['pool'][list(ranks)]])
    check(tensor[-1].tobytes()==a['pool'][inpos].tobytes(),'incoming row order')
    keep=[0]+[j+1 for j in range(K) if j!=o]
    check(tensor[:-1].tobytes()==a['baseline_agents'][keep].tobytes(),'real input differs from S0 minus out')
    return ranks

def launch_conditions():
    """Prompt 'launch conditions': round-1 files, table hashes, checkpoint and source hashes as in round-1 report 6 and 9."""
    out={}
    for n in ('mode_check_v1_report.md','slot_identity_WF.json','tables_sha256.txt','SOURCE_HASH_VERIFICATION.json','environment.json','wf_proxy_results.json'):
        check((MC/n).is_file(),'round-1 file missing '+n); out['sha256_'+n]=sha(MC/n)
    for n,h in TABLE_SHA.items(): check(sha(MC/'tables'/n)==h,'table hash '+n)
    out['tables']=dict(TABLE_SHA)
    env=json.loads((MC/'environment.json').read_text()); check(env['checkpoint_hashes']==CKPT_SHA,'round-1 environment hashes differ from constants')
    step1=json.loads((HROOT/'step1_summary.json').read_text()); ck={}
    for m in ('SF','WF'):
        s=step1['models'][m]; ck[m]=sha(s['checkpoint']['path']); check(ck[m]==CKPT_SHA[m]==s['checkpoint']['sha256'],'checkpoint '+m)
    for k in ('vae_weights','z_stats'):
        s=step1['models']['SF'][k]; ck['SF_'+k]=sha(s['path']); check(ck['SF_'+k]==CKPT_SHA['SF_'+k]==s['sha256'],'SF '+k)
    out['checkpoints']=ck
    sv=json.loads((MC/'SOURCE_HASH_VERIFICATION.json').read_text()); check(sv['all_match'],'round-1 source verification')
    src={}
    for m,rows in sv['models'].items():
        for r in rows: h=sha(r['path']); check(h==r['actual']==r['expected'],'source changed '+r['path']); src[r['path']]=h
    check(sha(sv['adapter']['path'])==sv['adapter']['actual']==ADAPTER_SHA,'adapter vendor copy changed')
    out['sources']=src; out['adapter_vendor_copy']=ADAPTER_SHA
    refs={}
    for n in ('h_data.py','hcommon.py'):
        a,b=sha(ROOT/'reference'/n),sha(CR/'reference'/n); check(a==b,'reference copy differs '+n)
        refs[n]=dict(copy=a,composition_run_v3=b,h_run_v1_code=sha(HROOT/'code'/n))
    a=sha(ROOT/'reference/adapters_H_vendor_copy.py'); check(a==ADAPTER_SHA,'adapter copy'); refs['adapters.py']=dict(copy=a,h_vendor=ADAPTER_SHA)
    out['reference_copies']=refs
    plan=json.loads((SRC/'plan.json').read_text()); check(int(plan['gain_batch'])==GAIN_BATCH,'gain_batch is not 8'); out['gain_batch']=GAIN_BATCH
    out['disk_free_bytes']=disk_free_bytes()
    return out

class Runner:
    def __init__(self,m,phase,nowrite=False):
        self.m=m;self.phase=phase;self.e=EXPECT[m];self.count={};self.calls={};self.started=time.time();self.nhook=0;self.hook=None;self.nowrite=nowrite
        cpu=phase=='precheck'; disk()
        if not cpu:
            self.freeze=frozen(); used,apps=gpu(); check(used<200 and not apps,'GPU not idle: used=%s apps=%s'%(used,apps))
        self.attfile='ledger_attempts/'+time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'_'+m+'_'+phase+'_'+str(os.getpid())+'.json'
        self.att=dict(model=m,phase=phase,pid=os.getpid(),start_utc=utc(),end_utc=None,status='running',forwards=0,counts={},predict_calls=0,error='',
                      freeze_sha256=None if cpu else sha(ROOT/'FREEZE.json'))
        self.save()
        hc=loadcopy('hcommon');self.ctx=hc.Ctx();self.hc=hc
        self.manifest={e['path']:e['sha256'] for e in json.loads((HROOT/'inputs_manifest.json').read_text())['entries']}
        if not cpu: self.model_setup(m)
        self.oracle,self.random=load_tables(m)
        am=self.ctx.npz(HROOT/'structure'/f'action_map_{m}.npz'); st=self.ctx.js(HROOT/'structure'/f'structure_{m}.json')
        check(sha(HROOT/'structure'/f'action_map_{m}.npz')==st['action_map']['sha256'],'action map changed')
        self.am=am; self.mapidx={str(s):i for i,s in enumerate(am['scene_ids'])}
        check(int(am['K'])==self.e['K'],'K')
        self.orow={r['sid']:r for r in self.oracle}; check(len(self.orow)==len(self.oracle)==self.e['W'],'oracle table windows')
        self.rrows={}
        for r in self.random: self.rrows.setdefault(r['sid'],[]).append(r)
        check(set(self.rrows)==set(self.orow) and all([int(x['draw']) for x in v]==[1,2,3] for v in self.rrows.values()),'random table structure')
        check(set(self.orow)==set(self.mapidx),'tables vs action map')
        self.sids=sorted(self.orow)
        check(sum(float(self.orow[s]['G'])>0 for s in self.sids)==self.e['active'],'G>0 count')
        for s in self.sids:
            g=self.orow[s]['recording']; check(g==self.ctx.qgroup[s] and g not in self.ctx.sealed and g==str(am['groups'][self.mapidx[s]]),'recording / sealed '+s)
        check(len({self.orow[s]['recording'] for s in self.sids})==self.e['R'],'recordings')
        check(not ({self.orow[s]['recording'] for s in self.sids} & self.ctx.sealed),'sealed recording in target set')
        self.oldbases={}
        with (HROOT/'formal'/f'records_{m}.csv').open(newline='') as f:
            for r in csv.DictReader(f):
                if r['ftype']=='base' and r['scene_id'] in self.orow:
                    check(r['scene_id'] not in self.oldbases,'duplicate H base'); self.oldbases[r['scene_id']]=(float(r['J_top1']),float(r['J_minADE6']) if m=='WF' else None)
        check(len(self.oldbases)==self.e['W'],'H baseline coverage')
        self.cache={};self.diagnosed=0;self.diag_batches={};self.ties=dict(top1=0,top6_boundary=0,within_top6=0)
        self.nact=self.e['active']+3*self.e['W']
        if not nowrite:
            for d in ['verify','formal','diagnostics','ledger_attempts']:(ROOT/d).mkdir(exist_ok=True)

    def model_setup(self,m):
        """composition_run_v3 model block unchanged, plus the read-only recording hooks."""
        self.anchor=json.loads((HROOT/'step1_summary.json').read_text())['models'][m]
        tm=self.ctx.js(SRC/'teacher_manifest.json');spec=tm['specs'][m]
        check(spec['project_root']==self.anchor['project_root'],'project root changed')
        check(spec['checkpoint']==self.anchor['checkpoint']['path'] and spec['checkpoint_sha256']==self.anchor['checkpoint']['sha256']==CKPT_SHA[m],'checkpoint spec changed')
        for rel,h in self.anchor['source'].items():check(sha(Path(spec['project_root'])/rel)==h,'source changed '+rel)
        for k in ['checkpoint','vae_weights','z_stats']:
            if k in self.anchor:check(sha(self.anchor[k]['path'])==self.anchor[k]['sha256'],'model '+k+' changed')
        sys.path.insert(0,str(SRC));import common as native_common
        check(Path(native_common.__file__).resolve()==SRC/'common.py','wrong native common')
        native_common.verify_registration();native_common.vendors()
        self.data=loadcopy('h_data')
        import torch
        self.torch=torch;check(torch.cuda.is_available(),'GPU absent')
        torch.set_num_threads(2);torch.use_deterministic_algorithms(True);torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False;torch.backends.cudnn.benchmark=False
        from cross_backbone.adapters import SkillFormerAdapter,WayformerAdapter
        import cross_backbone.adapters as adm
        check(sha(adm.__file__)==sha(HROOT/'vendor_copies/adapters.py')==ADAPTER_SHA,'adapter changed')
        self.adapter_file=str(adm.__file__)
        self.ad=(SkillFormerAdapter if m=='SF' else WayformerAdapter)(spec,'cuda:0',MODEL_SEED);torch.set_num_threads(2)
        pl=self.ad.native.pl if m=='SF' else self.ad.model
        check(not pl.training and all(not p.requires_grad and p.dtype==torch.float32 for p in pl.parameters()),'model not frozen FP32')
        check(self.ad.get_K()==self.e['K'],'K changed')
        self.runtime=dict(python=sys.executable,torch=torch.__version__,numpy=np.__version__,GPU=torch.cuda.get_device_name(0),threads=torch.get_num_threads(),deterministic=torch.are_deterministic_algorithms_enabled(),matmul_tf32=torch.backends.cuda.matmul.allow_tf32,cudnn_tf32=torch.backends.cudnn.allow_tf32,cudnn_benchmark=torch.backends.cudnn.benchmark,CUBLAS_WORKSPACE_CONFIG=os.environ['CUBLAS_WORKSPACE_CONFIG'],OMP=os.environ['OMP_NUM_THREADS'],MKL=os.environ['MKL_NUM_THREADS'],seed=MODEL_SEED,batch_size=1,precision='FP32',adapter_file=self.adapter_file)
        check(self.runtime['python']==PY,'python changed')
        check(self.runtime['torch']=='2.7.1+cu118' and self.runtime['GPU']=='NVIDIA GeForce RTX 4090','runtime changed')
        if m=='WF':
            dec=self.ad.model.model.decoder; check(dec.config.k_components==16,'k_components')
            dec.register_forward_hook(self.observe_wf)
        else:
            net=self.ad.native.model.net; vdec=net.decoder.vae.decoder
            check(isinstance(vdec,torch.nn.Sequential) and vdec[0].in_features==8,'SF VAE decoder structure')
            vdec.register_forward_pre_hook(self.observe_sf)

    def observe_wf(self,module,inputs,output):
        self.nhook+=1
        self.hook=dict(scores_t=output[0].detach().clone(),scores=output[0].detach().cpu().numpy().copy(),raw=output[1].detach().cpu().numpy().copy())
        check(self.hook['scores'].dtype==np.float32 and self.hook['raw'].dtype==np.float32,'WF decoder dtype')
        check(np.isfinite(self.hook['scores']).all() and np.isfinite(self.hook['raw']).all(),'nonfinite WF raw decoder output')

    def observe_sf(self,module,inputs):
        self.nhook+=1
        self.hook=dict(z=inputs[0].detach().cpu().numpy().copy())
        check(self.hook['z'].dtype==np.float32 and np.isfinite(self.hook['z']).all(),'SF latent')
        return None

    def save(self):
        self.att.update(forwards=int(sum(self.count.values())),counts=dict(self.count),predict_calls=sum(self.calls.values()))
        if not self.nowrite: write(self.attfile,self.att,replace=True)

    def window(self,sid):
        if sid in self.cache: return self.cache[sid]
        check(sid in self.orow,'window outside main set')
        folder=SRC/'data'/self.m/sid; hs={}
        for fn in ('native.npz','gains.npz','complete.json'):
            p=folder/fn; h=sha(p); check(h==self.manifest.get(str(p)),'input hash differs from H manifest '+str(p)); hs[fn]=h
        a=self.ctx.npz(folder/'native.npz',sid,['pool','ego','matrix','baseline_agents','labels'])
        check(a['pool'].dtype==np.float32 and a['baseline_agents'].shape==(self.e['K']+1,20,9),'target shape')
        check(a['labels'].shape[0]==30 and a['labels'].shape[1]>=2 and np.isfinite(a['labels']).all(),'target labels invalid')
        info=self.ctx.js(folder/'complete.json',sid); a['tokens']=[str(t) for t in info['tokens']]; a['J0']=float(info['J0']); a['G1']=float(info['G1'])
        a['Jst']=self.ctx.npz(folder/'gains.npz',sid,['J1']+(['minADE'] if self.m=='WF' else []))
        a['rec']=self.ctx.qgroup[sid]; a['sha']=hs
        wi=self.mapidx[sid]; N=int(self.am['N'][wi]); K=self.e['K']; check(len(a['pool'])==N==len(a['tokens']),'N')
        a['N']=N; a['off']=int(self.am['offsets'][wi]); check(len(a['Jst']['J1'])==K*(N-K),'n_w')
        check(floatbits(a['J0'],self.oldbases[sid][0]),'complete.json J0 vs H base '+sid)
        self.cache[sid]=a; return a

    def action(self,a,sid,idx,o,i,tok=None):
        """H action_map check for one action index; returns ranks from the assemble rule."""
        K=self.e['K'];N=a['N']
        check(0<=idx<K*(N-K) and o==idx//(N-K) and i==K+idx%(N-K),'index vs (o,i)')
        check(int(self.am['out_rank0'][a['off']+idx])==o and int(self.am['in_rank0'][a['off']+idx])==i,'H action map')
        if tok is not None: check(tok[0]==a['tokens'][o] and tok[1]==a['tokens'][i],'tokens')
        return assemble(a,K,o,i)

    def plan(self,sid):
        """Formal forwards of one window: S0, oracle (G>0), random draws 1..3."""
        a=self.window(sid); r=self.orow[sid]; out=[('S0',0,-1,-1,-1,tuple(range(self.e['K'])))]
        check(int(r['N'])==a['N'] and int(r['K'])==self.e['K'],'oracle row N/K')
        check(floatbits(float(r['J_S0_top1']),a['J0']),'oracle row J0')
        G=float(r['G'])
        if G>0:
            idx=int(r['a_index']);o=int(r['o_rank0']);i=int(r['in_rank0'])
            ranks=self.action(a,sid,idx,o,i,(r['o_token'],r['i_token']))
            check(floatbits(float(r['J_a_top1']),float(a['Jst']['J1'][idx])),'oracle row J_a')
            check(abs(G-(a['J0']-float(a['Jst']['J1'][idx])))<=1e-12 and floatbits(G,a['G1']),'oracle row G')
            out.append(('oracle',0,idx,o,i,ranks))
        else: check(r['a_index']=='' and a['G1']==0.0,'G=0 row')
        for x in self.rrows[sid]:
            idx=int(x['r_index']);o=int(x['o_rank0']);i=int(x['in_rank0']); check(int(x['n_w'])==len(a['Jst']['J1']),'random n_w')
            out.append(('random',int(x['draw']),idx,o,i,self.action(a,sid,idx,o,i)))
        return a,out

    def precheck(self):
        lc=launch_conditions(); n=0
        for sid in self.sids:
            a,pl=self.plan(sid); n+=len(pl)
        check(n==self.e['formal'],'planned formal forwards %d'%n)
        out=dict(model=self.m,passed=True,windows=len(self.sids),recordings=self.e['R'],planned_formal=n,planned_verify=self.e['verify'],
                 oracle_active=self.e['active'],sealed_groups=len(self.ctx.sealed),sealed_overlap=0,launch_conditions=lc,
                 labels_shape=list(self.window(self.sids[0])['labels'].shape),ended=utc())
        if not self.nowrite: write(f'precheck/precheck_{self.m}.json',out)
        print('PRECHECK',self.m,'PASSED',n,flush=True)

    def predict(self,a,ranks,sid,kind):
        check(kind in ('verify','S0','oracle','random','diagnostic'),'forward kind')
        nr=len(ranks);self.count[kind]=self.count.get(kind,0)+nr;self.calls[kind]=self.calls.get(kind,0)+1;self.save()
        h0=self.nhook;self.hook=None
        y=self.data.modes_batch(self.ad,self.m,a,ranks,sid)
        check(self.nhook==h0+1 and self.hook is not None,'hook did not fire exactly once')
        check(y.dtype==np.float32 and y.shape==(nr,6 if self.m=='WF' else 1,30,2) and np.isfinite(y).all(),'prediction shape/finite')
        j=self.data.gains_J(self.ad,self.m,y,a['labels'])
        jm=np.array([self.data.metrics(v,a['labels'])['minADE'] for v in y]) if self.m=='WF' else None
        check(np.isfinite(j).all() and (jm is None or np.isfinite(jm).all()),'nonfinite metric')
        return y,j,jm

    def record(self,a,ranks,sid,kind):
        y,j,jm=self.predict(a,[tuple(ranks)],sid,kind); h=self.hook
        rec=dict(J=float(j[0]),Jm=float(jm[0]) if jm is not None else float('nan'))
        if self.m=='WF':
            torch=self.torch; sc=h['scores']; raw=h['raw']
            check(sc.shape==(1,16) and raw.shape==(1,16,30,5),'WF raw shapes %s %s'%(sc.shape,raw.shape))
            _,ind=torch.topk(h['scores_t'],k=6,dim=1)          # identical call to wayformer.py:111
            idx=ind.cpu().numpy()[0].astype(np.int64)
            yh=raw[0,:,:,:2]                                     # wayformer.py:112 gather (all 5 channels) + h_data.py modes_batch [...,:2]
            err=float(np.max(np.abs(yh[idx].astype(np.float64)-y[0].astype(np.float64))))
            check(err<=1e-6,'coordinate transform check failed %g %s'%(err,sid))
            check(int(idx[0])==int(np.argmax(sc[0])),'Top-6 first index is not argmax '+sid)
            s=np.sort(sc[0])[::-1]
            t=dict(top1=bool(s[0]==s[1]),top6_boundary=bool(s[5]==s[6]),within_top6=bool(np.any(s[:5]==s[1:6])))
            for k,v in t.items(): self.ties[k]+=int(v)
            rec.update(scores=sc[0].copy(),raw=raw[0].copy(),yhat=yh.copy(),top6=idx,ret=y[0].copy(),coord_err=err,tie=t)
        else:
            z=h['z']; check(z.shape==(1,8),'SF latent shape')
            rec.update(ret=y[0,0].copy(),z=z[0].copy(),coord_err=0.0)
        return rec

    def verify(self):
        check(not (ROOT/'verify'/f'verify_{self.m}.json').exists(),'verification already passed')
        K=self.e['K'];rows=[]
        for sid in self.sids[:10]:
            a=self.window(sid); r1=self.record(a,tuple(range(K)),sid,'verify'); r2=self.record(a,tuple(range(K)),sid,'verify'); old=self.oldbases[sid]
            for r in (r1,r2):
                check(floatbits(r['J'],old[0]),'S0 Top-1 not bitwise H base '+sid)
                if self.m=='WF': check(floatbits(r['Jm'],old[1]),'S0 minADE6 not bitwise H base '+sid)
            d=dict(sid=sid,bitwise_H_base=True,returned_max_m=float(np.max(np.abs(r1['ret'].astype(np.float64)-r2['ret']))))
            check(d['returned_max_m']<=1e-5,'returned repeat')
            if self.m=='WF':
                d.update(yhat16_max_m=float(np.max(np.abs(r1['yhat'].astype(np.float64)-r2['yhat']))),scores_max=float(np.max(np.abs(r1['scores'].astype(np.float64)-r2['scores']))),
                         top6_identical=bool(np.array_equal(r1['top6'],r2['top6'])),coord_err_max_m=max(r1['coord_err'],r2['coord_err']),top6=r1['top6'].tolist())
                check(d['yhat16_max_m']<=1e-5 and d['scores_max']<=1e-6 and d['top6_identical'],'WF repeat '+sid)
            else: d.update(latent_max=float(np.max(np.abs(r1['z'].astype(np.float64)-r2['z']))))
            rows.append(d)
        check(self.count==dict(verify=self.e['verify']),'verification count')
        out=dict(model=self.m,passed=True,windows=[r['sid'] for r in rows],forwards=self.count['verify'],rows=rows,
                 max_returned_m=max(r['returned_max_m'] for r in rows),
                 max_yhat16_m=max(r['yhat16_max_m'] for r in rows) if self.m=='WF' else None,
                 max_scores=max(r['scores_max'] for r in rows) if self.m=='WF' else None,
                 ties=dict(self.ties),runtime=self.runtime,freeze_sha256=self.att['freeze_sha256'],ended=utc())
        write(f'verify/verify_{self.m}.json',out); print('VERIFY',self.m,'PASSED',flush=True)

    def diagnose(self,a,sid,idx,rec):
        stored=[float(a['Jst']['J1'][idx])]+([float(a['Jst']['minADE'][idx])] if self.m=='WF' else [])
        actual=[rec['J']]+([rec['Jm']] if self.m=='WF' else [])
        diff=max(abs(x-y) for x,y in zip(actual,stored))
        if diff<=2e-5: return diff,False
        self.diagnosed+=1; check(self.diagnosed<=0.01*self.nact,'diagnostic replays exceed 1% of formal actions (%d)'%self.diagnosed)
        N=a['N'];K=self.e['K'];count=K*(N-K);start=(idx//GAIN_BATCH)*GAIN_BATCH;key=(sid,start)
        if key not in self.diag_batches:
            ranks=[]
            for q in range(start,min(start+GAIN_BATCH,count)):
                o,i=divmod(q,N-K);ranks.append(tuple(sorted((set(range(K))-{o})|{K+i})))
            y,j,jm=self.predict(a,ranks,sid,'diagnostic')
            for pos,q in enumerate(range(start,min(start+GAIN_BATCH,count))):
                check(floatbits(float(j[pos]),float(a['Jst']['J1'][q])),'original batch replay not bitwise equal Top1')
                if self.m=='WF': check(floatbits(float(jm[pos]),float(a['Jst']['minADE'][q])),'original batch replay not bitwise equal minADE6')
            self.diag_batches[key]=True
        write('diagnostics/'+self.m+'_'+sid+'_'+str(idx)+'.json',dict(sid=sid,index=idx,batch_start=start,stored=stored,singleton=actual,max_diff_m=diff,result='original batch replay bitwise equal'))
        return diff,True

    def formal(self):
        f=frozen(); v=json.loads((ROOT/'verify'/f'verify_{self.m}.json').read_text())
        check(v['passed'] and v['freeze_sha256']==self.att['freeze_sha256'],'formal code not same as verification')
        target=ROOT/'formal'/f'outputs_{self.m}.npz'; check(not target.exists() and not (ROOT/'formal'/f'COMPLETE_{self.m}.json').exists(),'formal is once only')
        L={k:[] for k in ['fwd_window','fwd_type','fwd_draw','fwd_action','fwd_o','fwd_i','J_top1','J_minADE6','J_stored_top1','J_stored_minADE6','stored_diff_m','diagnosed','coord_err']}
        A={k:[] for k in (['scores','raw','yhat','top6','ret6','tie_top1','tie_top6_boundary','tie_within_top6'] if self.m=='WF' else ['ret','latent'])}
        Wn={k:[] for k in ['win_sid','win_rec','win_N','gt_labels','G_stored','J0_stored','sha_native','sha_gains','sha_complete']}
        K=self.e['K'];maxdiff=0.0;started=utc()
        for wi,sid in enumerate(self.sids):
            a,pl=self.plan(sid); before=sum(v for k,v in self.count.items() if k!='diagnostic')
            Wn['win_sid'].append(sid);Wn['win_rec'].append(a['rec']);Wn['win_N'].append(a['N']);Wn['gt_labels'].append(a['labels'])
            Wn['G_stored'].append(float(self.orow[sid]['G']));Wn['J0_stored'].append(a['J0'])
            Wn['sha_native'].append(a['sha']['native.npz']);Wn['sha_gains'].append(a['sha']['gains.npz']);Wn['sha_complete'].append(a['sha']['complete.json'])
            for kind,draw,idx,o,i,ranks in pl:
                rec=self.record(a,ranks,sid,kind)
                if kind=='S0':
                    check(floatbits(rec['J'],self.oldbases[sid][0]),'formal S0 not bitwise H base '+sid)
                    if self.m=='WF': check(floatbits(rec['Jm'],self.oldbases[sid][1]),'formal S0 minADE6 not bitwise H base '+sid)
                    js,jms,diff,dg=self.oldbases[sid][0],(self.oldbases[sid][1] if self.m=='WF' else float('nan')),0.0,False
                else:
                    js=float(a['Jst']['J1'][idx]); jms=float(a['Jst']['minADE'][idx]) if self.m=='WF' else float('nan')
                    diff,dg=self.diagnose(a,sid,idx,rec); maxdiff=max(maxdiff,diff)
                for k,x in [('fwd_window',wi),('fwd_type',kind),('fwd_draw',draw),('fwd_action',idx),('fwd_o',o),('fwd_i',i),('J_top1',rec['J']),('J_minADE6',rec['Jm']),
                            ('J_stored_top1',js),('J_stored_minADE6',jms),('stored_diff_m',diff),('diagnosed',dg),('coord_err',rec['coord_err'])]: L[k].append(x)
                if self.m=='WF':
                    for k,x in [('scores',rec['scores']),('raw',rec['raw']),('yhat',rec['yhat']),('top6',rec['top6']),('ret6',rec['ret']),
                                ('tie_top1',rec['tie']['top1']),('tie_top6_boundary',rec['tie']['top6_boundary']),('tie_within_top6',rec['tie']['within_top6'])]: A[k].append(x)
                else: A['ret'].append(rec['ret']);A['latent'].append(rec['z'])
            check(sum(v for k,v in self.count.items() if k!='diagnostic')-before==len(pl),'per-window forward count')
            if wi%25==0 or wi==len(self.sids)-1:
                write(f'formal/progress_{self.m}.json',dict(model=self.m,windows_done=wi+1,windows=self.e['W'],counts=self.count,diagnosed=self.diagnosed,max_stored_diff_m=maxdiff,utc=utc()),replace=True)
                print('FORMAL_PROGRESS',self.m,wi+1,'/',self.e['W'],self.count,flush=True)
        c={k:v for k,v in self.count.items() if k!='diagnostic'}
        check(c==dict(S0=self.e['W'],oracle=self.e['active'],random=3*self.e['W']) and sum(c.values())==self.e['formal'],'formal totals %s'%c)
        arr={}
        for k,v in L.items(): arr[k]=np.array(v,dtype='<U8' if k=='fwd_type' else None)
        for k,v in A.items(): arr[k]=np.stack(v) if k not in ('tie_top1','tie_top6_boundary','tie_within_top6') else np.array(v,bool)
        for k,v in Wn.items(): arr[k]=np.stack(v) if k=='gt_labels' else np.array(v)
        arr['gt_xy']=arr['gt_labels'][...,:2].copy(); arr['gt_valid']=np.isfinite(arr['gt_labels']).all(-1)
        check(arr['gt_valid'].all(),'gt has nonfinite frames')
        arr['model']=np.array(self.m)
        tmp=ROOT/'formal'/f'outputs_{self.m}.partial.npz'; np.savez(tmp,**arr); tmp.replace(target)
        with np.load(target,allow_pickle=False) as z: check(set(z.files)==set(arr) and len(z['J_top1'])==self.e['formal'],'npz readback')
        write(f'formal/COMPLETE_{self.m}.json',dict(model=self.m,complete=True,outputs_sha256=sha(target),outputs_bytes=target.stat().st_size,counts=self.count,formal_forwards=sum(c.values()),
              diagnostic_forwards=self.count.get('diagnostic',0),diagnosed_actions=self.diagnosed,diagnosed_limit=math.floor(0.01*self.nact),formal_actions=self.nact,
              max_stored_diff_m=maxdiff,ties=dict(self.ties),max_coord_err_m=float(max(L['coord_err'])),runtime=self.runtime,start_utc=started,end_utc=utc(),freeze_sha256=self.att['freeze_sha256'],
              arrays={k:[list(v.shape),str(v.dtype)] for k,v in arr.items()}))
        print('FORMAL_COMPLETE',self.m,self.count,flush=True)

def main():
    m,phase=sys.argv[1:3];nowrite='--nowrite' in sys.argv[3:]
    check(m in EXPECT and phase in ('precheck','verify','formal'),'arguments: MODEL PHASE');check(not nowrite or phase=='precheck','nowrite only for precheck');r=None
    def stop(sig,frame):raise KeyboardInterrupt('signal '+str(sig))
    signal.signal(signal.SIGINT,stop);signal.signal(signal.SIGTERM,stop)
    try:
        r=Runner(m,phase,nowrite)
        dict(precheck=r.precheck,verify=r.verify,formal=r.formal)[phase]();r.att.update(status='passed',end_utc=utc());r.save()
    except BaseException as e:
        if r is not None:r.att.update(status='failed' if not isinstance(e,KeyboardInterrupt) else 'interrupted',end_utc=utc(),error=repr(e),traceback=traceback.format_exc());r.save()
        if not nowrite: write('STOPPED_'+m+'_'+phase+'.json',dict(model=m,phase=phase,error=repr(e),traceback=traceback.format_exc(),utc=utc()),replace=True)
        raise
if __name__=='__main__':main()
