"""Run a single synthetic supervisor, observe branch decisions and public receipt only."""
import os,sys,json,time,math,hashlib,stat
from pathlib import Path as P
Z=P('/home/thsxw/cl788/cl1229c_synth')
Q=Z/'branch'
sys.path.insert(0,str(Q))
from cl449 import supervisor as sup,codefiles,receipt,wire
def need(x):
    if not x:raise ValueError('branch invariant')
def sha(x):return hashlib.sha256(x).hexdigest()
def put(path,data):
    with path.open('xb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    need(path.read_bytes()==data)
    return sha(data)
def main():
    tag=sys.argv[1]
    need(tag in ('nf','unknown','bad') and P.cwd()==Z==Z.resolve())
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize and os.environ['CUDA_VISIBLE_DEVICES']=='')
    need(stat.S_IMODE(Z.stat().st_mode)==0o700 and Z.stat().st_uid==os.getuid())
    seed=20261230
    root=Z/'cases'/tag
    root.mkdir()
    manifest,table=codefiles.manifest(str(Q))
    need(manifest==json.loads((Z/'platform.json').read_bytes())['branch_manifest'])
    folder=root/'invented'
    folder.mkdir()
    inputs=dict(features_dir=str(folder),ledger_dir=str(folder/'ledger'),cache_dir=str(folder/'cache'),
                folds_csv=str(folder/'folds.csv'),eval_window_list=str(folder/'eval.csv'))
    (folder/'ledger').mkdir()
    (folder/'cache').mkdir()
    digests=[]
    for key,name,field in sup.INPUT_FILES:
        path=P(inputs[key])
        if name is not None:path=path/name
        inputs[field]=put(path,('CL1229C invented '+field+'\n').encode())
        digests.append(inputs[field])
    binding=dict(schema='cl449-blindfit-binding-v1',system=seed,mode='standin',fixture=None,
                 labels=dict(kind='standin'),publish_delay_s=2,publish_period_s=2,max_runtime_s=60,
                 inputs=inputs,code=table,runtime=dict(device='cpu',threads=4,cuda_visible_devices='',cublas_workspace_config=':4096:8'))
    path=root/'mock_binding.json'
    bh=put(path,(json.dumps(binding,sort_keys=True)+'\n').encode())
    events=[];slots=[];decodes=[];creates=[]
    def audit(event,args):
        if event in ('os.remove','os.rmdir','os.rename','os.truncate','shutil.rmtree','os.unlink'):
            events.append(event)
            raise PermissionError('retention')
        if event=='os.mkdir' and args[0]==str(root/'private'/('pending_s%d'%seed)):creates.append(1)
    def observe(frame,event,ret):
        if event!='return':return
        if frame.f_code is wire.unpack.__code__:
            decodes.append(None if ret is None else [ret['status'],ret['nonfinite']])
        if frame.f_code is sup._first_slot_not_before.__code__:
            v=frame.f_locals
            slots.append((v['t0'],v['delay'],v['period'],v['t'],ret))
    sys.addaudithook(audit)
    sys.setprofile(observe)
    try:rc=sup.main([str(Q/'cl449/supervisor.py'),str(path),str(root),tag,str(seed)])
    finally:sys.setprofile(None)
    need(rc==3 and not events and creates==[1] and len(slots)==1)
    nf=1 if tag=='nf' else None
    need(decodes==[None if tag=='bad' else ['FAILED',nf]])
    t0,delay,period,end,k=slots[0]
    slot=t0+delay+k*period
    need(delay==period==2 and k>=0 and slot>=end and (k==0 or slot-period<end))
    need(tag!='bad' or k>0)
    pub=root/'public'/tag/'RECEIPT.json'
    raw=pub.read_bytes()
    need(raw==receipt.build(tag,seed,'FAILED',manifest,bh,tuple(digests),None,None,None,nf,None,None,slot))
    report=json.loads(raw)
    need(report['exit_status']==3 and report['nonfinite_flag']==nf and pub.stat().st_ctime>=slot)
    need(stat.S_IMODE(pub.stat().st_mode)==0o444)
    need(all(report[key] is None for key in ('h5_sha256','fold_counts_days_recordings_windows_replaceable','n6_1se_m','handoff_sha256','p10_to_p3_fallbacks')))
    obs=dict(tag=tag,decoded=decodes[0],exit=rc,receipt=report,receipt_sha256=sha(raw),slot_index=k,
             launch_second=t0,first_eligible_slot=True,public_mode='0444',not_early=True,
             pending_create_events=len(creates),disposal_events=events)
    put(Z/(tag+'_observation.json'),(json.dumps(obs,sort_keys=True)+'\n').encode())
    return rc
if __name__=='__main__':sys.exit(main())
