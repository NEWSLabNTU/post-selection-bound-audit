"""Mechanical excerpts from already retrieved bytes; no collected code imported."""
import ast
import datetime
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
ORIGINALS=ROOT/'originals'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(name,data):
    with (ROOT/name).open('x',encoding='utf-8',newline='\n') as f:
        f.write(data if isinstance(data,str) else json.dumps(data,ensure_ascii=False,indent=2)+'\n')
def utc(ns):return datetime.datetime.fromtimestamp(ns/1e9,datetime.timezone.utc).isoformat()

record=json.loads((ROOT/'READBACK.json').read_text(encoding='utf-8'))
rows={r['local_name']:r for r in record['files']}
for name,row in rows.items():
    if sha(ORIGINALS/name)!=row['sha256']:raise RuntimeError('local/source mismatch '+name)
chunks=[];index=[]
def lines(name,start,end,label):
    p=ORIGINALS/name;source=p.read_text(encoding='utf-8').splitlines()
    if end>len(source):end=len(source)
    index.append({'file':name,'path':rows[name]['path'],'sha256':sha(p),
                  'start_line':start,'end_line':end,'label':label})
    chunks.extend(['## '+label,'Source: '+rows[name]['path'],
                   'SHA256: '+sha(p),'Lines: '+str(start)+'-'+str(end),'```text',
                   '\n'.join(str(i+1)+': '+source[i] for i in range(start-1,end)),'```',''])
def functions(name,wanted):
    text=(ORIGINALS/name).read_text(encoding='utf-8')
    def walk(node,prefix=''):
        for item in getattr(node,'body',[]):
            if isinstance(item,ast.ClassDef):walk(item,prefix+item.name+'.')
            elif isinstance(item,(ast.FunctionDef,ast.AsyncFunctionDef)):
                q=prefix+item.name
                if q in wanted:lines(name,item.lineno,item.end_lineno,q)
    walk(ast.parse(text))

lines('project/unitraj/train.py',1,1000,'Repository training entry (template; no frozen training plan)')
for n in ('config.yaml','method/autobot.yaml','method/wayformer.yaml'):
    lines('project/unitraj/configs/'+n,1,1000,'Repository configuration '+n)
lines('project/unitraj/datasets/base_dataset.py',39,63,'Native starting_frame and directory iteration')
functions('project/unitraj/datasets/base_dataset.py',{'BaseDataset.collate_fn','BaseDataset.__getitem__'})
functions('project/unitraj/models/base_model/base_model.py',{'BaseModel.training_step','BaseModel.validation_step','BaseModel.predict'})
for model,cls in [('autobot','AutoBotEgo'),('wayformer','Wayformer')]:
    functions('project/unitraj/models/'+model+'/'+model+'.py',{cls+'.forward'})
lines('installed/pytorch_lightning/loops/training_epoch_loop.py',302,355,'Training: fetched batch to precision/transfer/step dispatcher')
lines('installed/pytorch_lightning/loops/evaluation_loop.py',397,442,'Validation/test: precision/transfer/step dispatcher')
functions('installed/pytorch_lightning/loops/fetchers.py',{'_DataFetcher.__next__','_PrefetchDataFetcher.__next__'})
functions('installed/pytorch_lightning/loops/optimization/automatic.py',{'_AutomaticOptimization._training_step'})
functions('installed/pytorch_lightning/loops/optimization/manual.py',{'_ManualOptimization.advance'})
functions('installed/pytorch_lightning/strategies/strategy.py',{'Strategy.batch_to_device','Strategy.training_step',
          'Strategy.validation_step','Strategy.test_step','_ForwardRedirection.__call__'})
functions('installed/pytorch_lightning/core/module.py',{'LightningModule._call_batch_hook',
          'LightningModule._on_before_batch_transfer','LightningModule._apply_batch_transfer_handler'})
functions('installed/pytorch_lightning/core/hooks.py',{'DataHooks.transfer_batch_to_device',
          'DataHooks.on_before_batch_transfer','DataHooks.on_after_batch_transfer'})
functions('installed/pytorch_lightning/trainer/call.py',{'_call_strategy_hook','_call_lightning_module_hook',
          '_call_lightning_datamodule_hook'})
lines('installed/pytorch_lightning/plugins/precision/precision.py',14,42,'Precision base import and inheritance')
functions('installed/pytorch_lightning/plugins/precision/precision.py',{'Precision.train_step_context',
          'Precision.val_step_context','Precision.test_step_context'})
