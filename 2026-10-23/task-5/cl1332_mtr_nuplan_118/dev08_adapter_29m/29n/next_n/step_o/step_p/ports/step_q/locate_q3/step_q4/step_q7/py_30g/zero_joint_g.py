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
    ds={"C4400":["cl_mainline_coord_resume_20261226/takeover/P06_P09_SOFTWARE_30G.md","d6cd1cd4cd10039b32c92e86746c0728280ef9183c5a45af555eb582f398ca16"],"C4401":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_P09_SOFTWARE_30G.txt","dba921a302bcca24c3f8da2cbb1d982d3ea7f5a3b8e970664085bc59acc5bb5e"],"C4600":["cl_mainline_coord_resume_20261226/takeover/P06_LOAD_30G.md","21f52463aa31090648cdbca35117aef094c2037437c631aa9472d7d623c85126"],"C4601":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_LOAD_30G.txt","a7c6bca541e2d315f7a237dc0a3fc675b8d07d2e63dbb8a481b3daac67f085a9"],"C4424":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_PYTHON_30G.md","1932ca1211a7ef28e90c9faeea0dfc7e75fa33b797288842c8c6fd363b93e4b5"],"C4425":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_PYTHON_30G.txt","22ec4aeb2653b75e21b97c2e83f348bf70eb7ccc3fc130845e481b7453fa7f15"],"C4622":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_LOAD_12887.md","dc727735bf0be0605e17a679d6351f34a8327c48e91f40a3caaf5cb43d86a9ca"],"C4623":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_LOAD_12887.txt","bd3c61b60c40746cc7263cd7704e2db00e52f95fe370026bb1b1acd8a15a9493"],"C5000":["cl_mainline_coord_resume_20261226/takeover/records/live_30g.txt","94604dc68ddba02f959f3ffe3b326a01b9590652c21cd80189ac3031b60a23ce"],"C5001":["cl_mainline_coord_resume_20261226/takeover/records/live_30g.py","99274f9f4bd8eabaa900095ad9d4cae72a09cd00f9d593746dd4cfd43a017b32"],"C4422":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/PYTHON_30G.json","8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c"],"C4423":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/CONTACT_30G.json","d5df7d19671b44f2ba5396dc3a14f39bf08a05023d57c99b7745569bc9a5b7f3"],"C4613":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/RECEIVED_12887.json","0088c79cb6fa2eea29cb1544a645fd44b8b8dc2b4e9585a8b5508a8752575385"],"C8497":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_P06_LOAD_30F.md","ff286ff87018df6005e4b1da6bab40e7151bd555533aefb75a296f78f85f7080"],"C8498":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_P06_LOAD_30F.txt","f0c56e65c69710f0d811607f244406c55b36d64c2b3b6ddd66f7ba2b103de853"],"C8492":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/receive_f.py","be0ede484c68f1cd51438e336a65a56fa41e1ea947b882af02b90409a109e63f"],"C8493":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CONTACT_F.json","f06c912901859799eb5e051b5db0dd93e1d3ca8ab4bdac5b4605d06d65ab0b74"],"C7930":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/HANDOFF_P06_LINK_29Q6.md","920703196b31b3fdbca270af817f06e065453ee87974dcef4f267a735229337a"],"C7931":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/CLAIMS_HANDOFF_P06_LINK_29Q6.txt","fd63ffe742c598e047cc37697428953eee27dc0d4510c14cd3285927423a5b2a"],"C8300":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/HANDOFF_ID7.md","ddb43e1388aec08082a1bf4af3e59b2a6ea5b9ed4e22d030ec8475219cb42c65"],"C8301":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/CLAIMS_HANDOFF_ID7.txt","989a87b4623fccab58cda961b991425864336170a7cb5295c9f44f7b084f2d8d"],"C8383":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/HANDOFF_H5PY_30E.md","90a413a0fe20690eaec6cd12d5de49a90878f3ed30bf44570a430ff19685f52b"],"C8384":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/CLAIMS_HANDOFF_H5PY_30E.txt","9fabe0c44b8b5dcffe28d2c48ce1177f3029be209d7675b3006bc027eec3d053"],"C7012":["cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"C7013":["cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"]}
    for k,c in [(4400,4401),(4600,4601),(4424,4425),(4622,4623),(8497,8498),(7930,7931),(8300,8301),(8383,8384)]:
        p,h=ds['C'+str(k)]
        pair(T/p,h,ds['C'+str(c)][1])
    raw={k:pin(T/p,h) for k,(p,h) in ds.items()}
    for i in (4400,4600,5000,5001,8497,7930,8300,8383):
        for n,s in enumerate(raw['C'+str(i)].decode('utf-8-sig').splitlines(),1):
            if i in (5000,5001):
                if not re.search(r'12887|P06|h5py|python_30g|release_q4|python.*pin|8d1183|6d012b|A04|\.whl|H5PY_F|^(?:RESULT|SUMMARY)|extension',s,re.I): continue
            elif i in (4400,4600):
                if n>10:continue
            elif ' | sha | ' in s or ' | exec | ' in s:
                if not re.search(r'link0|keeper|checkout|software|\.whl|H5PY_F|^C10(?:24|73) |^C1122 |role|bridge|route|gate_source|entry_|cl149_gate|accept_.*\.txt|contact|deploy|PLAN.*LOAD|release_q4|gate\.py|proof|runtime|attach|provider|manifest|imports|project',s,re.I): continue
            elif i!=7930 or n>20:continue
            log('SOURCE',i,n,s[:630])
    eq('projected bytes',sha(raw['C4422']),'8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c')
    eq('approved h5py projection',json.loads(raw['C8493'])['h5py_pin_candidate'],'6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700')
    eq('retained software receipt',json.loads(raw['C4613'])['number'],12887)
    log('SCOPE local original orders and receipts, review records, no new site or operator call')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
