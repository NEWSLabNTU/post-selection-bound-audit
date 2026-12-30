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
    ds={"C883":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_706.py","5af01dc83410c805c25ebc54333bf767d58846f9e80fb047d3b170a0a4ff4a65"],"C992":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/before_06_b.py","a43f198f6fb943b4b63835aba60ee5d0fc677cd4504c61f1c75ba93372e7232a"],"C5010":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py","74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"],"C916":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py","8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"],"C5046":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py","0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"],"C995":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link07_b.py","f9e3f004b7e373c19a66f211841ed5d542ecd3d81819d35cb1d5bc5ddcfdad59"],"C998":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/CONTACT_B.json","4f7212251b8ea0c18805f2b624d40938949c6e95e4325b331c31f127e9d26fce"],"C884":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_706.py","62e4aa484b570c06c7690b5fd2133bb8d4083bb5074934393c5231f4121125e6"],"C8493":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CONTACT_F.json","f06c912901859799eb5e051b5db0dd93e1d3ca8ab4bdac5b4605d06d65ab0b74"]}
    for key,(path,h) in ds.items():
        i=int(key[1:])
        data=pin(T/path,h)
        if i in (998,8493):
            obj=json.loads(data)
            log('REC',i,list(obj))
            if i==998:
                for step,item in obj['slots'].items():log('SLOT',step,item)
            continue
        for n,s in enumerate(data.decode('utf-8-sig').splitlines(),1):
            if (i==883 and 280<=n<=325 or i==992 and re.search('issued|attempt|entry_record|python_version|encode|__name__|exec\\(|^import',s)
            or i==5010 and (10<=n<=12 or 41<=n<=82) or i==916 and 60<=n<=88
            or i==5046 and 80<=n<=115 or i==995 and (14<=n<=31 or 151<=n<=156 or 165<=n<=177) or i==884 and 66<=n<=85):
                log('L',i,n,s[:480])
    unit=T/'cl1332_mtr_nuplan_118'
    dirs=[unit/'exec/dev0607_gate26_pc01',unit/'exec/dev0607_gate26_pc01/start_evidence_pc01',unit/'exec/dev0607_gate26_pc01/prestart_admin_1228',unit/'primary_29a',unit/'primary_29a/admin_29d',O,A,R, W.parent, (T/ds['C998'][0]).parent]
    for folder in dirs[:-1]:
        log('DIR own local control program names only',folder,'present',folder.is_dir())
        if folder.is_dir():
            log('NAMES',sorted(p.name for p in folder.iterdir() if p.suffix=='.py' and re.search('keeper|custod|issue|desk|receiv|grant|link|operator|witness|seal|^bind|^prepare|^start|^dispatch',p.name,re.I)))
    log('SCOPE named software plus directly held local control folders, non-recursive Python filenames only, no external task listing')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