functions('installed/pytorch_lightning/plugins/precision/double.py',{'DoublePrecision.convert_input'})
functions('installed/pytorch_lightning/plugins/precision/half.py',{'HalfPrecision.convert_input'})
functions('installed/pytorch_lightning/plugins/precision/amp.py',{'MixedPrecision.forward_context'})
functions('installed/lightning_fabric/utilities/apply_func.py',{'move_data_to_device'})
lines('installed/lightning_fabric/utilities/apply_func.py',14,28,'move_data_to_device direct imports')
lines('installed/pytorch_lightning/trainer/trainer.py',88,135,'Installed Trainer constructor arguments')

candidate=ROOT.parent/'task_D_order_compare_kernel_candidate_v0_2'/'comparison'
for name,wanted in [('dataset_capture.py',{'capture_dataset_boundary'}),('native_memory.py',{'SceneView.get'}),
                    ('single_directory.py',{'starting_frame'})]:
    p=candidate/name; text=p.read_text(encoding='utf-8');src=text.splitlines()
    for node in ast.walk(ast.parse(text)):
        if isinstance(node,ast.FunctionDef) and (node.name in wanted or 'SceneView.'+node.name in wanted):
            chunks.extend(['## Existing comparison '+name+' '+node.name,'Source: '+str(p),'SHA256: '+sha(p),
                'Lines: '+str(node.lineno)+'-'+str(node.end_lineno),'```text',
                '\n'.join(str(i+1)+': '+src[i] for i in range(node.lineno-1,node.end_lineno)),'```',''])

hook_names={'on_before_batch_transfer','transfer_batch_to_device','on_after_batch_transfer','convert_input',
            'on_train_batch_start','on_validation_batch_start','on_test_batch_start'}
hook_scope=[]
for name in rows:
    if not name.startswith('project/') or not name.endswith('.py'):continue
    tree=ast.parse((ORIGINALS/name).read_text(encoding='utf-8'))
    hits=[{'name':n.name,'line':n.lineno,'end_line':n.end_lineno} for n in ast.walk(tree)
          if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name in hook_names]
    classes=[{'name':n.name,'line':n.lineno,'bases':[ast.unparse(x) for x in n.bases]} for n in ast.walk(tree) if isinstance(n,ast.ClassDef)]
    hook_scope.append({'file':name,'sha256':rows[name]['sha256'],'direct_definitions':hits,'classes':classes})
put('EXCERPTS.md','\n'.join(chunks))
put('EXCERPT_INDEX.json',index)
put('PROJECT_HOOK_DEFINITIONS.json',{'scope':'Only these retrieved project source ASTs; no import or dynamic dispatch execution; not a full-environment absence proof','files':hook_scope})
gaps=[
 {'id':'NO_FROZEN_TRAINING_PLAN','fact':'Retrieved unitraj/train.py and config/method templates. No approved training execution plan was supplied or searched; accelerator/precision/device runtime overrides are not bound.'},
 {'id':'FABRIC_PRECISION_BASE','fact':'pytorch_lightning/plugins/precision/precision.py imports Precision as FabricPrecision from lightning_fabric.plugins; base convert_input implementation was not fetched.',
  'needed_paths':['lightning_fabric/plugins/__init__.py','lightning_fabric/plugins/precision/precision.py']},
 {'id':'TRAINER_SELECTION','fact':'Trainer constructor precision=None was fetched. Connector implementation selecting the actual precision/strategy and hook selector was not fetched.',
  'needed_paths':['pytorch_lightning/trainer/connectors/accelerator_connector.py','pytorch_lightning/trainer/connectors/data_connector.py']},
 {'id':'TRANSFER_EXPORTS_COLLECTION','fact':'move_data_to_device definition fetched; module exports and apply_to_collection dependency not fetched.',
  'needed_paths':['pytorch_lightning/utilities/__init__.py','lightning_fabric/utilities/__init__.py','lightning_utilities/core/apply_func.py']},
 {'id':'TORCH_DATALOADER','fact':'Actual project DataLoader constructor and collate_fn binding fetched; torch DataLoader/fetch/collate implementations not fetched.',
  'needed_paths':['torch/utils/data/dataloader.py','torch/utils/data/_utils/fetch.py','torch/utils/data/_utils/collate.py']},
 {'id':'EVALUATION_ENTRY_SCOPE','fact':'Among eight exact candidates only unitraj/train.py exists; it uses trainer.fit and val_loader. Standalone test/validation entry is not established. No broader repository search performed.'},
 {'id':'UNSHARE_SOURCE','fact':'Installed command version and dpkg metadata fetched, exact installed unshare C source not registered/fetched; no signal propagation test performed.'},
 {'id':'FABRIC_DISTRIBUTION','fact':'No independent lightning or lightning_fabric dist-info matched exact environment site-packages; lightning_fabric/utilities/apply_func.py exists and was fetched. No claim package absence or standalone version.'}
]
put('MISSING_ITEMS.json',{'server_second_connection':False,'items':gaps,'absent_candidates':record['missing']})
table=['| Remote file | Bytes | SHA256 |','|---|---:|---|']
for row in record['files']:table.append('| '+row['path']+' | '+str(row['bytes'])+' | '+row['sha256']+' |')
put('SOURCE_TABLE.md','\n'.join(table)+'\n')
exitrow=json.loads((ROOT/'SSH_EXIT.json').read_text())
receipt={'status':record['status'],'ssh_exit_code':exitrow['exit_code'],
 'local_ssh_started_utc':utc(exitrow['started_ns']),'local_ssh_finished_utc':utc(exitrow['finished_ns']),
 'server_started_utc':utc(record['started_ns']),'server_finished_utc':utc(record['finished_ns']),
 'files':len(rows),'source_files':record['source_file_count'],'bytes':record['total_file_bytes'],
 'all_source_stats_stable':all(r['stable'] for r in rows.values()),
 'all_received_hashes_match':True,'bound_sources':sum(r['expected_sha256'] is not None for r in rows.values()),
 'bound_source_mismatches':[r['path'] for r in rows.values() if r['matches_expected'] is False],
 'scientific_modules_loaded':record['scientific_modules_loaded'],'server_writes_requested':False,
 'network_connections':1,'server_exit_status_observed':True,'remaining_chain_sources_listed':'MISSING_ITEMS.json',
 'all_consumer_chain_source_collected':False}
