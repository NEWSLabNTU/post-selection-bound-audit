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
    ds={"C6700":["cl_mainline_coord_resume_20261226/takeover/P06_JOIN_30J.md","8ca2fd08a3466cd1346d7939754836e6d4f93ab0b8572b4205167e2c62fda3c5"],"C6701":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_JOIN_30J.txt","3ca9ecdf04313c5d1b8e01d4521c10fd53ae6b88f9715fff0f445a39bad51bec"],"C6720":["cl_mainline_coord_resume_20261226/takeover/P06_AUTH_30J.md","f97d2c1c18461a7c672fbc786bad1cecd1ee7a14a048a2928ff9adf40d090672"],"C6721":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_AUTH_30J.txt","2360c4e548130b2f3ee8922665f98eeb8981f4543449dc2b53f9dba0509fa41a"],"C6730":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/probe_join_j.py","76ed299b48052c1df1eae043b5252a1744215925fc900f8a4eea2e0cb8c870fb"],"C6731":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/pack_join_j.py","18a78166cee2dc9224acb6900d4d7a31b46b9a89263ad9c4e597159ceada439e"],"C6732":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_join_j.py","ca6199c03f8a3fbca8578bc888074235025036f31ef0683ae85b14978eac4c99"],"C6733":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/accept_join_j.py","6d31b544b074f46ecb9c16f523605a86489c7018805df003a3e33df2bc0a63bd"],"C6734":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/PLAN_JOIN_30J.md","29922a9dc6e9bf5fb6bc983084eb257d69e503cd5181dc0f031aa290fa78fe75"],"C6735":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_PLAN_JOIN_30J.txt","af3895c79f46d3c378f5e7b63b34feea8d22141e61ffa5166f78af0645f0a6f5"],"C6737":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/accept_join_j.txt","12376dce516edf459adaa6ad3960c080b2912e436d04bbbc7da2b56487399da9"],"C6738":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/terminal_accept_join_j.txt","26bf3e68919cd170072f7e8035ea8dade15936bc98f17bb85949ec3022fe6ced"],"C6743":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/FIRST_JOIN_30J.md","7b40e19497ad404a0feffe4e6128ee8f395b2160c04d2015184bf9d5416df08c"],"C6863":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/fix_join_fixture.py","76f130993b311b3708d2a4d95f3e40784771fdccb8bdc2b4ccd0c7fc735d2b0e"],"C6864":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/fix_join_fixture.txt","5954d216140f81bc1bd93902e160d2f3ebe98ab30e282f6ba2fc502dc0cd1b6a"],"C6865":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/fixture_j.diff","6fc339a97b2ae004e5fb007d44b88c24fe72534c7a2de8856b22786857b550f0"],"C6866":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/accept_join_j_posix.py","bfc47762aa6163139423f3f57be9e4e6a4eeeedd51b09fb9b2a32f49bf52fa10"],"C6867":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/accept_join_j_posix.txt","0a7056cb1c21ceb0846c2d3c52c86696a72d907e84ad72e0f023d1ce2178bf03"],"C6868":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/terminal_accept_join_j_posix.txt","a00bd847be701b16d9edfd8b317e2a39c1ec09cd5cb3d7437245b59e94bb3b35"],"C6869":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/diag_join_j_e1.py","508a973e110379fe5b14f9d1a1fad19e847a9d460a4c574d6d80079b10da00c5"],"C6870":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/terminal_diag_join_j_e1.txt","e749da4c60d5ba7fc5df2344fdec63e7e66c345431f299f3c387f0fba7c43bc7"],"C6871":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/raw_diag_helper_j.py","d98b68627f0873c13d1fbdae8d7746b68d93e23c9360c5d25a3c2b2a02fecadb"],"C6872":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/raw_diag_helper_j.txt","d5e94008eabfe22d699c4756de744f27e72b4807717996313d9dfaf68bd60119"],"C6873":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/diag_j_e1.delta.txt","ea2aa1a9e1ac1353b1bfc27b983a4ada54f56c88b9ae33a755123b690bd561f5"],"C6874":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/diag_join_j_e1_v2.py","dfa62be65e90315c1907dd8be6a27c66cb8d64514eda183a59416117966679c6"],"C6875":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/diag_join_j_e1_v2.txt","d3caf3fbbd1cca34d459d6557d37f37f7f3ef3903323b1a6f73b6872537ced8a"]}
    for i in (6700,6720,6734):
        p,h=ds['C'+str(i)]
        pair(T/p,h,ds['C'+str(i+1)][1])
    raw={k:pin(T/p,h) for k,(p,h) in ds.items()}
    log('SCOPE readback only, first and POSIX fixture records and diagnostic tools. No test execution or change.')
    log('directory command', "Get-ChildItem -LiteralPath '"+str(Z)+"' -File -Filter '*diag_join_j_e1*' | Select-Object -ExpandProperty Name")
    names=sorted(p.name for p in Z.glob('*diag_join_j_e1*') if p.is_file())
    log('entries',names)
    eq('original parser error, helper output could not be created','diag_join_j_e1.txt' in names,False)
    for k in ('C6737','C6867'):
        ls=raw[k].decode().splitlines()
        cases=[x.split()[0] for x in ls if re.match('^[A-E][0-9]+ ',x)]
        log('previously run rows',k,len(cases),cases)
        for i,x in enumerate(ls,1):
            if x.startswith(('D14 ','D15 ','AttributeError','SystemExit','script after')):log('RAW',k,i,x)
    for k in ('C6731','C6732','C6866'):
        for i,x in enumerate(raw[k].decode().splitlines(),1):
            if x.startswith(('DEST =','MARK =','COMMAND =','def bind(','def template(','def receive(','def final_inputs(')) or 'proof=entry.' in x or 'got=receiver.receive(' in x:
                log('INTERFACE',k,i,x)
    for k,(p,h) in ds.items():eq('post '+k,sha((T/p).read_bytes()),h)
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
