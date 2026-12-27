"""CL1025 §4 checks limited to B-2 to B-5, then one full no-label run per seed."""
import json, pathlib, subprocess, sys, time
P=pathlib.Path
root=P(__file__).resolve().parent
sys.path.insert(0,str(root))
sys.path.insert(0,str(root/'tests'))
import standin_data as S
import numpy as np
sys.path.insert(0,str(root/'frozen/cl259'))
from cl449 import codefiles, inputs, worker
from cl162 import core as PC, features_v1 as FV
from wfledger import history as HC, ledger as LG

S6=20261006
HASHES={
6: ('147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b','0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95','aee1b31ce302ddc9c10437ce6e2028226b23d8bddcd9ef9f66db9e3504f3056f'),
7: ('cb7754bba1cf8f3278c03325d96041d6cd7d06951864b46f24a773e73dee75f2','e1ff1f4510f132a03680f6be09d0fa871a5b8409fe65965e43e478497bf14a59','1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f'),
8: ('1be7a84deff43cd1240aff553b448d025aaf30ebd476bee349a81a07233fa6ba','23f2999d931aea3be7bf47bd66779e51d908a7cc11ec2df4e437e9023b04a798','112099a1fc6f7e1a8368616cf1ea99ed418860bde45c550aedfb959f941f33d5'),
}
CACHE_SHA='7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'
FEATURE_SHA='47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267'
FOLD_SHA='7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf'
FOLDS=[[10,47,940,466],[9,34,680,454],[9,27,540,378],[7,23,455,385],[5,15,300,232]]

def check(tag, observed, expected):
    print(tag,'observed=',observed,'expected=',expected,flush=True)
    if observed!=expected:
        raise RuntimeError(tag)

def refuses(tag, exc, operation):
    try:
        operation()
    except exc as e:
        check(tag,type(e).__name__,exc.__name__)
    else:
        raise RuntimeError(tag+' unexpectedly accepted')

def run(b, wd, tag, expected):
    wd.mkdir()
    p=wd/'binding.json'
    S.write_json(p,b)
    return launch_bound(p,wd,tag,b,expected)

def launch_bound(p, wd, tag, b, expected):
    check(tag+' launcher',subprocess.check_output(['bash',str(root/'launch/blindfit_launch.sh'),str(root),str(p),str(wd),tag,str(b['system'])], text=True).strip(),'launched '+tag)
    receipt=wd/'public'/tag/'RECEIPT.json'
    timer=wd/(tag+'.time')
    until=time.monotonic()+b['max_runtime_s']+120
    while time.monotonic()<until:
        if timer.exists():
            metric=dict(l.split('=',1) for l in timer.read_text().splitlines() if '=' in l and l.split('=',1)[0] in ('WALL_S','MAX_RSS_KIB','EXIT'))
            if len(metric)==3:
                break
        time.sleep(1)
    else:
        raise TimeoutError(tag)
    check(tag+' process exit',int(metric['EXIT']),0 if expected=='SUCCESS' else 2)
    rec=json.loads(receipt.read_bytes())
    check(tag+' status',rec['status'],expected)
    print(tag,'TIMING',metric,'RECEIPT',receipt,flush=True)
    if expected=='SUCCESS':
        d=rec['handoff_sha256']
        check(tag+' handoff SHA shape',len(d),64)
        check(tag+' counts',rec['fold_counts_days_recordings_windows_replaceable'],b['expected_fold_counts'])
        check(tag+' no real truth SHA',rec['h5_sha256'],None)
        print(tag,'HANDOFF_SHA256',d,flush=True)
    return rec

