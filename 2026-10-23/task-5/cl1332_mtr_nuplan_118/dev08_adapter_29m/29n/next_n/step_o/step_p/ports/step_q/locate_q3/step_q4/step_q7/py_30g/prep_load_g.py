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
    ds={"C7012":["cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"C7013":["cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"C7014":["cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"C7015":["cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json","e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"],"C7234":["cl_mainline_coord_resume_20261226/takeover/ASK_P09_CG_DEV_ONLY_29O_r3.md","b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370"],"C7235":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt","ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92"],"C7300":["cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json","4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"],"C7189":["cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"C7646":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/ACCESS_A.txt","5b003895816db153180282b618afc78674f3335c393c6496a5adbbc3044af992"],"C8491":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/P06_LOAD_F.sh","8fdf03e63646fb3463a337341b5b12de4fa88a2a482d19c0493e1f3aa6ebb04c"],"C8480":["cl_mainline_coord_resume_20261226/takeover/P06_P09_SOFTWARE_30G.md","d6cd1cd4cd10039b32c92e86746c0728280ef9183c5a45af555eb582f398ca16"],"C8481":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_P09_SOFTWARE_30G.txt","dba921a302bcca24c3f8da2cbb1d982d3ea7f5a3b8e970664085bc59acc5bb5e"],"C8492":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/receive_f.py","be0ede484c68f1cd51438e336a65a56fa41e1ea947b882af02b90409a109e63f"],"C8493":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CONTACT_F.json","f06c912901859799eb5e051b5db0dd93e1d3ca8ab4bdac5b4605d06d65ab0b74"],"C8383":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/HANDOFF_H5PY_30E.md","90a413a0fe20690eaec6cd12d5de49a90878f3ed30bf44570a430ff19685f52b"],"C8384":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/CLAIMS_HANDOFF_H5PY_30E.txt","9fabe0c44b8b5dcffe28d2c48ce1177f3029be209d7675b3006bc027eec3d053"],"C8391":["cl_mainline_coord_resume_20261226/takeover/records/h5py_release_adoption30e.txt","e12e867a6cb75814b97a0e1a6542f996a479bf76223ba9a2fa0704132508e3e6"],"C8223":["cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/stdout.txt","f31eed2f374de2b444ee1cb38eebba91124f2827a05862fbfc83031d412fd65e"],"C8224":["cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/meta.json","0d110cf698b69dade61cc1084e63124988b8a01ac09c333aabf4a12467fb3fe0"],"C8310":["cl_mainline_coord_resume_20261226/takeover/P06_CLOSURE_29Q7.md","889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf"],"C8311":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CLOSURE_29Q7.txt","3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d"],"C8300":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/HANDOFF_ID7.md","ddb43e1388aec08082a1bf4af3e59b2a6ea5b9ed4e22d030ec8475219cb42c65"],"C8301":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/CLAIMS_HANDOFF_ID7.txt","989a87b4623fccab58cda961b991425864336170a7cb5295c9f44f7b084f2d8d"],"C8497":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_P06_LOAD_30F.md","ff286ff87018df6005e4b1da6bab40e7151bd555533aefb75a296f78f85f7080"],"C8498":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_P06_LOAD_30F.txt","f0c56e65c69710f0d811607f244406c55b36d64c2b3b6ddd66f7ba2b103de853"]}
    order=pair(H/'P06_LOAD_30G.md','21f52463aa31090648cdbca35117aef094c2037437c631aa9472d7d623c85126','a7c6bca541e2d315f7a237dc0a3fc675b8d07d2e63dbb8a481b3daac67f085a9')
    eq('file count',len(ds),25)
    eq('non-file plan','C7750 | plan | P06_H5PY_LOAD_30F.P1-P3' in order,True)
    command=order.splitlines()[6]
    eq('exact original',command,"python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/P06_LOAD_F.sh --timeout 90")
    eq('working directory',Path.cwd(),T)
    raw={}
    for k,(p,h) in ds.items():
        tag='exec' if k in ('C7189','C8491') else 'sha'
        eq('binding '+k,k+' | '+tag+' | T5\\'+p.replace('/','\\')+' | '+h in order,True)
        raw[k]=pin(T/p,h)
    for k,c in [(7234,7235),(8480,8481),(8383,8384),(8310,8311),(8300,8301),(8497,8498)]:
        p,h=ds['C'+str(k)]
        pair(T/p,h,ds['C'+str(c)][1])
    for k in (8497,8492,8491,8493,8391,8383,7189):
        for i,line in enumerate(raw['C'+str(k)].decode('utf-8-sig').splitlines(),1):
            if k in (8497,8383) and line.startswith('```claims'):break
            if k==7189 and ('password' in line.lower() or 'passwd' in line.lower() or 'secret' in line.lower()):continue
            if k==8391 and len(line)>300:line=line[:300]
            log('LINE',k,i,line[:1400])
    log('SCOPE exact command assembled locally only, no send, no booking.')
    log('COMMAND',command)
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
