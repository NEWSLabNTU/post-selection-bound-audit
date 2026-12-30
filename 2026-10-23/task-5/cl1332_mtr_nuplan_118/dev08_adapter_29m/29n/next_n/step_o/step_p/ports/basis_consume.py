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
    q={
     "C6366": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/capacity_29o.sh",
      "fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8"
     ],
     "C6443": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py",
      "14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40"
     ],
     "C8600": [
      "cl_mainline_coord_resume_20261226/takeover/P12_EFFECTIVE_SPACE_29O.md",
      "2fdfe9997728743e55a8d17cfa358adf5c252551effb40b9ddb9331c22216ee8"
     ],
     "C8601": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_EFFECTIVE_SPACE_29O.txt",
      "1e2ef38c1f808f47d06130a18de23dc527672c1d4a5c9616b36ab98b884047f2"
     ],
     "C8606": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/fd_effective.py",
      "e5567608c119ead13c3cf6eee6cd12f108ab92d9271264b3f92e2493299845d7"
     ],
     "C6576": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/HANDOFF_QUOTA_O.md",
      "4ab1c7ed5b9ef71bf105f1671d161e000d73976750daf3d46a449b436967730e"
     ],
     "C6577": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/CLAIMS_HANDOFF_QUOTA_O.txt",
      "ed240286f16c164022e9dc513fc933cf3b62e090f5d38d03e33cf2dce6cc73bc"
     ],
     "C8785": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/HANDOFF_P12Q_29O01.md",
      "3587955f138624d863b50fcbf27228cd284ec851f7019987a3f2f2d339cce50d"
     ],
     "C8786": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/CLAIMS_HANDOFF_P12Q_29O01.txt",
      "64227012259d2f4ccec5764ec1c6913d80a4359b32fdb9512a0351bfca0c8ac2"
     ],
     "C9106": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/P12_HOME_EFFECTIVE_29O.sh",
      "064507542809db0db5c9b89d55912ac5a472ba89db2737b21d1b3e6adf6e5ec8"
     ],
     "C9107": [
      "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/SHIFT_O.txt",
      "5a663f6a12f884791dcd396e129b98a15e943145af2d83b00070f55098280953"
     ],
     "C9108": [
      "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/desk_o.py",
      "89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926"
     ],
     "C9109": [
      "cl_mainline_coord_resume_20261226/takeover/P12_HOME_OBSERVE_29O_r2.md",
      "d42b53513caa7602a91826dd30401ead197223c3eade8a2f8c42d443c9d22c40"
     ],
     "C9110": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_HOME_OBSERVE_29O_r2.txt",
      "fde05f2708b21c52ae44c80dfa331c7c7ffcb95fa3ab5d6308d3548279eec723"
     ]
    }
    for k,j in [('C8600','C8601'),('C6576','C6577'),('C8785','C8786'),('C9109','C9110')]:
        doc=pair(T/q[k][0],q[k][1],q[j][1])
        if k=='C9109':
            for i,x in enumerate(doc.splitlines(),1):
                if x.startswith(chr(96)*3):break
                log(k,i,x)
    for k in ['C6366','C6443','C8606','C9106','C9107','C9108']:
        data=pin(T/q[k][0],q[k][1])
        for i,x in enumerate(data.decode('utf-8-sig').splitlines(),1):log(k,i,x)
    eq('references',len(q),14)
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
