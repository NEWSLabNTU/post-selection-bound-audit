"""Local-only reproduce the frozen Wayformer flow guard with the observed seed-06 config."""
import hashlib,json,re,sys
from pathlib import Path
BASE=Path(r'D:\Codex\2026-10-23\task-5')
ENTRY=BASE/'cl471_wayformer_training'/'entry'
log=BASE/'cl471_wayformer_training'/'remote'/'ssh142_log'/'2492_10.2.15.142'
source=ENTRY/'entry_config.py'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(source)=='2a4229aaecd4ea45e589da8f7dfd71723144dd6d1a1c659b8aa6b68c54d61835'
sys.path.insert(0,str(ENTRY))
import entry_config
m=re.search(r'BEGIN_CONFIG_20261006\s*(\{.*?\})\s*END_CONFIG_20261006',(log/'stdout.txt').read_text(encoding='utf8'),re.S)
assert m
values={k:v['value'] for k,v in json.loads(m.group(1))['fields'].items()}
scope={k:values[k] for k in ('run_phase','formal_run_application','accelerator','devices','train_batch_size','accumulate_grad_batches','lr_scale_with_batch')}
scope['segment']={'max_epochs':1,'compare_checkpoint_epochs':[1],'sample_indices_file':{'path':'/tmp3/thsxw_wf/womd_v1/receipts/root_record/SEGMENT_INDICES_v1.json','sha256':'8f2515b8edfdeb4d0521c03880866adda047a318b2de7cbec6dc7ac088057013'}}
scope['coverage_declared']={}
print(json.dumps({'entry_sha':sha(source),'ssh_log_stdout_sha':sha(log/'stdout.txt'),'run_phase':scope['run_phase'],
                  'has_formal_application':isinstance(scope['formal_run_application'],dict),
                  'observed_formal_flows':entry_config.FORMAL_FLOWS,'dispatch_required_flow':'segment',
                  'batch':scope['train_batch_size'],'accumulate_grad_batches':scope['accumulate_grad_batches']},ensure_ascii=False))
try:
    entry_config.check_flow(scope,'segment','segment')
except entry_config.ConfigRefused as e:
    print(json.dumps({'observed_refusal':e.problems,'expected_refusal':'the formal branch runs only the train/resume flows, not segment'},ensure_ascii=False))
    assert 'the formal branch runs only the train/resume flows, not segment' in e.problems
else:
    raise AssertionError('expected refusal did not reproduce')
