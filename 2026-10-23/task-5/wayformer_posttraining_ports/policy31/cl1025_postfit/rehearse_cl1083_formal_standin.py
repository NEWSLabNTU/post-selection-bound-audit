"""Exercise unchanged D2 formal setup and reader on a strictly synthetic stand-in."""
import copy,hashlib,io,json,os,shutil,sys
from pathlib import Path
import numpy as np
import d2_b_entry as E
import d2_dayseries_b as P

real_formal=E.FORMAL
real_labels=real_formal/'labels'
top=E.OUT
orig_roots=(E.RUNTIME,E.FEATURES,real_formal)
isolated=False
arrays=('D','Gdel','JS0','switch')
sha=lambda b:hashlib.sha256(b).hexdigest()
opens=[]
def forbid_truth(event,args):
    if event not in ('open','os.listdir','os.scandir') or not args or not isinstance(args[0],(str,bytes,os.PathLike)):return
    path=Path(os.fsdecode(args[0])).resolve()
    if path.is_relative_to(real_labels):raise PermissionError('production label path forbidden in CL1083')
    if isolated and any(path.is_relative_to(r) for r in orig_roots):raise PermissionError('production root fallback forbidden in CL1083')
    if 'labels' in path.parts and path.parent.name=='labels' and path.name in {n+'.npy' for n in arrays}:opens.append(str(path))
sys.addaudithook(forbid_truth)

def put(p,x):
    with p.open('x',encoding='utf8') as f:json.dump(x,f,sort_keys=True)
    return E.digest(p)

def save_slice(v):
    b=io.BytesIO()
    np.save(b,np.ascontiguousarray(v),allow_pickle=False)
    return sha(b.getvalue())

def prepare(heavy,standin):
    assert heavy.parent==top and standin.parent==top and standin.name.startswith('standin')
    standin.mkdir()
    (standin/'SYNTHETIC_ONLY.txt').write_text('All numeric labels are synthetic heavy draws. Nothing comes from any real label ledger. Real format is exercised for this rehearsal only.\n',encoding='utf8')
    runtime=standin/'runtime'; features=standin/'features'
    runtime.mkdir(); features.mkdir()
    rm=E.RUNTIME/'RUNTIME_SHA256.txt'
    E.checked(rm,'cc34e4ca16b3ea9b755c0e984a3ebef39e549cbb876c2f433d938adf18ebef49','runtime manifest')
    rrows=[(name,h) for h,name in (l.split('  ',1) for l in rm.read_text(encoding='utf8').splitlines())]
    fm=E.FEATURES/'MANIFEST.json'
    E.checked(fm,E.FEATURE_SHA,'feature manifest')
    frows=[(name,v['sha256']) for name,v in json.loads(fm.read_bytes()).items()]
    for src,out,rows,manifest in [(E.RUNTIME,runtime,rrows,rm),(E.FEATURES,features,frows,fm)]:
        for name,digest in rows:
            a=E.within(src/name,src,'stand-in copy source')
            z=E.within(out/name,out,'stand-in copy sink')
            if name.startswith('inputs_fit/') or 'labels' in Path(name).parts or 'unlock' in Path(name).name.lower() or 'authority' in Path(name).name.lower():
                raise PermissionError('unauthorized bound payload: '+name)
            E.checked(a,digest,name)
            z.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(a,z)
            E.checked(z,digest,name)
        shutil.copyfile(manifest,out/manifest.name)
    print('CL1083_F6_COPY_VERIFIED runtime_files=%d feature_files=%d'%(len(rrows),len(frows)),flush=True)
    own=standin/'fits'/'own_base'
    own.mkdir(parents=True)
    for dir in ('actions','selection'):(own/dir).mkdir()
    for key in E.KEYS[5:]:shutil.copyfile(real_formal/'fits/own_base'/key,own/key)
    shutil.copyfile(heavy/'reference.json',own/'report_P7.json')
    delta=standin/'DELTA_WF.json'
    shutil.copyfile(E.BASE/'DELTA_WF.json',delta);E.checked(delta,E.DELTA_SHA,'delta')
    labels=standin/'labels'
    labels.mkdir()
    source=heavy/'synth_table'
    header=json.loads((source/'HEADER.json').read_bytes())
    assert header['synthetic'] is True and 'real_marker' not in header
    header.pop('synthetic_marker')
    header.update(synthetic=False,real_marker='CL173-REAL-DEV-LABELS-FROM-SCORING-OUTPUTS',slices=[])
    for j,seed in enumerate(E.SEEDS):
        header['slices'].append(dict(system=seed,header_sha256=sha(f'SYNTHETIC CL1078 slice {seed}'.encode()),
              arrays={},sources={k:{'sha256':sha(f'SYNTHETIC provenance {seed} {k}'.encode())} for k in ('actions_csv','windows_csv','store')}))
    for n in arrays:
        dst=labels/(n+'.npy')
        shutil.copyfile(source/(n+'.npy'),dst)
        arr=np.load(dst,mmap_mode='r',allow_pickle=False)
        for j,s in enumerate(header['slices']):s['arrays'][n]=save_slice(arr[j])
        del arr
    h=put(labels/'HEADER.json',header)
    binds=json.loads((heavy/'config.json').read_bytes())
    paths={'reference':own/'report_P7.json','stat_inference':runtime/'inputs/stat_inference.py','delta_lock':delta,
           'features/MANIFEST.json':features/'MANIFEST.json','label/HEADER.json':labels/'HEADER.json'}
    paths.update({k:own/k for k in E.KEYS[5:]})
    doc=dict(mode='formal',files={k:E.digest(v) for k,v in paths.items()},code=binds['code'])
    assert set(doc['files'])==set(E.KEYS)
    return own,labels,delta,doc,h,[x['header_sha256'] for x in header['slices']]

