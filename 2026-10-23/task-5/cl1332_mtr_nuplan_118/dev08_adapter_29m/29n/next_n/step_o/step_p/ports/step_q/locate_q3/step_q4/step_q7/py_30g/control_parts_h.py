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
    ds={"C6122":["cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/sources29j.py","c0b20e2bad7d902b2dbef48e3b698e5060e66c1e5d38f6bcc03c29f30ff56043"],"C6123":["cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/volume29j.py","aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f"],"C6124":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/compose.py","1c71848cf921e33b5b63efb1fa6a03e93fde367d9dc0b4b9ef2be76bf8706fbd"],"C6125":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/outer.in","bae22a45bbb98d663ac12b8987bdc7975ebf41b80c50f3c50ff8c6c62baac7e0"],"C6126":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in","1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"],"C6127":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json","62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"],"C6128":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/single_admin.py","ce84925d284851857a1cfb3989962f11d7808e088c26735e35f9621874fbf199"],"C6129":["cl1332_mtr_nuplan_118/primary_29a/entry29.py","f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8"],"C8627":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_06G.in.json","be31eb351f1a48572c12ee2a490562c18ce510ec1eb304d1ba8c7444f5aa9722"],"C994":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link06_b.py","3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a"],"C5010":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py","74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"],"C5812":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/ENV_FIELDS_06H.tsv","e619aa68fe74650fe40605d9bd2aa2907d4b3568305422143fa8f9a3e4afbacd"]}
    for k,(f,h) in ds.items():
        raw=pin(T/f,h)
        s=raw.decode('utf-8-sig')
        if k=='C6127':
            row=json.loads(s)['sequence'][0]
            log('BOUND first only',json.dumps(row,ensure_ascii=False))
        if k=='C8627':
            for n,l in enumerate(json.loads(s)['worker_template'].splitlines(),1):log('WORKER',n,l)
        for n,line in enumerate(s.splitlines(),1):
            if k=='C6127' and n>52:break
            if k=='C6125' and len(line)>600:line=line[:220]
            if k=='C6126' and len(line)>1500:line=line[:260]
            if k=='C8627':continue
            if k in ('C6128','C6122') and not re.search(r'^class|^def |launch|ctl|ipc|_pin|review|^from |^import |desk|log|attempt|lock|tmux|holder|station|keeper|f3',line):continue
            log('PART',k,n,line)
    log('SCOPE ordinary original launch/spec/control templates, receiver, volume and 06 only. No expansion of any business path, source roles only.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
