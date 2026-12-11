"""Mechanical LOCAL assembly only; no science imports, SSH or Linux actions."""
import difflib
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT=Path(__file__).resolve().parent
WORK=ROOT.parent
OLD=WORK/'real_candidate_v0_2'
READ=WORK/'readonly_consumer_binding_20261026'


def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def dump(p,obj):Path(p).write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='ascii')


def flat_template(path):
    # These two frozen templates are flat scalars/list literals, not general YAML.
    result={}
    for raw in path.read_text(encoding='utf-8').splitlines():
        line=raw.split('#',1)[0].strip()
        if not line:continue
        k,v=line.split(':',1);v=v.strip()
        if k in result or not re.fullmatch(r'[A-Za-z_][A-Za-z_0-9]*',k):raise ValueError('template shape')
        if v in ('True','False'):value=v=='True'
        else:
            try:value=json.loads(v)
            except json.JSONDecodeError:
                if not re.fullmatch('[A-Za-z_][A-Za-z_0-9]*',v):raise ValueError('unsupported frozen scalar '+v)
                value=v
        result[k]=value
    return result


def assemble():
    read=json.loads((READ/'READBACK.json').read_text(encoding='utf-8'))
    supplement=json.loads((READ/'supplement_01/READBACK.json').read_text(encoding='utf-8'))
    records={};bindings=[]
    for report,base,key in ((read,READ/'originals','local_name'),(supplement,READ/'supplement_01/originals','relative_path')):
        for item in report['files']:
            local=base/item[key]
            if sha(local)!=item['sha256']:raise ValueError('readback source changed '+str(local))
            row={'path':item['path'],'sha256':item['sha256'],'local_evidence':str(local),
                 'source_observation':'existing read-only source retrieval; not a fresh server observation'}
            if row['path'] in records and records[row['path']]['sha256']!=row['sha256']:raise ValueError('conflicting binding')
            records[row['path']]=row
    oldplan=json.loads((ROOT/'comparison/plan.json').read_text(encoding='utf-8'))
    for row in oldplan['external_sources']:
        if row['path'] in records and records[row['path']]['sha256']!=row['sha256']:raise ValueError('source conflict')
        records.setdefault(row['path'],dict(row,local_evidence=str(ROOT/'comparison/plan.json')))
    dump(ROOT/'comparison/CONSUMER_BINDINGS.json',{'schema':'exact-installed-consumer-sources-v1',
        'files':list(records.values()),'limits':'registered primary source bindings, not hash closure of every imported dependency'})
    template_sources={}
    for model in ('autobot','wayformer'):
        template=READ/('originals/project/unitraj/configs/method/'+model+'.yaml')
        read_config=json.loads((ROOT/'comparison'/(model+'_read_config.json')).read_text(encoding='utf-8'))
        architecture=flat_template(template)
        for key in set(architecture)&set(read_config):
            if architecture[key]!=read_config[key]:raise ValueError('template conflicts with frozen preprocessing '+key)
        config=dict(architecture,**read_config)
        config.update(eval_nuscenes=False,eval_waymo=False,eval_argoverse2=False,ckpt_path=None,
                      train_batch_size=1,eval_batch_size=1)
        dump(ROOT/'comparison'/(model+'_model_config.json'),config)
        template_sources[model]={'path':str(template),'sha256':sha(template),'status':'comparison-only architecture source, not frozen training plan'}
    inputs={name:sha(ROOT/'comparison'/name) for name in (
        'exact_inputs.py','native_memory.py','single_directory.py','autobot_read_config.json','wayformer_read_config.json',
        'autobot_model_config.json','wayformer_model_config.json','pairs.json','plan.json','CONSUMER_BINDINGS.json')}
    plan={'schema':'cl52-real-forward-input-comparison-v1','server_execution_approved':False,'production_authorized':False,
        'python_version':'3.10.22','python_realpath':read['interpreter']['realpath'],
        'torch_version':'2.11.0+cu128','lightning_version':'2.6.6',
        'sys_path_roots':[oldplan['unitraj_root'],read['interpreter']['purelib'],
            '/mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive','/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet'],
        'inputs':inputs,'model_template_sources':template_sources,
        'conditions':{'accelerator':'cpu','devices':1,'precision':'32-true','datamodule':None,'batch_size':1,
            'scientific_worker_processes':1,'native_chunk_workers':1,'internal_threads':1,'dataloader_num_workers':0,
            'dataloader_worker_explanation':'single current scientific worker; zero additional loader subprocesses',
            'checkpoint':None,'optimizer':False,'forward_body':False,'train_or_predict_loop':False},
        'expected':{'scene_pairs':151,'target_pairs':{'autobot':1463,'wayformer':1463},'total_target_pairs':2926},
        'endpoint':'native BaseModel.predict calls model.forward; instance adapter captures its argument and raises before body',
        'outcome_scope':'only fixed CPU32/B1/no-DM input route; not future training or predictions',
        'prohibited':['GPU','AMP','DDP','checkpoint','forward body','prediction','training','metrics','external logger',
                      'production ledger','persistent HDF5','automatic retry','validation-to-real chaining']}
    dump(ROOT/'comparison/COMPARISON_PLAN.json',plan)


