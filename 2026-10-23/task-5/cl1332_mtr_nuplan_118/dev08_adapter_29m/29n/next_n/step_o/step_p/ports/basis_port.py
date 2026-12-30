from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[6]
O=W.parent.parent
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
    pins={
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
     "C7113": [
      "cl_mainline_coord_resume_20261226/takeover/records/ports_29p01.txt",
      "17dd95b0f34a1d614580e2c0d18ff52b55210274e2d91226bf3748793cae352d"
     ],
     "C7112": [
      "cl_mainline_coord_resume_20261226/takeover/records/ports_29p01.py",
      "a6b7cc340a115a0b5ed8b4fe85a31b00bf83c124fe8c5f2a3ecdd90248430ae0"
     ],
     "C7057": [
      "cl_mainline_coord_resume_20261226/takeover/PRIMARY_CONTACT_29P.md",
      "dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7"
     ],
     "C7058": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_CONTACT_29P.txt",
      "1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a"
     ],
     "C7025": [
      "cl_mainline_coord_resume_20261226/takeover/PRIMARY_HANDOFF_BOUNDARIES_29O.md",
      "5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23"
     ],
     "C7043": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt",
      "8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054"
     ],
     "C7020": [
      "cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
      "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
     ],
     "C7038": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt",
      "0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318"
     ],
     "C7096": [
      "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
      "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
     ],
     "C7097": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt",
      "f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7"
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
     "C7108": [
      "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/records/first.txt",
      "1b265ab78f7e3b4a04aa79bac8a00155b6e5c7008d19de9069e9b75fab69621b"
     ],
     "C7109": [
      "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/build.py",
      "15d6800e78fbeafe3c4b032ee777310f5de84deeff8a619415e294bd715eb6b4"
     ],
     "C7110": [
      "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/records/build.txt",
      "90917726692aeaddef07fcf40d9b2facc6a8cfa0660127e196940f89f657eb67"
     ],
     "C7111": [
      "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/test.py",
      "5f0fba71a87241dd44b96b04b8b3d3026ee3b93abdc222ec8e87616ef3fb6274"
     ]
    }
    log('Scope only common and section 2 direct references',len(pins))
    for k,j in [('C7057','C7058'),('C7025','C7043'),('C7020','C7038'),('C7096','C7097')]:
        doc=pair(T/pins[k][0],pins[k][1],pins[j][1])
        for n,x in enumerate(doc.splitlines(),1):
            if x.startswith(chr(96)*3):break
            if any(y in x for y in ('118','计量','测量','双格','取样','承诺','准入','余量','占用','额度','配额','上限','峰值','汇总','同代','容量','采集','锁定')):
                log(k,n,x)
    for k in 'C7012 C7013 C7014 C7112 C7113 C7105 C7106 C7107 C7108 C7109 C7110 C7111'.split():
        blob=pin(T/pins[k][0],pins[k][1])
        if k in ('C7105','C7106','C7107','C7108','C7109','C7110','C7111'):
            rows=blob.decode('utf-8-sig').splitlines()
            log(k,'line count',len(rows))
            for i,x in enumerate(rows,1):
                if len(rows)<230 or i<4 or i>len(rows)-4:log(k,i,x)
    eq('count',len(pins),20)
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
