from common import *
import recovery as R
tw=R.tw
ITEMS=[('autobot','autobot',None),('gate_lr1e-3','gate',.001),('gate_lr3e-4','gate',.0003),('noagent_lr1e-3','noagent',.001),('noagent_lr3e-4','noagent',.0003)]
def stage(text):
 (N/'PROGRESS.md').write_text('# AutoBot 阶段B/C\n\n'+utc()+' UTC\n\n'+text+'\n');print(utc(),text,flush=True)
def preflight():
 frozen_ok();a=json.loads((N/'A1/result.json').read_text())
 for r in a['code']:assert sha(r['file'])==r['sha256']
 for r in a['cache']:assert sha(r['path'])==r['sha256'] and Path(r['path']).stat().st_size==r['bytes']
 gpu_free();free=shutil.disk_usage(N).free;assert free>=json.loads((N/'A6/budget.json').read_text())['required'],'remaining storage insufficient'
 put(N/'B1_RESULT.json',dict(pass_=True,utc=utc(),free=free,executor_sha256=freeze(),tests_sha256=sha(N/'tests/ALL_PASS.json')))
def argv(kind,lr,run):
 a=[PY,'-B',str(P/'impl_v2/train_wrapper.py'),'--model',kind,'--spec',str(N/'formal_spec.json'),'--run-dir',str(run),'--epochs','100']
 if lr is not None:a+=['--lr',str(lr)]
 return a
def formal():
 assert json.loads((N/'STAGE_A_RESULT.json').read_text())['A5_no_missing'];test=json.loads((N/'tests/ALL_PASS.json').read_text());assert test['executor_sha256']==freeze();preflight();(N/'runs').mkdir();selections={}
 for name,kind,lr in ITEMS:
  stage('正式训练：'+name+'；驱动在线监控读取次序。');gpu_free();run=N/'runs'/name;exfile=N/'A4'/('expected_order_'+name+'.json');expected=json.loads(exfile.read_text());expected['order_sha']=hashlib.sha256('|'.join(r['scenario_id'] for r in expected['dataset_train']).encode()).hexdigest();put(N/'tests'/('formal_expected_'+name+'.json'),expected)
  p=dict(commands=[dict(label='formal_'+name,argv=argv(kind,lr,run),run=str(run),expected=str(N/'tests'/('formal_expected_'+name+'.json')),target_epoch=100,gpu=True)])
  run_sequence(p)
  R.validate(run,run/'last.pt',json.loads((N/'formal_spec.json').read_text()),expected)
  rr=rows(run/'steps.jsonl');assert len(rr)==6900
  for r in rr:
   for k in ['loss_hex','grad_norm_pre_hex','grad_norm_post_hex']:assert math.isfinite(struct.unpack('>f',bytes.fromhex(r[k]))[0])
  meta=json.loads((run/'run_meta.json').read_text());assert meta['code_sha256']['train_wrapper.py']==sha(P/'impl_v2/train_wrapper.py') and meta['code_sha256']['spec:formal_spec.json']==sha(N/'formal_spec.json')
  for st in ['numeric_state_before_build','numeric_state_at_train_start']:
   s=meta[st];assert s['float32_matmul_precision']=='highest' and s['deterministic_algorithms'] and not s['cuda_matmul_tf32'] and not s['cudnn_tf32'] and not s['deterministic_warn_only']
  selected=tw.mt.select_checkpoint(rows(run/'eval_history.jsonl'));put(run/'selection.json',selected);selections[name]=selected;put(run/'B_COMPLETE.json',dict(epochs=100,steps=6900,utc=utc(),read_order_pass=True))
 best={kind:min([name for name,k,lr in ITEMS if k==kind],key=lambda name:(selections[name]['smoothed'],0 if '1e-3' in name else 1)) for kind in ['gate','noagent']}
 put(N/'lr_selection.json',dict(selected=best,all_selections=selections));final=[]
 for kind,name in [('autobot','autobot'),*best.items()]:
  path=N/'runs'/name/f"ckpt_epoch_{selections[name]['selected_epoch']:03d}.pt";final.append(dict(model=kind,run=name,path=str(path),epoch=selections[name]['selected_epoch'],sha256=sha(path)))
 put(N/'FINAL_WEIGHTS.json',final);put(N/'B_COMPLETE.json',dict(runs=5,utc=utc()));return final