def freeze():
    names=['contract.py','protocol.py','linux_kernel.py','cases.py','v0_basis.py','remote.py','prepare_stdin.py',
           'validation_entry.py','real_comparison_entry.py','launch_once.py','TRANSPORT_ASCII.json','REQUEST.md',
           'CALL_GRAPH.json','build_candidate.py','tests_real.py','tests_local.py','tests_revision.py','tests_launch.py',
           'local_verify.py','tests_null_leaf.py','tests_evidence.py','finalize_revision.py']
    from prepare_stdin import SCIENCE
    names+=['comparison/'+n for n in SCIENCE]
    names+=['fixtures/'+p.name for p in sorted((ROOT/'fixtures').iterdir()) if p.is_file()]
    dump(ROOT/'FILES.json',{'schema':'local-unified-comparison-candidate-v1','files':{n:sha(ROOT/n) for n in names}})
    from contract import CASES
    for mode,entry,cases in [('validation','validation_v1_v8',list(CASES)),('real','real_comparison',['REAL'])]:
        dump(ROOT/('APPROVAL_PENDING_'+mode.upper()+'.json'),{'approved':False,'server_execution_approved':False,
            'production_authorized':False,'entry':entry,'cases':cases,'manifest_sha256':sha(ROOT/'FILES.json'),
            'comparison_plan_sha256':sha(ROOT/'comparison/COMPARISON_PLAN.json'),'approval_basis':None})
    sources={p.relative_to(OLD).as_posix():sha(p) for p in OLD.rglob('*') if p.is_file()}
    dump(ROOT/'ORIGINALS_UNCHANGED.json',{'root':str(OLD),'files':sources})
    diff=[]
    for n in names:
        before=(OLD/n).read_text(encoding='utf-8').splitlines(True) if (OLD/n).is_file() else []
        after=(ROOT/n).read_text(encoding='utf-8').splitlines(True)
        if before!=after:diff.extend(difflib.unified_diff(before,after,fromfile='real_candidate_v0_2/'+n,tofile='real_candidate_v0_3/'+n))
    (ROOT/'FINAL.diff').write_text(''.join(diff),encoding='utf-8')
    print(json.dumps({'manifest_sha256':sha(ROOT/'FILES.json'),'plan_sha256':sha(ROOT/'comparison/COMPARISON_PLAN.json'),
        'files':len(names),'server_executed':False}))


if __name__=='__main__':
    if sys.argv[1:] == ['--assemble']:assemble()
    elif sys.argv[1:] == ['--freeze']:freeze()
    else:raise SystemExit('explicit --assemble or --freeze only; local generated artifacts')
