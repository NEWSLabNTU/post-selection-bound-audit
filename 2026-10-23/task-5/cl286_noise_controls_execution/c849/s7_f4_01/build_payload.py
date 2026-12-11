"""Assemble the S7 small synthetic bundle locally from named inputs, never opening remote targets."""
import base64
import difflib
import hashlib
import json
from pathlib import Path

S7=Path(__file__).resolve().parent
C849=S7.parent
TASK=C849.parent
T5=TASK.parent
S6=C849/'s6_f4_01'
LEGACY=TASK/'c827_go/p14_small_payload_cl562'
DEST=S7/'payload'
CASES=['F4a','F4b','F4c','F4d','F4e','F4old','F4main']
REMOTE='/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01'
S7_SHA='5bd475a3c35c20d20ad22df480ff0eb3e00b95c6740ae6a8bdeb0f3bd1add79e'
S6_SHA='a72395239ae99e005828791d0f9f717094c6ba92473735be183a70862d1e8111'
def read_json(path):
    return json.loads(path.read_bytes())
def dump(value):
    return (json.dumps(value,indent=2,ensure_ascii=True,sort_keys=True)+'\n').encode()
def sha(data):
    return hashlib.sha256(data).hexdigest()
def new(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('xb') as f:f.write(data)

def assemble():
    if DEST.exists() or (S7/'p14_upload_small_cl562.py').exists():
        raise FileExistsError('S7 fresh bundle or uploader is occupied')
    assets={}
    origins={}
    deps={}
    def add(name,data,origin):
        if name in assets:raise ValueError('duplicate member: '+name)
        assets[name]=data
        origins[name]=str(origin)
    def add_file(name,path,expected=None):
        if path.resolve()!=path or not path.is_file():raise ValueError('missing or redirected source: '+str(path))
        data=path.read_bytes()
        if expected is not None and sha(data)!=expected: raise ValueError('source digest differs: '+str(path))
        add(name,data,path)
        return sha(data)

    # Read the old configuration as a source template only. Never dereference its absolute keys.
    original=read_json(LEGACY/'production_config.json')
    plan=read_json(S7/'PLAN.json')
    if (plan['cases']!=CASES or plan['remote_root']!=REMOTE or
            plan['small_reference_root']!='/home/thsxw/cl131/cl286_noise_controls_execution/cl558_p2_01' or 'formal_log' in plan):
        raise ValueError('invalid synthetic plan')
    add_file('PLAN.json',S7/'PLAN.json')
    resource={k:original[k] for k in ('desktop','training_watch','free_bytes','transport')}
    resource['launch']={'python':original['launch']['python']}
    add('RESOURCE_CONFIG.json',dump(resource),'bounded fields of legacy source configuration')
    add('AUTHORITY_BINDINGS.json',dump(dict(ruling_sha256=S7_SHA,governing_sha256=S6_SHA)),'S7/S6 dispatch')
    code=read_json(C849/'s5_regression_01/CANDIDATE_MEMBERS.json')
    selected={}
    for version,key in [('revision11','old_sha256'),('revision12','sha256')]:
        pin={}
        for row in code:
            rel=row['path']
            expected=row[key]
            if not expected or not rel.startswith('amendment04/'):continue
            short=rel[len('amendment04/'):]
            if short in ('config.json','manifest.json'):continue
            path=TASK/('amendment04_'+version+'_candidate')/rel
            pin[short]=add_file(version+'/'+short,path,expected)
        selected[version]=pin
    add('CANDIDATE_EXECUTABLE_MEMBERS.json',dump(selected),'S5 manifest except replaced config and generated manifest')
    # Resolve only these named local source paths; legacy keys select recorded expected digests.
    def dependency(local,rel,legacy_path):
        digest=add_file('source/'+rel,local,original['dependencies'][legacy_path])
        deps[rel]=digest
    path=original['paths']
    modules=('__init__','cache_build','common','invariants','ledger','lw_report','model_adapter','native_rows','predictor_quality','scoring','semantics','speed')
    for module in modules:
        rel='cl131_post_seed2_tools/tools/cl131/'+module+'.py'
        dependency(T5/rel,rel,path['cl131_root']+'/cl131/'+module+'.py')
    for kind,rel,local in [
        ('forward','stageB/code/cl286_forward.py',TASK/'stageB/code/cl286_forward.py'),
        ('desc','cl152_seed2_oracle_descriptives/cl152_desc.py',T5/'cl152_seed2_oracle_descriptives/cl152_desc.py'),
        ('desc_wrap','cl167_seed3_scoring_and_descriptives/cl167_wrap.py',T5/'cl167_seed3_scoring_and_descriptives/cl167_wrap.py'),
        ('stat','cl162_policy_pipeline_code/code/inputs/stat_inference.py',T5/'cl162_policy_pipeline_code/code/inputs/stat_inference.py')]:
        dependency(local,rel,path[kind])
    for kind,rel,local in [
        ('cross_desc','cross/cl152_desc.py',T5/'cl152_seed2_oracle_descriptives/cl152_desc.py'),
        ('cross_stat','cross/stat_inference.py',T5/'cl162_policy_pipeline_code/code/inputs/stat_inference.py')]:
        dependency(local,rel,path[kind])
    for kind,target in [('scorer','cl100_f3_scorer'),('cross_scorer','cross_scorer')]:
        for filename in ('ego_scorer.py','reference_predictors.py'):
            dependency(T5/'cl100_f3_scorer'/filename,target+'/'+filename,path[kind]+'/'+filename)
    add('CODE_DEPS.json',dump(deps),'original 12 cl131, 6 standalone and 4 distinct scorer-file path digests')
    for name in ('p14_common','p14_runtime','p14_roles','p14_writer','p14_prepare_remote','case_archive'):
        filename=name+'.py';add_file(filename,S7/'payload_src'/filename)
    for filename in ('p14_entry.py','fixture_distinct_scorers.py','cl822_scope.py'):
        add_file(filename,LEGACY/filename)
    for filename in ('f4_hooks.py','f4_witness.py','p14_compare.py'):
        add_file(filename,S7/'checker_draft'/filename)
    for filename in ('f4_main_auth.py','f4_main_driver.py','check_main.py'):
        add_file(filename,S7/'main_draft'/filename)
    pins={name:sha(data) for name,data in assets.items()}
    add('PAYLOAD_MANIFEST.json',dump(pins),'actual synthetic member bytes excluding self')
    embedded={name:base64.b64encode(data).decode() for name,data in sorted(assets.items())}
    template=(S7/'payload_src/uploader_template.py').read_text(encoding='utf8')
    sentinel='MEMBERS = None  # injection point for pinned data, only by local builder'
    if template.count(sentinel)!=1:raise ValueError('uploader template marker mismatch')
    uploader=template.replace(sentinel,'MEMBERS = '+json.dumps(embedded,sort_keys=True,separators=(',',':'))).encode()
    DEST.mkdir()
    for name,data in sorted(assets.items()):
        new(DEST/name,data)
    new(S7/'p14_upload_small_cl562.py',uploader)
    new(S7/'records/PAYLOAD_BUILD_ORIGINS.json',dump(dict(origins=origins,member_sha256=pins,uploader_sha256=sha(uploader))))
    diffs=[]
    for path in sorted((S7/'payload_src').glob('*.py')) + [Path(__file__)]:
        prev=S6/'payload_draft'/path.name
        before=prev.read_text(encoding='utf-8').splitlines(keepends=True) if prev.exists() else []
        after=path.read_text(encoding='utf-8').splitlines(keepends=True)
        diffs.extend(difflib.unified_diff(before,after,fromfile=str(prev) if before else '/dev/null',tofile=str(path)))
    new(S7/'records/PAYLOAD_TOOLING_S6_TO_S7.diff',''.join(diffs).encode())
    print(json.dumps(dict(uploaded_members=len(assets),manifest_sha256=sha(assets['PAYLOAD_MANIFEST.json']),uploader_sha256=sha(uploader))))

if __name__=='__main__':
    assemble()
