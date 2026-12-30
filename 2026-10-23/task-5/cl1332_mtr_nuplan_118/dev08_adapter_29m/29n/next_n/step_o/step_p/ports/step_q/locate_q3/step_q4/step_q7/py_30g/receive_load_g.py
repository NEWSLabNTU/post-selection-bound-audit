from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[11]
O=W.parents[6]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    from types import ModuleType
    ds={"C4609":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/slot_g.txt","a034cf3823a5ae5aef6948ed4f8f3e5023ca6560b0426754145565db1aed0686"],"C4610":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/terminal_load_g.json","11db6633c64a5cdd97caa486e39220c915dfab4c5f469a1779332ab2c604b3a1"],"C8491":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/P06_LOAD_F.sh","8fdf03e63646fb3463a337341b5b12de4fa88a2a482d19c0493e1f3aa6ebb04c"],"C8492":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/receive_f.py","be0ede484c68f1cd51438e336a65a56fa41e1ea947b882af02b90409a109e63f"],"C8493":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CONTACT_F.json","f06c912901859799eb5e051b5db0dd93e1d3ca8ab4bdac5b4605d06d65ab0b74"],"C7189":["cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"]}
    data={k:pin(T/p,h) for k,(p,h) in ds.items()}
    window=next(l.split()[1:] for l in data['C4609'].decode().splitlines() if l.startswith('WINDOW '))
    eq('window local',window,['2026-12-30T12:00:58+08:00','2026-12-30T13:00:58+08:00'])
    receipt=json.loads(data['C4610'])
    n=12887
    eq('wrapper return',receipt['exit_code'],0)
    eq('terminal footer',receipt['output'].splitlines()[-1],'[ssh_log] #12887 host=10.4.42.241 rc=0')
    folder=T/'cl131_post_seed2_tools/phase_b/ssh_log/12887_10.4.42.241'
    files={}
    for name in ('meta.json','request.txt','stdout.txt','stderr.txt'):
        p=folder/name
        eq(str(p)+' exists',p.is_file(),True)
        b=p.read_bytes()
        log('ORIGINAL',name,'SHA',sha(b),'lines',len(b.splitlines()),'bytes',len(b))
        files[name]=b
    meta=json.loads(files['meta.json'])
    log('CLOCK',meta['start'],meta['end'],'n',meta['n'],'rc',meta['rc'])
    eq('archive same original request',files['request.txt']==data['C8491'].replace(b'\n',b'\r\n'),True)
    mod=ModuleType('receive_f')
    exec(compile(data['C8492'],'receive_f.py','exec'),vars(mod))
    result=mod.receive(data['C8491'],data['C7189'],files,receipt,number=n,start=window[0],until=window[1],log=log)
    contact=json.loads(data['C8493'])
    obs=result['observation']
    required=set(mod.CONTRACT['required'])
    available=set(mod.CONTRACT['available'])
    loaded=obs['loaded']
    eq('n and return',[result['number'],meta['rc']],[12887,0])
    eq('canonical',mod.expected(mod.CONTRACT,loaded)==files['stdout.txt'],True)
    eq('contract',obs['contract'],contact['contract'])
    eq('projection basis',result['required_pin'],contact['h5py_pin_candidate'])
    eq('no permission',[result['authorization'],obs['authorization']],[False,False])
    eq('required',sorted(set(loaded)&required),sorted(required))
    eq('unlisted',sorted(set(loaded)-available),[])
    eq('one row',len(files['stdout.txt'].splitlines()),1)
    log('SUMMARY',n,meta['start'],meta['end'],'inner',meta['rc'],'outer',receipt['exit_code'],'loaded',len(loaded),
        'required present',len(set(loaded)&required),'of',len(required),'conditional present',sorted(set(loaded)-required),
        'unloaded',sorted(available-set(loaded)),'stderr',len(files['stderr.txt']))
    log('ADMIN observed',obs['observed'],'stdout',result['raw'],'sha256')
    put(Z/'RECEIVED_12887.json',mod.canon(result))
    for k,(p,h) in ds.items():eq('after '+k,sha((T/p).read_bytes()),h)
    log('SCOPE one issued command already exited. Only local files for #12887 plus cited administrative records, no remote command here.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