def synthetic(wd, table, runtime):
    fixture=wd/'fixture'
    info=S.make(str(fixture),seed=42,n_days=(10,5),recs=(2,2),wins=(2,3))
    b=S.binding(info,S6,table,runtime,family='A',label_seed=1,delay=2,maxrt=1800,period=1)
    # The exact same binding bytes are used twice, in distinct run roots; the sealed bytes bind that common SHA.
    p=wd/'SYNTH_BIND.json'
    S.write_json(p,b)
    histories={}
    for name in ('synthetic_01','synthetic_02'):
        q=wd/name
        q.mkdir()
        histories[name]=launch_bound(p,q,name,b,'SUCCESS')['handoff_sha256']
    check('B-4 same sealed handoff',histories['synthetic_01'],histories['synthetic_02'])
    bad=json.loads(p.read_bytes())
    bad['inputs']['folds_csv_sha256']='0'*64
    run(bad,wd/'mismatch','mismatch','REFUSED')

    # B-2 isolate semantic rejects instead of rejecting the old bytes solely on their digest.
    orig=P(b['inputs']['ledger_dir'])
    cache=P(b['inputs']['cache_dir'])
    c=json.loads((cache/'INDEX.json').read_bytes())
    target=next(x for x in c['windows'] if x['candidate_ids'])
    target['candidate_ids'][0]='cross-pair-not-in-ledger'
    alt=wd/'candidate_mismatch'
    alt.mkdir()
    asha=S.write_json(alt/'INDEX.json',c)
    h=json.loads((orig/'HEADER.json').read_bytes()); h['cache_sha256']=asha
    ix=json.loads((orig/'INDEX.json').read_bytes())
    ld=wd/'candidate_fixture_ledger'; ld.mkdir()
    for row in ix['windows']:
        n=row['window_id']+'.npz'
        (ld/n).symlink_to(orig/n)
    hs=S.write_json(ld/'HEADER.json',h)
    ix['header_sha256']=hs
    ds=S.write_json(ld/'INDEX.json',ix)
    bc=json.loads(p.read_bytes())
    bc['inputs'].update(cache_dir=str(alt),cache_index_sha256=asha,ledger_dir=str(ld),ledger_header_sha256=hs,ledger_index_sha256=ds)
    refuses('B-2 wrong candidate',inputs.InputRefused,lambda: inputs.LabelFree(PC,FV,LG,HC,bc,S6))
    ld=wd/'mtr_schema'; ld.mkdir()
    h=json.loads((orig/'HEADER.json').read_bytes()); h['schema']='cl829-mtr-index-v1'
    hs=S.write_json(ld/'HEADER.json',h)
    ix['header_sha256']=hs
    ds=S.write_json(ld/'INDEX.json',ix)
    bc=json.loads(p.read_bytes())
    bc['inputs'].update(ledger_dir=str(ld),ledger_header_sha256=hs,ledger_index_sha256=ds)
    refuses('B-2 MTR schema',inputs.InputRefused,lambda: inputs.LabelFree(PC,FV,LG,HC,bc,S6))

    # B-3 on unsorted probabilities with a top tie, distinctive frames and a known six-mode endpoint distribution.
    p6=np.array([.05,.35,.05,.35,.1,.1])
    tr=np.zeros((6,30,2)); tr[:,29,0]=[0,0,0,2,2,2]; tr[:,29,1]=[1,1,1,5,5,5]
    tr[1,9]=[9,19]; tr[1,19]=[29,39]
    expect=list(p6)+[0.,9.,19.,29.,39.,0.,1.,1.,2.]
    check('B-3 15 native columns',inputs.s0_summary(tr,p6).tolist(),expect)
    refuses('B-3 64-query format',inputs.InputRefused,lambda:inputs.s0_summary(np.zeros((64,30,2)),np.full(64,1/64)))

    # B-5 only fictitious paths. Never name a real protected path, even in a refused request.
    absent=wd/'never_created_release.json'
    refuses('B-5 no release',worker.Refuse,lambda:worker.check_release({'labels':{'release_path':str(absent)}},'0'*64,'1'*64,S6))
    bad=json.loads(p.read_bytes()); bad.update(mode='real', labels={'kind':'real'})
    run(bad,wd/'formal_incomplete','formal_incomplete','REFUSED')
    print('B1_TO_B5_COMPLETE',flush=True)

def real_inputs(seed, table, runtime):
    base=P('/home/thsxw')
    work=base/'cl788/wayformer_nuplan_policy31_bind_20261211'
    feat=work/'features'
    ledger=base/('cl812_s%02d_rehearsal_01/ledgers/formal'%seed)
    cache=base/'cl788/full01_20261130_s05/full/cache'
    hs,ix,ck=HASHES[seed]
    check('approved header SHA',inputs.sha256_file(ledger/'HEADER.json'),hs)
    h=json.loads((ledger/'HEADER.json').read_bytes())
    check('approved checkpoint SHA',h['model']['checkpoint_sha256'],ck)
    check('approved feature manifest SHA',inputs.sha256_file(feat/'MANIFEST.json'),FEATURE_SHA)
    man=json.loads((feat/'MANIFEST.json').read_bytes())
    files={k:man[k]['sha256'] for k in inputs.FEATURE_FILES_OPENED[1:]}
    return dict(schema='cl449-blindfit-binding-v1',system=20261000+seed,mode='standin',fixture=None,
                labels=dict(kind='standin',family='A',label_seed=1),code=table,runtime=runtime,
                publish_delay_s=2,publish_period_s=1,max_runtime_s=28800,expected_fold_counts=FOLDS,
                inputs=dict(features_dir=str(feat),features_manifest_sha256=FEATURE_SHA,features_files=files,
                    folds_csv=str(work/'folds.csv'),folds_csv_sha256=FOLD_SHA,split='dev',
                    cache_dir=str(cache),cache_index_sha256=CACHE_SHA,
                    eval_window_list=str(feat/'eval_windows.csv'),eval_window_list_sha256=files['eval_windows.csv'],
                    ledger_dir=str(ledger),ledger_header_sha256=hs,ledger_index_sha256=ix,ledger_batch_size=128,
                    ledger_model=h['model'],run_id='formal-s202610%02d-v1'%seed,checkpoint_sha256=ck))

def main():
    wd=P(sys.argv[1]).resolve()
    profile=sys.argv[2]
    table=codefiles.manifest(str(root))[1]
    runtime=dict(threads=4,device='cpu',device_name='cpu',cuda_visible_devices='',cublas_workspace_config=':4096:8',
                 torch='2.11.0+cu128',cuda='12.8',numpy='2.2.6')
    if profile=='synthetic':
        synthetic(wd,table,runtime)
    elif profile=='full':
        for s in (6,7,8):
            tag='full_s%02d'%s
            run(real_inputs(s,table,runtime),wd/tag,tag,'SUCCESS')
        print('FULL_THREE_COMPLETE',flush=True)
    else:
        raise ValueError(profile)

if __name__=='__main__': main()
