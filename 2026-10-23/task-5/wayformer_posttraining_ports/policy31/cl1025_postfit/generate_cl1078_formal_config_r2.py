"""CL1078 formal CONFIG preparation. No label-directory reads."""
import base64,copy,json,math,os,sys
from pathlib import Path
import numpy as np
import d2_b_entry as E
import d2_compare as CMP

FIT_PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
FIT_AUTH_SHA='2f26a79acbf53f5ec4fb496ca5a62cee3a43fa0451214d841a264736a2260c28'
FIT_HEADER_SHA='d6aaa008ed94494d199f7976a18825b2986e6590b538aac9b34567c21efa5568'
RUNTIME_SHA='cc34e4ca16b3ea9b755c0e984a3ebef39e549cbb876c2f433d938adf18ebef49'

def points(doc):
    p=CMP.reference_points(doc)
    if len(p)!=16 or not all(math.isfinite(x) for x in p.values()):
        raise ValueError('expected 16 finite reference points')
    return p

def generate(out):
    assert not os.environ.get('CUDA_VISIBLE_DEVICES') and 'CL162_REAL_LABEL_UNLOCK' not in os.environ
    out=Path(out).resolve()
    assert out.parent==E.BASE and not out.exists()
    h=FIT_HEADER_SHA  # Extracted on PC from SHA-verified CL1019 authority; no authority or unlock copied.
    assert len(h)==64 and all(k in '0123456789abcdef' for k in h)
    own=E.FORMAL/'fits'/'own_base'
    ref=own/'report_P7.json'
    doc=json.loads(ref.read_bytes())
    p=points(doc)
    print('CL1078_F2_REFERENCE count=%d finite=%d'%(len(p),sum(map(math.isfinite,p.values()))),flush=True)
    q=copy.deepcopy(doc)
    t,pol,_,key=CMP.THETA[0]
    del q['policies'][pol]['per_system'][CMP.SYS_S[0]][key]['value']
    try:points(q)
    except KeyError: print('CL1078_F2_NEGATIVE_MISSING reject before label',flush=True)
    else:raise AssertionError('missing reference value accepted')
    m=E.FEATURES/'MANIFEST.json'
    E.checked(m,E.FEATURE_SHA,'feature manifest')
    cfg=json.loads((own/'CONFIG.json').read_bytes())
    obs=(sys.version,np.__version__,E.digest(m))
    exp=(cfg['platform']['python'],cfg['platform']['numpy'],cfg['features_manifest_sha256'])
    exe_ok=Path(sys.executable).resolve()==Path(FIT_PY).resolve()
    print('CL1078_F3',json.dumps(dict(fit_python=exp[0],d2_python=obs[0],fit_numpy=exp[1],d2_numpy=obs[1],
          fit_features=exp[2],d2_features=obs[2],fit_launcher_executable=FIT_PY,d2_executable=sys.executable,
          executable_equal=exe_ok,config_records_version_not_executable=True),sort_keys=True),flush=True)
    if obs!=exp or not exe_ok: raise ValueError('fit environment or feature mismatch')
    delta=E.BASE/'DELTA_WF.json'
    E.checked(delta,E.DELTA_SHA,'delta lock')
    paths={'reference':ref,'stat_inference':E.RUNTIME/'inputs/stat_inference.py',
           'delta_lock':delta,'features/MANIFEST.json':m}
    paths.update({k:own/k for k in E.KEYS[5:]})
    files={k:E.digest(v) for k,v in paths.items()}
    files['label/HEADER.json']=h
    assert len(paths)==16 and set(files)==set(E.KEYS) and len(files)==17
    mf=E.RUNTIME/'RUNTIME_SHA256.txt'
    E.checked(mf,RUNTIME_SHA,'runtime manifest')
    inventory={n:h for h,n in (ln.split('  ',1) for ln in mf.read_text(encoding='utf8').splitlines())}
    code={n:h for n,h in inventory.items() if n.endswith('.py') and
          (n.startswith(('policy31/','wfledger/')) or n=='score_store.py')}
    actual={p.relative_to(E.RUNTIME).as_posix():p for k in ('policy31','wfledger')
            for p in (E.RUNTIME/k).rglob('*.py') if p.is_file()}
    if (E.RUNTIME/'score_store.py').is_file():actual['score_store.py']=E.RUNTIME/'score_store.py'
    if set(code)!=set(actual):raise ValueError('runtime inventory mismatch')
    for rel,path in actual.items(): E.checked(E.within(path,E.RUNTIME,'runtime'),code[rel],rel)
    data=dict(mode='formal',files=files,code=code)
    with out.open('xb') as f:f.write((json.dumps(data,indent=2,sort_keys=True)+'\n').encode())
    print('CL1078_F1_CONFIG',out,E.digest(out),'computed=16 total_keys=17',flush=True)
    print('CL1078_CONFIG_BASE64',base64.b64encode(out.read_bytes()).decode(),flush=True)

if __name__=='__main__':generate(*sys.argv[1:])

