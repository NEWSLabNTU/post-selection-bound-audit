from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[10]
O=W.parents[5]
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
    for name in ('PLAN_ID7_r2','PLAN_ID7'):
        i=0 if name.endswith('r2') else 1
        pair(W/(name+'.md'),('dbb9bad8a76b0d38431c331c2d80a43ea2b37893d5eab4088e8c73b5dc80c67e','c948a76be5b7597433e212ef161ed8dfe569b0ea6271038ba5bf0e3c5029caf7')[i],
             ('7053a4bd5b12ab43e4c028f3aa662480c534f490367b37cb9f3d0d3d6f237939','479f754f4b1f4ef84eb4ac5876b5607922dfbcb736499bee2d6f7e05965f4769')[i])
    pins={
     "C4809": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/P06_ID_29Q7.sh",
      "3eca62f4b0db5d32159cad97ba5c29ee0c331b8f51faa9914f2e4038ee3640d9"
     ],
     "C4810": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/receive_id7.py",
      "55ab4c60251d022b31980b96de473054c8e594be6064c0ac90f892ee494bdca1"
     ],
     "C4811": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/build_contact7.py",
      "185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3"
     ],
     "C4814": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/accept_id7.py",
      "bf71f9c1dcfcfaed3c19187359b4d3d5f04f7aa4579fe81d02340bc6524b0d9c"
     ],
     "C4818": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/accept_id7.txt",
      "31caf5c544487bfbfc527a79f2695ee66c2262fd1b6775f9479a172ca466cb78"
     ],
     "C4819": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/terminal_accept_id7.txt",
      "0983f5b5e1f85d2b35192d6a8f325d2df416fd947a391c8474e5276666328a33"
     ],
     "C4835": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/raw_crlf7.py",
      "6fd6e33c5a747bb0bb5cc41874d05645164de2c6dc4682d8f58306127c4396df"
     ],
     "C4836": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/raw_crlf7.txt",
      "1ab19ecd8eb689831661ed8eae4b7e2be736bf67222cec4d5fc395154b8eecb8"
     ],
     "C4837": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/echo7.py",
      "d36bcbe817d0006f371761b7709bd7f6151320c70d416c48b0314e27824166c5"
     ],
     "C4838": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/echo7_raw.txt",
      "39f23ce0b9e04c59e5ce4aa01317efe5a479accace7378c2573259547dada6a0"
     ],
     "C4839": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/echo7_terminal.json",
      "228509b18962bb4d09f4da2f99bd1bd383689a846f9221bf6855ebb462da600c"
     ],
     "C4840": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/echo_r2/reason.txt",
      "1197bf8c3c0c2023a2b2d4e57af02e5e082b5403407f31140d4c78e342eab872"
     ],
     "C4841": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/echo_r2/fixture.diff",
      "49d0b44ec022a2a6b2b24b5e9d1ab2371d8a2ed602b0efb3502035336ba161ce"
     ],
     "C4842": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/accept_id7_r2.py",
      "f462eec3dc7fe8e33b4e8221ebbc1c5bc75331a2bdfd05e2e1e0a0ce5ef9da0b"
     ],
     "C4845": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/gate_PLAN_ID7_r2.txt",
      "5ea68b2d56c219ed63ceaf8732b22af67de94f78459364b3ddb94389c3be59a5"
     ],
     "C3895": [
      "cl131_post_seed2_tools/phase_b/ssh_log.py",
      "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
     ]
    }
    src={k:pin(T/p,h) for k,(p,h) in pins.items()}
    echo=json.loads(src['C4839'])
    eq('echo rc',echo['exit_code'],0)
    eq('echo cmd',echo['cmd'],'python -B '+pins['C4837'][0]+' '+pins['C4837'][1])
    suffix='\n[ssh_log] #1 host=10.4.42.241 rc=0\n'
    expected=''.join((x+suffix).replace('\n','\r\n') for x in ('{}\n','{}\r\n'))
    eq('observed Windows text mirror hex',echo['output'].encode().hex(),expected.encode().hex())
    eq('raw bytes after decode in receiver',echo['output'].replace('\r\n','\n').encode(),
       ('{}\n'+suffix+'{}\r\n'+suffix).encode())
    eq('first rejected negative',src['C4818'].decode().splitlines()[106],'NEG C.crlf observed= terminal expected= encoding')
    old=src['C4814']
    new=src['C4842']
    a="                  output=out.decode('ascii')+'\\n[ssh_log] #1 host=10.4.42.241 rc=0\\n')".encode()
    b="                  output=(out.decode('ascii')+'\\n[ssh_log] #1 host=10.4.42.241 rc=0\\n').replace('\\n','\\r\\n'))".encode()
    eq('old line 297',old.splitlines()[296],a)
    eq('exactly one',old.count(a),1)
    eq('new file only L297',sha(new),sha(old.replace(a,b)))
    eq('delta',src['C4841'].decode().splitlines(),
       ['--- accept_id7.py','+++ accept_id7_r2.py','@@ -297 +297 @@','-'+a.decode(),'+'+b.decode()])
    eq('new output absent',(Z/'accept_id7_r2.txt').exists(),False)
    log('SUMMARY original and supplemental plans bound, raw echo reconciled, exactly one fixture line, no business change')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
