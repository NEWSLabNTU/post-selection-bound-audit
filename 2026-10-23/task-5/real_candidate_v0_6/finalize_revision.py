"""Mechanical local handoff after recorded tests. No server or science action."""
import hashlib
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(name,obj):
    (ROOT/name).write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='ascii')

def main():
    folder=sys.argv[1]
    suite=json.loads((ROOT/folder/'RESULT.json').read_text())
    manifest=json.loads((ROOT/'FILES.json').read_text())
    actual={name:sha(ROOT/name) for name in manifest['files']}
    if actual!=manifest['files']:raise RuntimeError('final file binding changed')
    if any(suite['before_sha256'].get(n)!=digest or suite['after_sha256'].get(n)!=digest for n,digest in actual.items()):
        raise RuntimeError('suite did not cover final same files')
    old=json.loads((ROOT/'ORIGINALS_UNCHANGED.json').read_text());oldroot=Path(old['root'])
    differences=[n for n,digest in old['files'].items() if not (oldroot/n).is_file() or sha(oldroot/n)!=digest]
    dump('ORIGINALS_POSTCHECK.json',{'root':str(oldroot),'files_checked':len(old['files']),
         'changed':differences,'unchanged':not differences})
    if differences:raise RuntimeError('original changed')
    scientific={p.name:{'old_sha256':sha(p),'new_sha256':sha(ROOT/'comparison'/p.name)}
                for p in (oldroot/'comparison').iterdir() if p.is_file()}
    if any(r['old_sha256']!=r['new_sha256'] for r in scientific.values()):raise RuntimeError('scientific contract changed')
    dump('SCIENTIFIC_INPUTS_UNCHANGED.json',scientific)
    rows=[]
    for line in (ROOT/folder/'stdout.txt').read_text(encoding='utf-8').splitlines():
        try:r=json.loads(line)
        except ValueError:continue
        if 'test' in r:rows.append(r)
    dump('KEY_RAW_RESULTS.json',rows)
    dump('UNTESTED.json',{'Linux_V1_V8':False,'SDK_import_or_real_scene':False,'real_comparison':False,'SSH':False,
        'remaining':['new relay under real Linux resource exhaustion or real OOM/SIGKILL',
                     'actual first cause of v0_2 V5 failure remains unknown',
                     'future scientific import/processing in same boundary untested'],
        'limits':['diagnostics require remaining memory and draining stdout; impossible delivery is still failed/unknown',
                  'native child and namespace tests inject kernel/Popen boundaries; actual local Python pipe tests only',
                  'normal files are unchanged; failure diagnostic finals never satisfy native/scientific acceptance']})
    attempts=[]
    for p in sorted(ROOT.glob('local_evidence_*/RESULT.json')):
        r=json.loads(p.read_text());attempts.append({'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p),
            **{k:r[k] for k in ('tests','failures','errors','exit_code','unchanged')}})
    dump('HANDOFF.json',{'status':'LOCAL_FAILURE_EVIDENCE_REVISION_DELIVERED','server_execution_approved':False,
        'production_authorized':False,'manifest_sha256':sha(ROOT/'FILES.json'),
        'plan_sha256':sha(ROOT/'comparison/COMPARISON_PLAN.json'),
        'pending':{m:sha(ROOT/('APPROVAL_PENDING_'+m+'.json')) for m in ('VALIDATION','REAL')},
        'final_suite':{'path':folder+'/RESULT.json','sha256':sha(ROOT/folder/'RESULT.json'),
           **{k:suite[k] for k in ('tests','failures','errors','exit_code','unchanged')},'same_final_manifest':True},
        'all_local_attempts':attempts,'originals_unchanged':not differences,'source_files':actual,
        'scientific_files_unchanged':True,'stimuli_file_unchanged':sha(oldroot/'cases.py')==sha(ROOT/'cases.py'),
        'no_USER_approval_files':not bool(list(ROOT.glob('USER_*_APPROVAL*'))),
        'remaining':'fresh explicit approval and native execution remain outside this local task'})
    dump('DELIVERY_FILES.json',{'files':{p.relative_to(ROOT).as_posix():sha(p) for p in sorted(ROOT.rglob('*'))
                                      if p.is_file() and p.name!='DELIVERY_FILES.json'}})
    print(json.dumps({'manifest_sha256':sha(ROOT/'FILES.json'),'handoff_sha256':sha(ROOT/'HANDOFF.json'),
        'delivery_sha256':sha(ROOT/'DELIVERY_FILES.json'),'tests':suite['tests'],'exit_code':suite['exit_code']}))

if __name__=='__main__':main()
