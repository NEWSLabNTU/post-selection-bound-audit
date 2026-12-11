from common import *
import recovery as R
tw=R.tw
def eval_worker(kind,lr,checkpoint,dest):
 register(os.getpid(),'C_eval_'+kind,sys.argv);dest=Path(dest);dest.mkdir(parents=True);tw.torch.set_num_threads(4);tw.set_numeric_state();spec=json.loads((N/'formal_spec.json').read_text());cfg,_=tw.build_cfg(spec,kind,lr)
 model=tw.AutoBotEgo(cfg) if kind=='autobot' else tw.sm.GateSimple(with_agents=kind=='gate');train=tw.AutoBotDataset(cfg,is_validation=False);val=tw.AutoBotDataset(cfg,is_validation=True)
 ids=[val[i]['scenario_id'] for i in range(len(val))];ix=sorted(range(len(ids)),key=lambda i:ids[i]);dev=tw.torch.device('cuda:0');model.to(dev);ck=tw.load_checkpoint(checkpoint);model.load_state_dict(ck['model']);epoch=ck['epoch']
 for name in ['repeat1','repeat2','replay']:
  d=dest/name;d.mkdir();tw.evaluate(model,kind,val,ix,spec['val_meta'],dev,d,epoch,ck['global_step'])
 z=[]
 for name in ['repeat1','repeat2','replay']:
  with tw.np.load(dest/name/f'eval_epoch_{epoch:03d}.npz') as a:z.append({k:a[k] for k in a.files})
 original=Path(checkpoint).parent/f'eval_epoch_{epoch:03d}.npz'
 with tw.np.load(original) as a:old={k:a[k] for k in a.files}
 # C3 also runs a separate new process below; this comparison checks source identity before it.
 c3=all(R.equal(z[0][k],old[k]) for k in old);trajectory=float(tw.np.max(tw.np.abs(z[0]['traj']-z[1]['traj'])));prob=float(tw.np.max(tw.np.abs(z[0]['prob']-z[1]['prob'])));top=bool(tw.np.array_equal(z[0]['prob'].argmax(-1),z[1]['prob'].argmax(-1)))
 maxima=[0.,0.];switches=0
 model.eval()
 with tw.torch.inference_mode():
  for row,index in enumerate(ix):
   sid=ids[index]
   for j in range(3):
    b=tw.to_device(val.collate_fn([val[index]]),dev);x=b['input_dict'];g=tw.np.random.RandomState(int(hashlib.sha256(('autobot-slot-v1|'+sid+'|'+str(j)).encode()).hexdigest()[:8],16));perm=tw.torch.tensor([0,*list(g.permutation(tw.np.arange(1,15)))],device=dev)
    for field in ['obj_trajs','obj_trajs_mask']:x[field]=x[field].index_select(1,perm)
    out,_,_=tw.forward(model,kind,b);tr=out['predicted_trajectory'][0].float().cpu().numpy();pr=out['predicted_probability'][0].float().cpu().numpy();maxima[0]=max(maxima[0],float(tw.np.max(tw.np.abs(tr-z[0]['traj'][row]))));maxima[1]=max(maxima[1],float(tw.np.max(tw.np.abs(pr-z[0]['prob'][row]))));switches+=int(pr.argmax()!=z[0]['prob'][row].argmax())
 put(dest/'C1_C2_C3.json',dict(C1_pass=trajectory<=1e-5 and prob<=1e-6 and top,trajectory_max_difference=trajectory,probability_max_difference=prob,top1_identical=top,C2_descriptive=dict(trajectory_max_difference=maxima[0],probability_max_difference=maxima[1],top1_changed_permutations=switches,permutations_per_window=3,windows=218,salt='autobot-slot-v1'),C3_initial_pass=c3))
 train.close_files();val.close_files();assert trajectory<=1e-5 and prob<=1e-6 and top and c3
def c3_worker(kind,lr,checkpoint,dest):
 register(os.getpid(),'C3_new_process_'+kind,sys.argv);dest=Path(dest);dest.mkdir();tw.torch.set_num_threads(4);tw.set_numeric_state();spec=json.loads((N/'formal_spec.json').read_text());cfg,_=tw.build_cfg(spec,kind,lr);model=tw.AutoBotEgo(cfg) if kind=='autobot' else tw.sm.GateSimple(with_agents=kind=='gate');tr=tw.AutoBotDataset(cfg,is_validation=False);va=tw.AutoBotDataset(cfg,is_validation=True);ids=[va[i]['scenario_id'] for i in range(len(va))];ix=sorted(range(len(va)),key=lambda i:ids[i]);model.to('cuda:0');ck=tw.load_checkpoint(checkpoint);model.load_state_dict(ck['model']);tw.evaluate(model,kind,va,ix,spec['val_meta'],tw.torch.device('cuda:0'),dest,ck['epoch'],ck['global_step'])
 with tw.np.load(dest/f"eval_epoch_{ck['epoch']:03d}.npz") as a,tw.np.load(Path(checkpoint).parent/f"eval_epoch_{ck['epoch']:03d}.npz") as b:assert set(a.files)==set(b.files) and all(R.equal(a[k],b[k]) for k in a.files)
 put(dest/'C3_PASS.json',dict(pass_=True,new_process=True));tr.close_files();va.close_files()
def compare_replay(src,dst):
 src,dst=Path(src),Path(dst);old=R.load(src/'ckpt_epoch_050.pt');new=R.load(dst/'ckpt_epoch_050.pt');assert R.equal(old,new),'C4 checkpoint differs'
 for f in ['steps.jsonl','order.jsonl','epochs.jsonl','eval_history.jsonl']:
  a=[r for r in rows(src/f) if 45<r['epoch']<=50];b=[r for r in rows(dst/f) if 45<r['epoch']<=50];assert R.equal(a,b),'C4 '+f+' differs'
 with tw.np.load(src/'eval_epoch_050.npz') as a,tw.np.load(dst/'eval_epoch_050.npz') as b:assert set(a.files)==set(b.files) and all(R.equal(a[k],b[k]) for k in a.files)
 previous=R.load(src/'ckpt_epoch_045.pt')['rng'];cpu=[]
 for e in range(46,51):
  current=R.load(dst/f'state_epoch_{e:03d}.pt')['rng'];gen=tw.torch.Generator();gen.set_state(previous['torch']);tw.torch.empty((),dtype=tw.torch.int64).random_(generator=gen)
  cpu.append(dict(epoch=e,python_unchanged=R.equal(previous['python'],current['python']),numpy_unchanged=R.equal(previous['numpy'],current['numpy']),torch_cpu_one_loader_seed_draw=R.equal(gen.get_state(),current['torch'])))
  previous=current
 put(dst/'C4_C5.json',dict(C4_pass=True,C5_cpu=cpu,C5_cpu_explained=all(all(v for k,v in r.items() if k!='epoch') for r in cpu),CUDA_evidence='full C4 checkpoint and training replay bitwise equality',scope='epochs45-50; no claim about every path of all100 epochs',unexplained='report as limitation if any CPU comparison false'))
if __name__=='__main__':
 mode=sys.argv[1]
 if mode in ['eval','c3']:
  kind,lr,ck,dest=sys.argv[2:];lr=None if lr=='none' else float(lr);(eval_worker if mode=='eval' else c3_worker)(kind,lr,ck,dest)
 elif mode=='compare':register(os.getpid(),'C4_compare',sys.argv);compare_replay(*sys.argv[2:])
