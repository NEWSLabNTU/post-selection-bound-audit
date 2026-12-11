from common import *
import recovery as R
REF=P/'smoke_v2/runs/autobot_A';T=N/'tests';S=N/'source/smoke_spec.json'
def expectation():
 meta=json.loads((REF/'run_meta.json').read_text());ep=rows(REF/'epochs.jsonl');out=dict(order_sha=meta['order_sha'],epochs=[])
 for r,e in zip(rows(REF/'order.jsonl'),ep):out['epochs'].append(dict(epoch=r['epoch']-1,indices=r['indices'],wrapper_order_ids_sha256=e['order_ids_sha256'],indices_sha256=e['order_indices_sha256']))
 return out
def clone(src,name):
 dst=T/name;assert not dst.exists();shutil.copytree(src,dst)
 for p in dst.glob('timing*.json'):p.rename(dst/(p.name+'.excluded'))
 return dst
def prefix(src,dst,k,files):
 for name in files:
  rr=[r for r in rows(src/name) if r['epoch']<=k];(dst/name).write_text(''.join(json.dumps(r)+'\n' for r in rr))
def plan(label,run,target,resume):
 argv=[PY,'-B',str(P/'impl_v2/train_wrapper.py'),'--model','autobot','--spec',str(S),'--run-dir',str(run),'--epochs','16','--stop-after',str(target)]
 if resume:argv+=['--resume']
 return dict(commands=[dict(label=label,argv=argv,run=str(run),expected=str(T/'expected.json'),target_epoch=target,gpu=True,smoke_budget=True)])
def compare(run,k):
 a=rows(REF/'steps.jsonl');b=rows(run/'steps.jsonl');require=lambda x,msg: R.require(x,msg)
 require([r for r in a if r['epoch']<=k]==[r for r in b if r['epoch']<=k],'reference step losses/states differ')
 require([r for r in rows(REF/'epochs.jsonl') if r['epoch']<=k]==[r for r in rows(run/'epochs.jsonl') if r['epoch']<=k],'reference epoch states differ')
 if k%5==0:
  require(R.equal(R.load(REF/f'ckpt_epoch_{k:03d}.pt'),R.load(run/f'ckpt_epoch_{k:03d}.pt')),'full reference checkpoint differs')
  with R.tw.np.load(REF/f'eval_epoch_{k:03d}.npz') as aa,R.tw.np.load(run/f'eval_epoch_{k:03d}.npz') as bb:require(set(aa.files)==set(bb.files) and all(R.equal(aa[n],bb[n]) for n in aa.files),'reference eval output differs')
def command(p,name):
 file=T/(name+'_plan.json');put(file,p);cpu([PY,'-B',str(N/'code_r3/common.py'),str(file)],name)
def verify_j():
 base=expectation()
 for bad in [True,False]:
  tag='j_bad' if bad else 'j_match';root=T/tag;root.mkdir();run=root/'run';run.mkdir();mark=root/'next.txt';ex=copy_json(base)
  if bad:ex['epochs'][0]['indices'][0],ex['epochs'][0]['indices'][1]=ex['epochs'][0]['indices'][1],ex['epochs'][0]['indices'][0]
  put(root/'expected.json',ex);shutil.copy2(REF/'run_meta.json',run/'run_meta.json')
  for filename in ['order.jsonl','epochs.jsonl']:(root/filename).write_text(''.join(json.dumps(x)+'\n' for x in rows(REF/filename)[:2]))
  placeholder=[PY,'-B',str(N/'code_r3/placeholder.py'),str(root),str(run)]
  follow=[PY,'-B','-c',"from pathlib import Path;Path('"+str(mark)+"').write_text('next')"]
  pp=dict(commands=[dict(label=tag,argv=placeholder,run=str(run),expected=str(root/'expected.json'),target_epoch=2,gpu=False),dict(label=tag+'_next',argv=follow,gpu=False)])
  file=root/'plan.json';put(file,pp)
  try:cpu([PY,'-B',str(N/'code_r3/common.py'),str(file)],tag+'_entry');passed=not bad and mark.exists()
  except RuntimeError:passed=bad and not mark.exists()
  R.require(passed,'j monitor sequence failed');receipt=json.loads((N/'logs'/(tag+'_RECEIPT.json')).read_text());R.require((bad and receipt['returncode']!=0 and receipt['error']) or (not bad and receipt['returncode']==0),'j PID termination / return status failed')
 return True
def copy_json(x):return json.loads(json.dumps(x))
def require_case(name,run,action,k=None,apply=False):
 r=R.prepare(run,json.loads(S.read_text()),expectation(),dry=not apply)
 R.require(r['action']==action and (k is None or r['epoch']==k),'case '+name+' wrong decision')
 return r
