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
    ds={"C6720":["cl_mainline_coord_resume_20261226/takeover/P06_AUTH_30J.md","f97d2c1c18461a7c672fbc786bad1cecd1ee7a14a048a2928ff9adf40d090672"],"C6721":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_AUTH_30J.txt","2360c4e548130b2f3ee8922665f98eeb8981f4543449dc2b53f9dba0509fa41a"],"C6722":["cl_mainline_coord_resume_20261226/takeover/records/OWNER_06_F3_30J.json","78570e0a5f3dcf912e959798b430d9b71e818fe648ae93f34f8946a5cfc77e67"],"C6723":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ASK_06_H.json","69818ad37c9a047e4833c2af8b6587f4a342c064abcdcdadae0111cbe80de0eb"],"C6724":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_FIRST_06H_r2.md","cd3d9c8aeb01176872daa35d165f2289e9d16ebbeabacb462642d30851ed0af2"],"C6725":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_FIRST_06H_r2.txt","9267e9002fe2c74c818c8141e44f8980a47f8c5300f5951155cb4f13f813670e"],"C6726":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_P06_30I.md","be050744e24bc484e6cf6de0ba2483a2d18403aad256d376a326bc59ccc2e9ae"],"C6727":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_P06_30I.txt","08e23b834cc9bd900c6596a6838a65e1a9aff48e8c1347e2c644347215c15877"],"C6700":["cl_mainline_coord_resume_20261226/takeover/P06_JOIN_30J.md","8ca2fd08a3466cd1346d7939754836e6d4f93ab0b8572b4205167e2c62fda3c5"],"C6701":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_JOIN_30J.txt","3ca9ecdf04313c5d1b8e01d4521c10fd53ae6b88f9715fff0f445a39bad51bec"],"C6705":["cl_mainline_coord_resume_20261226/takeover/records/P06_pair_30i.txt","e8fdc23c415069c8193872a8f71d7964a3d8ec8d1bf1ccc5481548adb03da2e6"],"C6430":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P06_CONTROL_I.md","dc000fe6b83ecfe66332234f0c457cbbc412149f95d6c36bc578bdeffd80a673"],"C6431":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P06_CONTROL_I.txt","e55f727a7ec280f21da09766407d29094a7c2eb4d47a053aa99df402faae2b01"],"C6304":["cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"]}
    for i in (6720,6724,6726,6700,6430):
        p,h=ds['C'+str(i)]
        src=pair(T/p,h,ds['C'+str(i+1)][1])
        if i==6726:
            for n,s in enumerate(src.splitlines(),1):
                if 'SUPERSEDED' in s or '```claims' in s:break
                if ('owner' in s or 'issue' in s or '入口' in s or '临发' in s):log('CONTACT',n,s[:400])
    raw={k:pin(T/p,h) for k,(p,h) in ds.items() if k in ('C6722','C6723','C6705','C6304')}
    for k in ('C6722','C6723'):
        obj=json.loads(raw[k])
        log('FIELDS',k,list(obj.keys()) if type(obj)==dict else type(obj).__name__)
        view=json.dumps(obj,ensure_ascii=False)
        for s in ('批准，仅限 06 这一笔判定','01_s06_f3','minimum_usability_gate','20261006','795',ds['C6723'][1]):
            log('TEXT',k,s[:16],s in view)
    log('SCOPE authorized PC owner record read, not inside a shell payload. No external use.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
