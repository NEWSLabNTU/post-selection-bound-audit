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
    ds={"C881":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_706.py","144c75b3705f23aa94f960a1d9f5a47299d448487756dca6da0c63970ef27592"],"C890":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_707.py","af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868"],"C883":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_706.py","5af01dc83410c805c25ebc54333bf767d58846f9e80fb047d3b170a0a4ff4a65"],"C916":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py","8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"],"C5046":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py","0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"],"C882":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/release_706.py","f9ecadff44a2bc5adeb32c2df9ae2a663375ab9ee089f6332d3537bb0afbd52d"],"C892":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/release_707.py","9711e8c553841c0c369c7e6ef01526cb924da776d4616f09b3356d889697832f"],"C879":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/BASE_706.in.json","4912f624582dc9d7037807b8a1127c8a2f48a5e4cf51ae9f793c7705b735dfb6"],"C888":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/BASE_707.in.json","13cad2ebf588f1e7f56a5d2b74a9661a4be2d3843a76561bb7c2c2ef3327ae73"],"C880":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/IMPORT_706.in.json","a6ab80a14618882d01480baea2586f930f82bc63c0ad0e08bc46222f66436842"],"C889":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/IMPORT_707.in.json","ee189ce9cf8b2dd04074364730314cdd8320b2f2361278cd9a5444f60a34b432"],"C884":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_706.py","62e4aa484b570c06c7690b5fd2133bb8d4083bb5074934393c5231f4121125e6"],"C894":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_707.py","2361a32cf4832693532df50b02656260820a9df79ba9dd79defd768b96d3c10f"],"C992":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/before_06_b.py","a43f198f6fb943b4b63835aba60ee5d0fc677cd4504c61f1c75ba93372e7232a"],"C993":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/before_07_b.py","96617badb8055d4f02940f646e013ac8cc630a665cd4a051a821ebec3b6ffa2a"],"C5010":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py","74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"],"C8492":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/receive_f.py","be0ede484c68f1cd51438e336a65a56fa41e1ea947b882af02b90409a109e63f"],"C998":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/CONTACT_B.json","4f7212251b8ea0c18805f2b624d40938949c6e95e4325b331c31f127e9d26fce"],"C5000":["cl_mainline_coord_resume_20261226/takeover/records/live_30g.txt","94604dc68ddba02f959f3ffe3b326a01b9590652c21cd80189ac3031b60a23ce"],"C4400":["cl_mainline_coord_resume_20261226/takeover/P06_P09_SOFTWARE_30G.md","d6cd1cd4cd10039b32c92e86746c0728280ef9183c5a45af555eb582f398ca16"],"C4600":["cl_mainline_coord_resume_20261226/takeover/P06_LOAD_30G.md","21f52463aa31090648cdbca35117aef094c2037437c631aa9472d7d623c85126"]}
    for k,(path,h) in ds.items():
        i=int(k[1:])
        data=pin(T/path,h)
        if path.endswith('.json'):
            a=json.loads(data)
            if i==998:
                for name,row in a['slots'].items(): log('MAP',name,str(row)[:1500])
            else:
                rt=a.pop('runtime')
                log('BASE',i,a)
                log('MODULES',i,rt['host'],rt['versions'],sorted(rt['modules']),{m:rt['modules'][m] for m in ('cl149_gate','h5py')})
        else:
            for n,s in enumerate(data.decode('utf-8-sig').splitlines(),1):
                if (i==881 and n<121 or i==890 and n<21 or i==8492 and 117<=n<=128 or i==5000 and n==7 or i in (4400,4600) and n<=12 or
                  i in (882,892,883,916,5046,5010,884,894,992,993) and re.search(r'^def |^class |^    def |^import |^from |^PRIOR|^NP |^SCOPE|[Rr]econcil|[Ww]ayformer|[Pp]eer|reviewed|deployment|initial|worker_sha256|keeper_pin|quota|floor|available|GiB|^ *exec\(|^ *if __name__',s)):
                    log('L',i,n,s[:550])
    log('SCOPE reviewed administrative source and template fields only, no business calls')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