put('RECEIPT.json',receipt)
put('REPORT.md','''Only the authorized source/metadata readback was executed. SSH exited 0; 38 files (29 source files), 575556 bytes. All source pre/post stat fields were stable; all received file SHA matched; eight comparison-plan UniTraj source hashes matched. No scientific package imported, no data/weight opened, no V1-V8 or comparison executed.

Installed metadata: Python 3.10.22; pytorch-lightning 2.6.6; torch 2.11.0+cu128. Independent lightning and lightning_fabric dist-info were not found in the exact site-packages; this does not mean the lightning_fabric package is absent. Its move_data_to_device implementation was fetched.

unitraj/train.py and three YAML files are repository templates, not frozen training settings. The template passes train_set.collate_fn to both DataLoaders, calls Trainer.fit, uses accelerator cpu/debug or gpu/nondebug and strategy auto/debug or ddp/nondebug. No explicit precision argument is in this template. Installed Trainer defaults precision=None; actual connector selection is not collected.

Retrieved training and evaluation loops call convert_input, _on_before_batch_transfer, then strategy.batch_to_device before step dispatch. Retrieved Strategy calls the LightningModule transfer handler, which calls transfer_batch_to_device then on_after_batch_transfer. Retrieved BaseModel training_step/validation_step directly call self.forward(batch). Source excerpts, including conditional branches, are in EXCERPTS.md with exact line numbers and hashes. This is source evidence, not a statement of input equivalence or execution approval.

AST direct-definition inventory found no named transfer/precision hooks in the 11 fetched project Python files. This is limited to listed files and direct definitions; imported factories, monkey patches, configuration overrides and full environment behavior are not proved absent.

Remaining concrete references are listed in MISSING_ITEMS.json, particularly the inherited Fabric precision base and Trainer connector selection. No additional SSH or retry was performed to fill these gaps.

unshare --version: util-linux 2.37.2. dpkg: util-linux 2.37.2-4ubuntu3.6. No installed C source or signal test was obtained. Readback commands/stdout/stderr and original files are retained.
''')
files={p.relative_to(ROOT).as_posix():sha(p) for p in sorted(ROOT.rglob('*')) if p.is_file()}
put('DELIVERY_FILES.json',files)
print(json.dumps({'receipt':receipt,'delivery_manifest_sha256':sha(ROOT/'DELIVERY_FILES.json'),
                  'excerpts_sha256':sha(ROOT/'EXCERPTS.md'),'missing_sha256':sha(ROOT/'MISSING_ITEMS.json')}))
