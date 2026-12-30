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
    ids={"C6114":["cl_mainline_coord_resume_20261226/takeover/REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md","048de991e8d033d5e460228bf35fa06b0622c6e71bd6592665260592452277b0"],"C5811":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/RUNTIME_06H.json","a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5"],"C6304":["cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],"C6305":["cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py","c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"],"C870":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/route_7.py","98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4"],"C883":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_706.py","5af01dc83410c805c25ebc54333bf767d58846f9e80fb047d3b170a0a4ff4a65"],"C893":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_707.py","b313afe56ca1de86c260ac236c5fc87d0e980d402b911023a4569d14395739e7"],"C881":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_706.py","144c75b3705f23aa94f960a1d9f5a47299d448487756dca6da0c63970ef27592"],"C890":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_707.py","af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868"],"C7936":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/cl149_gate.py","04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"],"C5810":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/SITE_REVIEW_06H.in.json","7a671e964d71c99eb3f0c62f56be48b65ca58464246e474ceede0db7b3c9b70d"],"C5813":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/SITE_REVIEW_07H.in.json","4dae838ad712b2ed105eda287c362729aefac275d81e2fdb3c9fcbaf6f25cc8e"],"C952":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/STATIC1_12874.json","7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f"],"C7814":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/HANDOFF_RB_12867.md","6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39"],"C7696":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json","06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"],"C7697":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt","1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"],"C7937":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json","87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"]}
    def item(i):return ids['C'+str(i)]
    def read(i):
        p,h=item(i)
        return pin(T/p,h)
    authority=read(6114).decode('utf-8-sig')
    modules=json.loads(read(5811))['modules']
    for i,c in [(6304,27),(6305,29)]:
        p,h=item(i)
        name=Path(p).stem
        eq('issued software name '+name,'C'+str(c)+' | sha | T5\\'+p.replace('/','\\')+' | '+h in authority.splitlines(),True)
        eq('original runtime '+name,modules[name]['sha256'],h)
        lines=read(i).decode('utf-8-sig').splitlines()
        for n,line in enumerate(lines,1):
            if i==6304 or re.search('log|Log|reserve|serial|station|lock|f3|access_io|[Rr]eader|[Aa]ccess|number|^def ',line):
                log('SRC',i,n,line)
    for i in [870,883,893,881,890,7936]:
        for n,line in enumerate(read(i).decode('utf-8-sig').splitlines(),1):
            if (i==870 and n<=85) or (i in (883,893) and (208<=n<=242 or re.match('PACKAGE_PIN|THREE_PIN',line))) or (i in (881,890) and 102<=n<=121):
                log('SRC',i,n,line)
    for i in [952,7814,7696,7697,7937]:read(i)
    for i in [5810,5813]:
        x=json.loads(read(i))
        log('REVIEW',i,x['step'],sorted(x['files']),{k:v for k,v in x.items() if v is None})
    log('SCOPE PC original software texts only and administrative receipts. No module invocation or log access, no station, no inputs.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
