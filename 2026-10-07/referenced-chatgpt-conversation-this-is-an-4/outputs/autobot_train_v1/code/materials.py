import os,sys,socket,json,hashlib,zipfile,time,inspect,shutil,math
from pathlib import Path
assert socket.gethostname()=='autodl-container-cf62499659-e84c6e05'
N=Path('/root/autodl-tmp/autobot_train_v1');P=Path('/root/autodl-tmp/autobot_prep_v1')
assert json.loads((N/'A1/result.json').read_text())['passed']
(N/'logs/pids.jsonl').open('a').write(json.dumps(dict(name='materials',pid=os.getpid(),time=time.time()))+'\n')
sys.path.insert(0,str(P/'impl_v2'));import train_wrapper as tw
tw.torch.set_num_threads(1);tw.set_numeric_state();spec=json.loads((N/'formal_spec.json').read_text());source=(P/'impl_v2/train_wrapper.py').read_text();rows=[];budget=[]
for kind in ['autobot','gate','noagent']:
 run=P/'smoke_v2/runs'/(kind+'_A');ckpath=run/'ckpt_epoch_015.pt';ck=tw.load_checkpoint(ckpath)
 required=['model','optimizer','scheduler','rng','epoch','global_step','eval_history','order_sha','model_kind','lr_after_epoch','sampler'];assert all(k in ck for k in required)
 assert ck['epoch']==15 and ck['model_kind']==kind and ck['sampler']==dict(tw.SAMPLER_SPEC,next_set_epoch=15)
 rng=ck['rng'];assert set(rng)=={'python','numpy','torch','cuda'} and len(rng['cuda'])>=1
 cfg,_=tw.build_cfg(spec,kind,None if kind=='autobot' else 0.001);model=tw.AutoBotEgo(cfg) if kind=='autobot' else tw.sm.GateSimple(with_agents=kind=='gate')
 opt,sched,_,_,_=tw.build_optim(model,kind,None if kind=='autobot' else .001,cfg)
 model.load_state_dict(ck['model']);opt.load_state_dict(ck['optimizer']);sched.load_state_dict(ck['scheduler'])
 tw.random.setstate(rng['python']);tw.np.random.set_state(rng['numpy']);tw.torch.set_rng_state(rng['torch'])
 assert tw.random.getstate()==rng['python'] and tw.np.random.get_state()[1].tobytes()==rng['numpy'][1].tobytes() and tw.torch.equal(tw.torch.get_rng_state(),rng['torch'])
 h_epochs=[json.loads(x)['epoch'] for x in (run/'eval_history.jsonl').read_text().splitlines() if x.strip()]
 assert [r['epoch'] for r in ck['eval_history']]==[e for e in h_epochs if e<=15]
 headers={}
 with zipfile.ZipFile(run/'eval_epoch_015.npz') as z:
  for name in z.namelist():
   with z.open(name) as f:
    version=tw.np.lib.format.read_magic(f);shape,fort,dtype=tw.np.lib.format._read_array_header(f,version)
   headers[name]=dict(shape=list(shape),dtype=str(dtype))
 assert {'ids.npy','traj.npy','prob.npy','top1.npy','minADE6.npy'}<=set(headers)
 state=next(run.glob('state_epoch_*.pt'),None)
 sfields=None
 if state:
  s=tw.load_checkpoint(state);sfields=list(s);assert set(s['rng'])=={'python','numpy','torch','cuda'}
 else:assert "if a.keep_epoch_states: save_checkpoint" in source and "rng=ck['rng']" in source
 row=dict(model=kind,checkpoint=str(ckpath),keys=list(ck),rng_keys=list(rng),cuda_state_devices_count=len(rng['cuda']),sampler=ck['sampler'],eval_file_headers=headers,cpu_load_and_resume_assertions=True,cpu_model_optimizer_scheduler_loaded=True,cpu_rng_components_restored=True,cuda_rng_restore_not_executed_in_stage_A=True,full_cuda_restore_evidence='prep smoke_v2 A/B GPU resume comparison',metrics_fields_entered_memory_via_checkpoint=True,metric_values_not_accessed_or_reported=True,keep_epoch_states_supported=True,existing_epoch_state_keys=sfields)
 rows.append(row)
 # Only file sizes and structural counts, never metric values.
 checkpoint_sizes=[p.stat().st_size for p in run.glob('*.pt')];cs=max(checkpoint_sizes)
 step_rows=sum(1 for l in (run/'steps.jsonl').open() if l.strip());epoch_rows=sum(1 for l in (run/'epochs.jsonl').open() if l.strip());ev_count=len(list(run.glob('eval_epoch_*.npz')))
 lognames=['steps.jsonl','epochs.jsonl','order.jsonl','eval_history.jsonl'];sizes={k:(run/k).stat().st_size for k in lognames}
 steps=math.ceil(8819/128);npz=max(p.stat().st_size for p in run.glob('eval_epoch_*.npz'))*218/16
 logs=sizes['steps.jsonl']/step_rows*steps*100+sizes['epochs.jsonl']/epoch_rows*100+sizes['order.jsonl']/epoch_rows*100*8819/256+sizes['eval_history.jsonl']/ev_count*20+2_000_000
 formal=21*cs+20*npz+logs
 replay=8*cs+npz+logs*0.06+2_000_000
 budget.append(dict(model=kind,checkpoint_max_bytes=cs,measured_checkpoint_files=len(checkpoint_sizes),measured_step_rows=step_rows,measured_epochs=epoch_rows,measured_log_bytes=sizes,formal_bytes_estimate=math.ceil(formal),replay_bytes_estimate=math.ceil(replay),measured_eval_npz_max_bytes=max(p.stat().st_size for p in run.glob('eval_epoch_*.npz'))))
checks=dict(A5_no_missing=True,models=rows,read_code_evidence={'predictions':'evaluate np.savez eval_epoch_XXX.npz float32 traj/prob float64 window metrics','checkpoint':'build_checkpoint / save_checkpoint full state; evaluation and last call same ck','resume':'main --resume loads last.pt; copy eval checkpoint to fresh replay last.pt, preserve clipped eval_history and metadata','keep_epoch_states':'main argparse and per-epoch save_checkpoint','logs':'steps.jsonl, order.jsonl, epochs.jsonl include per-step losses and model/optimizer state hashes'},no_gpu_initialized=not tw.torch.cuda.is_initialized())
(N/'A5/result.json').write_text(json.dumps(checks,indent=1))
weights={'autobot':1,'gate':2,'noagent':2};formal=sum(weights[r['model']]*r['formal_bytes_estimate'] for r in budget);replay=sum(weights[r['model']]*r['replay_bytes_estimate'] for r in budget);incident=max(r['formal_bytes_estimate'] for r in budget);total=formal+replay+incident;reserve=max(math.ceil(total*.5),2_000_000_000);free=shutil.disk_usage(N).free
(N/'A6/budget.json').write_text(json.dumps(dict(models=budget,formal_total=formal,replay_total=replay,one_incident_copy=incident,total=total,reserve=reserve,required=total+reserve,free=free,passed=free>=total+reserve,units='bytes; disk margin uses 2 decimal GB minimum; metadata estimates include 2MB per run',steps_per_epoch=69),indent=1))
assert checks['no_gpu_initialized'];print('A5_NO_MISSING',flush=True);print('A6_BUDGET',total+reserve,'FREE',free,'PASS',free>=total+reserve,flush=True)
