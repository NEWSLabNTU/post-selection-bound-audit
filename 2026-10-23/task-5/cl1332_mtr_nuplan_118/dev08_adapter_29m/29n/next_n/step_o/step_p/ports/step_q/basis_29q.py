from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[7]
O=W.parents[2]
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
    p={
     "C7012": [
      "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
      "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
     ],
     "C7013": [
      "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
      "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
     ],
     "C7014": [
      "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
      "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
     ],
     "C7015": [
      "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
      "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
     ],
     "C7186": [
      "cl_mainline_coord_resume_20261226/takeover/P12_WOMD_29A_EVIDENCE.md",
      "7934849f84ef09d9559d1dd019a184446aac8ed7f40762765597c0f86d8ccf2e"
     ],
     "C7187": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_WOMD_29A_EVIDENCE.txt",
      "df9adb94178c96ca24080acb6abd5222da74cea67f4459ddbc0a5b560d37f791"
     ],
     "C7188": [
      "cl_mainline_coord_resume_20261226/takeover/records/initial_29q.txt",
      "3212c66eff54739c3f8d5e7a60ead6c38e58f5c7674bb4e5c8e26ac270beba24"
     ],
     "C7096": [
      "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
      "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
     ],
     "C7097": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt",
      "f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7"
     ],
     "C7179": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/HANDOFF_PORT_118.md",
      "29c841fa97505df540a4ea5bdd876c7dc7d56fb9794a9f89ceb813127a99fe68"
     ],
     "C7180": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/CLAIMS_HANDOFF_PORT_118.txt",
      "24588058e14a8e8b4508167faaee852f030dcb0bc466959c9c40a18f12d85cfd"
     ],
     "C7025": [
      "cl_mainline_coord_resume_20261226/takeover/PRIMARY_HANDOFF_BOUNDARIES_29O.md",
      "5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23"
     ],
     "C7043": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt",
      "8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054"
     ],
     "C7105": [
      "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/PLAN.txt",
      "9d7b5ea54164b28f795522b803eed8da589190e61a06b3ab55a3863f23c49312"
     ],
     "C7106": [
      "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/combined_29p.sh",
      "8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104"
     ],
     "C7107": [
      "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/receive.py",
      "339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c"
     ],
     "C9113": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/join_29p.py",
      "d3cd4025512e57a643bc8b80f5df310d0d505dc7df9fca28bf9bec354dbe943d"
     ],
     "C9107": [
      "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/SHIFT_O.txt",
      "5a663f6a12f884791dcd396e129b98a15e943145af2d83b00070f55098280953"
     ],
     "C9108": [
      "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/desk_o.py",
      "89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926"
     ],
     "C6443": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py",
      "14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40"
     ],
     "C8606": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/fd_effective.py",
      "e5567608c119ead13c3cf6eee6cd12f108ab92d9271264b3f92e2493299845d7"
     ],
     "C9204": [
      "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/preflight_o.py",
      "83fff191b12f7a9469a583c91cedccdd7fe1c4b707f7684504a06f2b408cd7b8"
     ]
    }
    for k,j in [('C7186','C7187'),('C7179','C7180'),('C7025','C7043'),('C7096','C7097')]:
        doc=pair(T/p[k][0],p[k][1],p[j][1])
        for n,x in enumerate(doc.splitlines(),1):
            if x.startswith(chr(96)*3):break
            if any(y in x for y in ('限额','配额','余量','额度','写入','预算','空间','承诺','监督','无真值','测量','临发','取样','选择','任务槽','两次')):
                log(k,n,x)
    for k in 'C7012 C7013 C7014 C7015 C7188 C7105 C7106 C7107 C9113 C9107 C9108 C6443 C8606 C9204'.split():
        b=pin(T/p[k][0],p[k][1])
        if k not in ('C7105','C7106','C7107','C9113','C9107','C9108','C6443','C8606','C9204'):continue
        for n,x in enumerate(b.decode('utf-8-sig').splitlines(),1):
            if k=='C9204' or any(v in x for v in ('quota','commitments','control','generation','choose(','booked','consum','Supply','headroom','options(','scratch','inodes','free','project(','account_candidate','same_scope','start_ns','end_ns','admit','unit','remaining','g=control','def measure','nvidia-smi','TREE','CPU','charge(','verified','all-applicable','check(','cap(')):
                log(k,n,x)
    eq('common+own+approved connection',len(p),22)
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
