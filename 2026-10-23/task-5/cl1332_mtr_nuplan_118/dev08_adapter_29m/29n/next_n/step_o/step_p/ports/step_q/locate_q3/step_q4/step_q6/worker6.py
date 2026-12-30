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
    files={
     "C9814": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/runtime_q4.py",
      "a0f8636851eeb88217120ada228e99c394478c45b9ae0247918a83865d595bf6"
     ],
     "C9815": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/link06_q4.py",
      "b16384d3cf33bbef7d4f18c772c9708ef9aeb26e3dca4bb79fcf7f7d627cd382"
     ],
     "C9819": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/WORKER_LINK_Q4.in.json",
      "7a3d5b3aae41a1f5d7ad573959aedc22f4f35efe74adf4dad4f10b68e07df353"
     ],
     "C6618": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/runtime_q6.py",
      "a967a8080eb63541542a175e374ff1371e71d37c47f32b814e0d5a38140f01ee"
     ],
     "C6619": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/link06_q6.py",
      "3c76498a1fdc3c4d1d5b02e0c36b7605a7f9820d44a838cedbd0e11016147f97"
     ]
    }
    data={k:pin(T/n,h) for k,(n,h) in files.items()}
    def change(n,a,b):
        delta=''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),'step_q4/'+n,'step_q6/'+n))
        put(Z/(n+'.diff'),delta.encode())
    for name,k,m in [('link06','C9815','C6619'),('runtime','C9814','C6618')]:
        change(name,data[k].decode(),data[m].decode())
        for i,s in enumerate(data[m].decode().splitlines(),1):
            if s.strip().startswith(('class ','def ','api.addaudithook','entry4=','return entry4','need(','approved=','echo,','return keeper.','grant,','observed =','support =','enter(','rows=','inner[','STATIC8','admin,','echoed','keeper =','proof =','state.append','exec(code','ack =','issued =','grant =','"software_5','"runtime_q6')):
                log(m,i,s)
    w=json.loads(data['C9819'])
    lines=w['worker_template'].splitlines(True)
    lines[11]=lines[11].replace('link06_q4.py','link06_q6.py').replace(sha(data['C9815']),sha(data['C6619']))
    change('worker',w['worker_template'],''.join(lines))
    w['worker_template']=''.join(lines)
    put(W/'WORKER_LINK_Q6.in.json',(json.dumps(w,separators=(',',':'),sort_keys=True,ensure_ascii=False)+'\n').encode())
    log('TEMPLATE',w['status'],w['step'],w['worker_sha256'],w['keeper_pin'])
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