def main():
 frozen_ok();T.mkdir();shutil.copy2(P/'smoke/smoke_spec.json',S);meta=json.loads((REF/'run_meta.json').read_text());a1=json.loads((N/'A1/result.json').read_text())
 for r in a1['code']:R.require(meta['code_sha256'][Path(r['file']).name]==r['sha256']==sha(r['file']),'reference frozen code differs')
 R.require(meta['train_samples']==256 and meta['val_windows']==16 and meta['batch_size']==128 and meta['lr']==.00075,'reference spec differs')
 put(T/'REFERENCE_BINDING.json',dict(run=str(REF),spec_sha256=sha(S),checkpoints=[p.name for p in REF.glob('*.pt')],code=meta['code_sha256']))
 put(T/'expected.json',expectation());R.validate(REF,REF/'last.pt',json.loads(S.read_text()),expectation());verify_j()
 seq=T/'segmented';cases={'j':True}
 for k in [2,5,9,10]:
  if k!=2:
   rr=require_case('sequence_resume_'+str(k),seq,'resume',2 if k==5 else 5 if k==9 else 9,apply=True)
  command(plan('fixture_to_'+str(k),seq,k,k!=2),'fixture_to_'+str(k));compare(seq,k)
  shutil.copytree(seq,T/('snapshot_'+str(k)))
 cases.update(f=True,a=True)
 # b: true epoch2 state, epoch3 complete step row(s) plus a half last line, other epoch outputs not yet written.
 b=clone(T/'snapshot_2','case_b');prefix(REF,b,2,['steps.jsonl','order.jsonl','epochs.jsonl'])
 nextrows=[r for r in rows(REF/'steps.jsonl') if r['epoch']==3];text=json.dumps(nextrows[0])+'\n'+json.dumps(nextrows[1])[:30];(b/'steps.jsonl').open('a').write(text)
 require_case('b',b,'resume',2,True);command(plan('case_b_resume',b,5,True),'case_b_resume');compare(b,5);cases['b']=True
 # c: authentic last9 plus true complete epoch10 logs/evaluation; evaluation checkpoint not written yet.
 c=clone(T/'snapshot_9','case_c');prefix(T/'snapshot_10',c,10,['steps.jsonl','order.jsonl','epochs.jsonl','eval_history.jsonl']);shutil.copy2(T/'snapshot_10/eval_epoch_010.npz',c/'eval_epoch_010.npz')
 require_case('c',c,'resume',9,True);command(plan('case_c_resume',c,10,True),'case_c_resume');compare(c,10);cases['c']=True
 # d: true last10, absent atomic target10 and byte-prefix temp; never synthesize the missing checkpoint.
 d=clone(T/'snapshot_10','case_d');source=d/'ckpt_epoch_010.pt';source.rename(d/'ckpt_epoch_010.pt.excluded');(d/'ckpt_epoch_010.pt.tmp').write_bytes(source.with_name(source.name+'.excluded').read_bytes()[:1024])
 require_case('d',d,'resume',5,True);command(plan('case_d_resume',d,10,True),'case_d_resume');compare(d,10);cases['d']=True
 e=clone(T/'snapshot_5','case_e');(e/'ckpt_epoch_005.pt').rename(e/'ckpt_epoch_005.pt.excluded');r=require_case('e',e,'restart',0,True);R.require(not Path(r['new_run']).exists() and Path(r['backup']).is_dir(),'e did not preserve scene');cases['e']=True
 g=clone(T/'snapshot_10','case_g');shutil.copy2(T/'snapshot_9/last.pt',g/'ckpt_epoch_005.pt')
 try:require_case('g',g,'resume');raise RuntimeError('g falsely accepted')
 except R.Contradiction:cases['g']=True
 h=T/'case_h';h.mkdir();shutil.copy2(T/'snapshot_2/run_meta.json',h/'run_meta.json');require_case('h',h,'stop');cases['h']=True
 i=clone(T/'snapshot_9','case_i1');prefix(T/'snapshot_10',i,10,['steps.jsonl','order.jsonl','epochs.jsonl','eval_history.jsonl']);shutil.copy2(T/'snapshot_10/eval_epoch_010.npz',i/'eval_epoch_010.npz');(i/'last.pt.tmp').write_bytes((T/'snapshot_10/last.pt').read_bytes()[:1024]);r=require_case('i1',i,'resume',9,True);R.require(not (i/'last.pt.tmp').exists() and (Path(r['backup'])/'last.pt.tmp').exists(),'i1 lost temp scene');cases['i1']=True
 i=clone(T/'snapshot_10','case_i2');(i/'last.pt').write_bytes((i/'last.pt').read_bytes()[:1024])
 try:require_case('i2',i,'resume');raise RuntimeError('i2 falsely accepted')
 except R.Corrupt:cases['i2']=True
 R.require(set(cases)==set(['a','b','c','d','e','f','g','h','i1','i2','j']) and all(cases.values()),'not all branches passed')
 frozen_ok();put(T/'ALL_PASS.json',dict(cases=cases,executor_sha256=freeze(),gpu_ledger=json.loads((T/'SMOKE_LEDGER.json').read_text()),utc=utc()));print('ALL_RECOVERY_MONITOR_TESTS_PASS',flush=True)
if __name__=='__main__':
 register(os.getpid(),'recovery_tests',sys.argv)
 try:main()
 except BaseException as e:put(N/'TESTS_FAILED.json',dict(error=str(e),type=type(e).__name__,utc=utc()));raise
