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
    from datetime import datetime,timezone,timedelta
    ds={"C7189":["cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"C8491":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/P06_LOAD_F.sh","8fdf03e63646fb3463a337341b5b12de4fa88a2a482d19c0493e1f3aa6ebb04c"],"C8492":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/receive_f.py","be0ede484c68f1cd51438e336a65a56fa41e1ea947b882af02b90409a109e63f"],"C8493":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CONTACT_F.json","f06c912901859799eb5e051b5db0dd93e1d3ca8ab4bdac5b4605d06d65ab0b74"],"C4600":["cl_mainline_coord_resume_20261226/takeover/P06_LOAD_30G.md","21f52463aa31090648cdbca35117aef094c2037437c631aa9472d7d623c85126"],"C4601":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_LOAD_30G.txt","a7c6bca541e2d315f7a237dc0a3fc675b8d07d2e63dbb8a481b3daac67f085a9"],"C4607":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/preflight_load_g.txt","19962487aa7abec5f383a99b4b256e0caef20ce0fdfe1fe3a70c068596109d36"]}
    s=pair(H/'P06_LOAD_30G.md',ds['C4600'][1],ds['C4601'][1])
    x={k:pin(T/p,h) for k,(p,h) in ds.items()}
    eq('preflight',x['C4607'].decode().splitlines()[-1],'RESULT: PASS')
    handoff='CL812 #12886 真退、口已还。现在把原 241 共用短口实名独占交你'
    now=datetime.now().astimezone()
    received=[]
    executed=[]
    command=s.splitlines()[6]
    for i,b in enumerate(Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl').open('rb'),1):
        if i<35035 or not b.endswith(b'\n'):continue
        o=json.loads(b);e=o.get('payload',{})
        if not isinstance(e,dict): continue
        typ=e.get('type')
        if handoff in str(e) and typ not in ('custom_tool_call','function_call'):
            log('HANDOFF',i,o.get('timestamp'),typ)
            received.append(datetime.fromisoformat(o['timestamp'].replace('Z','+00:00')).astimezone())
        obj=e.get('item',{}) if typ=='item_completed' else e
        if isinstance(obj,dict) and obj.get('type') in ('command_execution','CommandExecution','exec_command_end','exec_command_begin'):
            c=obj.get('command','')
            if (str(c[-1]) if isinstance(c,list) and c else str(c)).strip()==command: executed.append(i)
    eq('same prior command events',executed,[])
    eq('working root',Path.cwd(),T)
    log('ACTUAL',now.isoformat(),'delegation',handoff)
    if received:
        since=min(received).replace(microsecond=0)
        eq('within named hour',since<=now<since+timedelta(hours=1),True)
        log('WINDOW',since.isoformat(),(since+timedelta(hours=1)).isoformat())
    else:log('SCOPE time by explicit current conversation handoff and tool event to be recorded immediately')
    root=T/'cl131_post_seed2_tools/phase_b/ssh_log'
    names=[p.name for p in root.iterdir() if p.is_dir()]
    n=len(names)+1
    eq('last occupied',any(a.startswith('12886_') for a in names),True)
    eq('fresh after explicit handoff',n,12887)
    eq('number unoccupied',any(a.startswith(str(n)+'_') for a in names),False)
    eq('local terminal not used',(Z/'terminal_load_g.json').exists(),False)
    a=json.loads(x['C8493'])
    for k,file in [('wrapper','C7189'),('request','C8491'),('receiver','C8492')]:eq(k,a[k],sha(x[file]))
    eq('command',a['command'],command)
    eq('send exact',command,"python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/P06_LOAD_F.sh --timeout 90")
    log('READY',n,command)
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
