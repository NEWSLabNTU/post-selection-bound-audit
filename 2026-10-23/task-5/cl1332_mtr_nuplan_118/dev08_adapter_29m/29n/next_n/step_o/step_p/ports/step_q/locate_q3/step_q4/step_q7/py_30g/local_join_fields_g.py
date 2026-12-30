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
    ds={"C5018":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/make_7.py","0bfa4b43a365f334f25c155bbcc000731e37701c293725a5258fca1bc591e30b"],"C5019":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/verify_7.py","065f1acd694bed48a438c15fd506c261d80e6a6caaad8aadca6fff0e1ed56ba6"],"C883":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_706.py","5af01dc83410c805c25ebc54333bf767d58846f9e80fb047d3b170a0a4ff4a65"],"C893":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_707.py","b313afe56ca1de86c260ac236c5fc87d0e980d402b911023a4569d14395739e7"],"C881":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_706.py","144c75b3705f23aa94f960a1d9f5a47299d448487756dca6da0c63970ef27592"],"C890":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_707.py","af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868"],"C882":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/release_706.py","f9ecadff44a2bc5adeb32c2df9ae2a663375ab9ee089f6332d3537bb0afbd52d"],"C892":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/release_707.py","9711e8c553841c0c369c7e6ef01526cb924da776d4616f09b3356d889697832f"],"C884":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_706.py","62e4aa484b570c06c7690b5fd2133bb8d4083bb5074934393c5231f4121125e6"],"C894":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_707.py","2361a32cf4832693532df50b02656260820a9df79ba9dd79defd768b96d3c10f"],"C879":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/BASE_706.in.json","4912f624582dc9d7037807b8a1127c8a2f48a5e4cf51ae9f793c7705b735dfb6"],"C880":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/IMPORT_706.in.json","a6ab80a14618882d01480baea2586f930f82bc63c0ad0e08bc46222f66436842"],"C888":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/BASE_707.in.json","13cad2ebf588f1e7f56a5d2b74a9661a4be2d3843a76561bb7c2c2ef3327ae73"],"C889":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/IMPORT_707.in.json","ee189ce9cf8b2dd04074364730314cdd8320b2f2361278cd9a5444f60a34b432"],"C992":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/before_06_b.py","a43f198f6fb943b4b63835aba60ee5d0fc677cd4504c61f1c75ba93372e7232a"],"C993":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/before_07_b.py","96617badb8055d4f02940f646e013ac8cc630a665cd4a051a821ebec3b6ffa2a"]}
    for k,(p,h) in ds.items():
        i=int(k[1:])
        b=pin(T/p,h)
        if p.endswith('.json'):
            x=json.loads(b)
            log('JSON',i,'header',x['origin'],x['documents'],'module roots',x['runtime']['modules']['cl131'],'ends',repr(b[-32:]))
            continue
        for n,l in enumerate(b.decode('utf-8-sig').splitlines(),1):
            if ((i in (5018,5019) and re.search('inner|INNER|origin\\.|test\\.|admin_link|CURRENT_O|template\\(|IMPORT_|fake_site|route.site|worker_template',l))
             or (i in (883,893) and 86<=n<=143) or (i in (884,894) and 85<=n<=95)
             or (i in (992,993) and 125<=n<=141)
             or (i in (881,890,882,892) and re.search('reference|peer|SCOPE|template\\(|CURRENT_|^from |^import |base\\.|^def ',l))):
                log('L',i,n,l[:400])
    for f in [O/'ready2_link_r3',O/'ready2_link_r3/records',O/'ready2',O/'ready2/records',O/'records']:
        log('DIR',f,f.is_dir())
        if f.is_dir():log('NAME',sorted(x.name for x in f.iterdir() if re.search('inner|CURRENT_O|^HANDOFF|^CLAIMS_HANDOFF',x.name,re.I)))
    log('SCOPE approved ordinary controls, previous projection names only. No platform action.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
