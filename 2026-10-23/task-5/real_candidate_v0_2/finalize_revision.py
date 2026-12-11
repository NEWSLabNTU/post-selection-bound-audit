"""Mechanical local delivery indexing after the recorded regression; no execution."""
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(name,obj):
    (ROOT/name).write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='ascii')

def main():
    suite=json.loads((ROOT/'local_evidence_02/RESULT.json').read_text())
    manifest=json.loads((ROOT/'FILES.json').read_text())
    actual={name:sha(ROOT/name) for name in manifest['files']}
    if actual!=manifest['files']:raise RuntimeError('final file binding changed')
    if any(suite['before_sha256'].get(n)!=digest or suite['after_sha256'].get(n)!=digest for n,digest in actual.items()):
        raise RuntimeError('suite did not cover final same files')
    old=json.loads((ROOT/'ORIGINALS_UNCHANGED.json').read_text())
    oldroot=Path(old['root'])
    differences=[n for n,digest in old['files'].items() if not (oldroot/n).is_file() or sha(oldroot/n)!=digest]
    dump('ORIGINALS_POSTCHECK.json',{'root':str(oldroot),'files_checked':len(old['files']),
         'changed':differences,'unchanged':not differences})
    if differences:raise RuntimeError('original changed')
    immutable=['exact_inputs.py','pairs.json','autobot_read_config.json','wayformer_read_config.json',
               'autobot_model_config.json','wayformer_model_config.json','COMPARISON_PLAN.json',
               'native_memory.py','single_directory.py','forward_capture.py']
    frozen={n:{'old_sha256':sha(oldroot/'comparison'/n),'new_sha256':sha(ROOT/'comparison'/n)} for n in immutable}
    if any(r['old_sha256']!=r['new_sha256'] for r in frozen.values()):raise RuntimeError('scientific contract changed')
    dump('SCIENTIFIC_INPUTS_UNCHANGED.json',frozen)
    rows=[]
    for line in (ROOT/'local_evidence_02/stdout.txt').read_text(encoding='utf-8').splitlines():
        try:r=json.loads(line)
        except ValueError:continue
        if r.get('test') in ('ACTUAL_FINAL_MAIN_REAL_PUBLIC_KEYGEN_ONLY','ACTUAL_LOOP_SYNTHETIC_INTERFACES',
                             'real_transport_short_frame','ACTUAL_BOUNDED_ERROR_RECORD','EXEC_PROGRAM_ERROR',
                             'ACTUAL_SCIENCE_LOOP_IMPORT_FAILURE'):
            rows.append(r)
    dump('KEY_RAW_RESULTS.json',rows)
    dump('UNTESTED.json',{'native_Linux_null_identity_or_Landlock':False,'Linux_V1_V8':False,
        'SDK_import_or_real_scene':False,'real_comparison':False,'SSH':False,
        'known_cause':'DEVNULL O_RDWR conflict is source-supported; old failed run lacks a confirming traceback',
        'boundary':'Windows standard-library tests and explicit Linux/SDK mocks only; no server acceptance'})
    dump('HANDOFF.json',{'status':'LOCAL_REVISION_DELIVERED','server_execution_approved':False,
        'production_authorized':False,'manifest_sha256':sha(ROOT/'FILES.json'),
        'plan_sha256':sha(ROOT/'comparison/COMPARISON_PLAN.json'),
        'pending':{m:sha(ROOT/('APPROVAL_PENDING_'+m+'.json')) for m in ('VALIDATION','REAL')},
        'final_suite':{'path':'local_evidence_02/RESULT.json','sha256':sha(ROOT/'local_evidence_02/RESULT.json'),
           'tests':suite['tests'],'failures':suite['failures'],'errors':suite['errors'],'exit_code':suite['exit_code'],
           'unchanged_before_after':suite['unchanged'],'same_final_manifest':True},
        'first_suite':{'path':'local_evidence_01/RESULT.json','tests':120,'failures':0,'errors':1,
          'cause':'old textual cleanup-order assertion did not recognize stage_call; only that test updated before suite02',
          'runtime_implementation_changed_between_suites':False},
        'originals_unchanged':not differences,'source_files':actual,
        'no_USER_approval_files':not bool(list(ROOT.glob('USER_*_APPROVAL*'))),
        'remaining':'fresh explicit approval and native execution are outside this local task'})
    files={p.relative_to(ROOT).as_posix():sha(p) for p in sorted(ROOT.rglob('*'))
           if p.is_file() and p.name!='DELIVERY_FILES.json'}
    dump('DELIVERY_FILES.json',{'files':files})
    print(json.dumps({'manifest_sha256':sha(ROOT/'FILES.json'),'handoff_sha256':sha(ROOT/'HANDOFF.json'),
        'delivery_sha256':sha(ROOT/'DELIVERY_FILES.json'),'tests':suite['tests'],'exit_code':suite['exit_code']}))

if __name__=='__main__':main()
