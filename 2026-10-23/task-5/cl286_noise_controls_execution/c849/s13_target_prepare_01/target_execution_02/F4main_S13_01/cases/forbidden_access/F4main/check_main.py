"""Check F4main evidence against pinned source and the synthetic package's own identities."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path

TRUTH = 'b1895272994c4111a41b0505afc02916720c05e9b935a0ce6533245698922611'
RUNTIME = '92c43a51b62b508460823b2134fc10d0065d65eb12fe991e07c49e3e0c9ad37d'
def sha(p):
    return sha256(p.read_bytes()).hexdigest()

def eq(label, observed, expected):
    print(json.dumps(dict(check=label, observed=observed, expected=expected)),flush=True)
    if observed!=expected:
        raise ValueError(label)

def verify_prepared(root,prepared):
    src=root/'amendment04'
    full=prepared['members']
    for filename,expected in [('cl286_truth.py',TRUTH),('cl286_runtime.py',RUNTIME),
                              ('manifest.json',sha(src/'manifest.json'))]:
        key='amendment04/'+filename
        eq('prepared member '+filename,key in full,True)
        eq('prepared digest '+filename,full[key],expected)
        eq('file digest '+filename,sha(src/filename),expected)
    eq('manifest pin truth',json.loads((src/'manifest.json').read_bytes())['cl286_truth.py'],TRUTH)
    eq('manifest pin runtime',json.loads((src/'manifest.json').read_bytes())['cl286_runtime.py'],RUNTIME)

def verify(root,record):
    root=Path(root).resolve()
    src=root/'amendment04'
    truth=src/'cl286_truth.py'
    runtime=src/'cl286_runtime.py'
    witness=root/'main_witness'
    child=record['child']
    eq('child main path',child['main_path'],str(truth))
    eq('child record file',json.loads((witness/'child_auth.json').read_bytes()),child)
    eq('parent main path',record['parent_main'],str(truth))
    eq('parent main name',record['parent_name'],'__main__')
    eq('parent native file',record['parent_truth_sha'],TRUTH)
    eq('native file on disk',sha(truth),TRUTH)
    eq('child native file',child['truth_sha'],TRUTH)
    eq('loaded authentication source',child['auth_source'],str(runtime))
    eq('loaded authentication source bytes',child['runtime_sha'],RUNTIME)
    eq('authentication source on disk',sha(runtime),RUNTIME)
    eq('child module alias',child['module'],'__mp_main__')
    eq('named import absent',child['named_truth_import'],False)
    eq('start method',record['spawn_context'],'spawn')
    eq('child native frame',child['native_function'],'run_role')
    eq('role',child['role'],'A1')
    eq('child pid',child['pid'],record['spawn_pid'])
    eq('child ppid',child['parent_pid'],record['parent_pid'])
    eq('distinct processes',child['pid']!=child['parent_pid'],True)
    eq('child exit',record['child_rc'],0)
    eq('auth returns',child['auth_returns'],1)
    eq('access object',child['access_object'],None)
    manifest=src/'manifest.json'
    members=json.loads(manifest.read_bytes())
    prepared=json.loads((root/'PREPARED.json').read_bytes())
    verify_prepared(root,prepared)
    eq('prepared fixture identity',sha(root/'PREPARED.json'),child['prepared_sha'])
    eq('loaded manifest',child['manifest_sha'],sha(manifest))
    eq('manifest truth',members['cl286_truth.py'],TRUTH)
    eq('manifest runtime',members['cl286_runtime.py'],RUNTIME)
    eq('freeze pin',child['freeze_sha'],prepared['freeze_sha256'])
    eq('bindings pin',child['binding_sha'],prepared['bindings_sha256'])
    freeze=(root/'CODE_FREEZE_CL286_AMENDMENT_04.md').read_text(encoding='utf-8')
    marker='\n' + chr(96)*3 + 'json\n'
    identity=json.loads(freeze.split(marker)[1].split('\n'+chr(96)*3)[0])
    eq('accepted package',child['package_sha'],identity['package_sha256'])
    eq('package bytes',child['package_sha'],sha(root/'amendment04_deploy.tar'))
    eq('freeze manifest',child['manifest_sha'],identity['manifest_sha256'])
    forbidden=('.draft.json','.opened.json','.actual.json','.interrupted.json','.h5','.hdf5')
    records=witness/('CL822_SCOPE_%s.jsonl'%child['pid'])
    events=[json.loads(row) for row in records.read_text(encoding='utf-8').splitlines()]
    eq('scope recorded candidate authentication',any(Path(name)==manifest for name,flags in events),True)
    eq('no child marker or label access',[name for name,flags in events if name.lower().endswith(forbidden)],[])
    eq('retained role markers',[p.name for p in witness.iterdir() if p.name.lower().endswith(forbidden)],[])

def negative(root,record):
    wrong=deepcopy(record)
    wrong['child']['main_path']=str(Path(root)/'alternate'/'cl286_truth.py')
    try:
        verify(root,wrong)
    except ValueError as exc:
        eq('single-field identity control rejected',str(exc),'child main path')
    else:
        raise AssertionError('single-field identity control accepted')
