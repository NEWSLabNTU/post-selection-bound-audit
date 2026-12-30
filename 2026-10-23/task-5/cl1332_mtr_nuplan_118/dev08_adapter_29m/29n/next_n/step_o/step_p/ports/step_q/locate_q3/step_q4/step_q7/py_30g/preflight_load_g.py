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
    from datetime import datetime
    from types import ModuleType
    import ast
    ds={"C7189":["cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"C8491":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/P06_LOAD_F.sh","8fdf03e63646fb3463a337341b5b12de4fa88a2a482d19c0493e1f3aa6ebb04c"],"C8492":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/receive_f.py","be0ede484c68f1cd51438e336a65a56fa41e1ea947b882af02b90409a109e63f"],"C8493":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CONTACT_F.json","f06c912901859799eb5e051b5db0dd93e1d3ca8ab4bdac5b4605d06d65ab0b74"],"C8497":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_P06_LOAD_30F.md","ff286ff87018df6005e4b1da6bab40e7151bd555533aefb75a296f78f85f7080"],"C8391":["cl_mainline_coord_resume_20261226/takeover/records/h5py_release_adoption30e.txt","e12e867a6cb75814b97a0e1a6542f996a479bf76223ba9a2fa0704132508e3e6"],"C4600":["cl_mainline_coord_resume_20261226/takeover/P06_LOAD_30G.md","21f52463aa31090648cdbca35117aef094c2037437c631aa9472d7d623c85126"],"C4601":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_LOAD_30G.txt","a7c6bca541e2d315f7a237dc0a3fc675b8d07d2e63dbb8a481b3daac67f085a9"],"C4605":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/prep_load_g.txt","4807ced393b09899279f66853e6354faf1ff65ebd6ff627fa9b0d50f60704ab0"],"C4422":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/PYTHON_30G.json","8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c"]}
    def read(k):
        p,h=ds['C'+str(k)]
        return pin(T/p,h)
    order=pair(H/'P06_LOAD_30G.md',ds['C4600'][1],ds['C4601'][1])
    eq('working path',Path.cwd(),T)
    eq('file verification complete',read(4605).decode().splitlines()[-1],'RESULT: PASS')
    receiver=ModuleType('receive_f')
    code=read(8492)
    exec(compile(code,'receive_f.py','exec'),vars(receiver))
    req=read(8491)
    wrapper=read(7189)
    contact=json.loads(read(8493))
    lines=req.decode('utf8').splitlines()
    eq('device help',lines[0],'nvidia-smi --help >/dev/null 2>&1 || exit $?')
    eq('GPU hidden',lines[1],'export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1')
    eq('LF text',b'\r' in req,False)
    eq('single original command',order.splitlines()[6],receiver.COMMAND)
    eq('receiver and approved command',contact['command'],receiver.COMMAND)
    eq('request and wrapper',[sha(req),sha(wrapper)],[receiver.REQUEST,receiver.WRAPPER])
    eq('handoff command',receiver.COMMAND in read(8497).decode('utf-8-sig').splitlines()[11],True)
    for k,v in contact.items():
        if k!='minimum_frame':log('CONTACT',k,v)
    for k,v in receiver.CONTRACT.items():
        if k not in ('available','entry'):log('CONTRACT',k,v)
    c=receiver.CONTRACT
    eq('embedded same as receiver',ast.literal_eval(lines[4].split('=',1)[1].strip())==c,True)
    eq('contract identity',sha(receiver.canon(c)),contact['contract'])
    eq('wheel published',c['wheel'],read(8391).decode('utf-8-sig').splitlines()[2].split()[-2])
    eq('declared P06 released version',c['version'],'3.16.0')
    eq('required count',len(set(c['required'])),20)
    eq('available count',len(c['available']),25)
    eq('conditional',sorted(set(c['available'])-set(c['required'])),sorted(contact['conditional']))
    eq('interpreter file and host',[c['exe'],c['host']],[json.loads(read(4422))['value']['file'],'newslab-server-241'])
    for i,line in enumerate(read(8497).decode('utf-8-sig').splitlines(),1):
        if i in (22,23):log('PREVIOUS FIXTURES',i,line)
    log('NOW',datetime.now().astimezone().isoformat())
    for i,b in enumerate(Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl').open('rb'),1):
        if i<35035 or not b.endswith(b'\n'):continue
        o=json.loads(b);e=o.get('payload',{})
        if not isinstance(e,dict):continue
        if e.get('type') in ('message','user_message') and ('P06_LOAD_30G' in str(e) or '短口' in str(e) and '交' in str(e)):
            log('SESSION time number type',o.get('timestamp'),i,e.get('type'),e.get('role'))
    log('SCOPE only offline frozen software identities and receipt. Station submission deferred until handoff.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