def one(name,stage,own,lab,delta,doc,h,slices):
    a=stage/name
    a.mkdir()
    q=copy.deepcopy(doc)
    if name=='action_digest':q['files'][E.KEYS[5]]='0'*64
    config=a/'config.json'; confsha=put(config,q)
    unlock=a/'unlock.json'; u=put(unlock,dict(format='cl162-real-label-unlock-v1',accept_real_labels=True,
             label_header_sha256=('0'*64 if name=='wrong_table' else h),slice_header_sha256=([slices[1],slices[0],slices[2]] if name=='slice_order' else slices)))
    snap=a/'snapshot.txt'; record=b'CL1078 SYNTHETIC reservation only\n'; snap.write_bytes(record)
    auth=a/'authority.json'
    ah=put(auth,dict(approved=True,stage='wayformer_d2_b',config_sha256=confsha,label_header_sha256=h,
         access_snapshot_sha256=sha(record),unlock_sha256=u,reservation=dict(byte_offset=int(name=='reservation'),
         byte_count=len(record),record_sha256=sha(record))))
    if name=='authority_digest':ah='0'*64
    args=['--mode','formal','--code',str(E.RUNTIME),'--features',str(E.FEATURES),'--labels',str(lab),
          '--config',str(config),'--config-sha',confsha,'--authority',str(auth),'--authority-sha',ah,
          '--access-snapshot',str(snap),'--unlock',str(unlock),'--delta-lock',str(delta),
          '--actions-dir',str(own/'actions'),'--selection-dir',str(own/'selection'),'--reference',str(own/'report_P7.json'),
          '--stat-inference',str(E.RUNTIME/'inputs/stat_inference.py'),'--out',str(a/'day')]
    expect={'action_digest':'actions/P_del_s20261006.csv: SHA mismatch','authority_digest':'authority: SHA mismatch',
            'wrong_table':'explicit unlock names another table','reservation':'pre-open reservation differs',
            'env_unlock':'CL162_REAL_LABEL_UNLOCK is set; explicit unlock only',
            'slice_order':'explicit unlock slice binding mismatch'}
    opens.clear()
    if name=='env_unlock':os.environ['CL162_REAL_LABEL_UNLOCK']='synthetic-fixture'
    try:
        try:rc=P.main(args)
        except (PermissionError,ValueError) as e:
            if name not in expect or expect[name] not in str(e) or opens:raise
            print('CL1078_F6_REFUSED',name,'array_open_count=0',str(e),flush=True)
        else:
            if name!='positive' or rc!=0:raise AssertionError(f'wrong stand-in outcome {name}: {rc}')
            unique={Path(p).name for p in opens}
            if unique!={n+'.npy' for n in arrays}:raise AssertionError('positive did not open four stand-in arrays')
            print('CL1078_F6_POSITIVE',name,'rc=0 distinct_synthetic_arrays=4',flush=True)
    finally:
        if name=='env_unlock':os.environ.pop('CL162_REAL_LABEL_UNLOCK',None)

def main(heavy,st):
    global isolated
    assert not os.environ.get('CUDA_VISIBLE_DEVICES') and 'CL162_REAL_LABEL_UNLOCK' not in os.environ
    heavy,st=Path(heavy).resolve(),Path(st).resolve()
    own,lab,delta,doc,h,slices=prepare(heavy,st)
    E.HOME=st
    E.RUNTIME=st/'runtime'
    E.FORMAL=st
    E.OUT=st
    E.FEATURES=st/'features'
    isolated=True
    print('CL1083_F6_ROOTS',json.dumps({k:str(getattr(E,k)) for k in ('HOME','RUNTIME','FORMAL','OUT','FEATURES')},sort_keys=True),flush=True)
    for name in ('action_digest','authority_digest','wrong_table','reservation','env_unlock','slice_order','positive'):
        one(name,st,own,lab,delta,doc,h,slices)

if __name__=='__main__':main(*sys.argv[1:])