def C(final):
 stage('五次正式训练完成；开始训练后认证。');croot=N/'C';croot.mkdir()
 for f in final:
  lr='none' if f['model']=='autobot' else str(.001 if '1e-3' in f['run'] else .0003)
  for mode in ['eval','c3']:
   d=croot/(mode+'_'+f['model']);run_sequence(dict(commands=[dict(label='C_'+mode+'_'+f['model'],argv=[PY,'-B',str(N/'code_r3/phase_c.py'),mode,f['model'],lr,f['path'],str(d)],gpu=True)]))
 for name,kind,lr in ITEMS:
  stage('恢复重放：'+name+'，epoch45到50。');src=N/'runs'/name;dst=croot/('replay_'+name);dst.mkdir()
  for f in ['run_meta.json','config_final.yaml']:shutil.copy2(src/f,dst/f)
  for f in ['steps.jsonl','epochs.jsonl','order.jsonl','eval_history.jsonl']:(dst/f).write_text(''.join(json.dumps(r)+'\n' for r in rows(src/f) if r['epoch']<=45))
  for e in range(5,46,5):shutil.copy2(src/f'eval_epoch_{e:03d}.npz',dst/f'eval_epoch_{e:03d}.npz')
  shutil.copy2(src/'ckpt_epoch_045.pt',dst/'last.pt');shutil.copy2(src/'ckpt_epoch_045.pt',dst/'ckpt_epoch_045.pt')
  a=argv(kind,lr,dst)+['--resume','--stop-after','50','--keep-epoch-states'];run_sequence(dict(commands=[dict(label='C4_'+name,argv=a,run=str(dst),expected=str(N/'tests'/('formal_expected_'+name+'.json')),target_epoch=50,gpu=True)]))
  cpu([PY,'-B',str(N/'code_r3/phase_c.py'),'compare',str(src),str(dst)],'C4_C5_compare_'+name)
 put(croot/'COMPLETE.json',dict(utc=utc(),models=3,replays=5));stage('正式训练与训练后认证完成，正在归档。')
def report(error=None):
 text=(N/'report.md').read_text();test=(N/'tests/ALL_PASS.json');state='停止：'+str(error) if error else '阶段B与C完成'
 text+='\n\n# 阶段B/C执行\n\n'+utc()+' UTC\n\n'+state+'\n\n'
 if test.exists():text+='辅助执行器全部分支验证通过，最终代码哈希见EXECUTOR_FREEZE.json；限额账本见tests/SMOKE_LEDGER.json。\n\n'
 text+='注册、r2提示词与冻结impl_v2未修改。辅助执行器已版本化更新，前后哈希见EXECUTOR_VERSIONS.json。统一执行器直接启动的CPU/GPU子进程均记录PID；初始化前一次SSH短命只读探针（nvidia-smi、df）未留存子PID，作为记录偏离披露，不补造。\n\n'
 if error:text+='未通过后未启动后续运行，未自动重试。错误与已用配额见STOPPED.json及日志。\n'
 if (N/'C/COMPLETE.json').exists():
  for p in (N/'C').glob('*/C4_C5.json'):r=json.loads(p.read_text());text+='C4 '+p.parent.name+'逐位重放通过；CPU随机路径解释：'+str(r['C5_cpu_explained'])+'，仅覆盖45至50。\n'
  text+='\n## 最后一节：验证指标与选择记录\n\n'
  for name,kind,lr in ITEMS:text+=name+'\n```json\n'+json.dumps(dict(history=rows(N/'runs'/name/'eval_history.jsonl'),selection=json.loads((N/'runs'/name/'selection.json').read_text())),ensure_ascii=False,indent=1)+'\n```\n'
 (N/'report.md').write_text(text)
 if (N/'C/COMPLETE.json').exists():
  import tarfile
  rows_=[dict(path=str(p.relative_to(N)),bytes=p.stat().st_size,sha256=sha(p)) for p in N.rglob('*') if p.is_file() and p.name not in ['B_C_OUTPUTS.tgz','B_C_MANIFEST.json']]
  put(N/'B_C_MANIFEST.json',rows_)
  with tarfile.open(N/'B_C_OUTPUTS.tgz','w:gz',compresslevel=3) as t:
   for path in [N/'runs',N/'C',N/'logs',N/'code_r3'] :t.add(path,arcname=str(path.relative_to(N)))
   for p in [N/'report.md',N/'B_C_MANIFEST.json',N/'FINAL_WEIGHTS.json',N/'lr_selection.json',N/'B_AUTHORIZATION.json',N/'EXECUTOR_FREEZE.json']:t.add(p,arcname=p.name)
  put(N/'FINAL_RECEIPT_B_C.json',dict(report_sha256=sha(N/'report.md'),archive_sha256=sha(N/'B_C_OUTPUTS.tgz'),utc=utc(),complete=True))
if __name__=='__main__':
 register(os.getpid(),'master_B_C',sys.argv)
 try:
  assert json.loads((N/'B_AUTHORIZATION.json').read_text())['city_rule_frozen'];frozen_ok();cpu([PY,'-B',str(N/'code_r3/tests.py')],'tests_entry');stage('恢复与监控测试全部通过；重新进行B1。');final=formal();C(final);report();stage('阶段B/C全部完成，GPU已无本轮计算进程。')
 except BaseException as e:put(N/'STOPPED.json',dict(error=str(e),type=type(e).__name__,utc=utc()));report(e);stage('已停止，等待人工处理；见STOPPED.json。');raise
