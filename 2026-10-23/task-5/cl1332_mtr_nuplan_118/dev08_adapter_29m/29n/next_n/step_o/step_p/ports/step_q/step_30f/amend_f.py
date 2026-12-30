from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[8]
O=W.parents[3]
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
    q=pair(H/'OBSERVE_P12_ND_30F.md','d2c39bcb66edd811ae476e6dd77afa498dad2f37cd76cbfdd2521c1c8982a08c','d3ccc808a8bf1966d3437683538fec0ee18454447a0428707a98100ea74d090a')
    old=pin(W/'before_30f.py','b1096a4aca55247812d77a1ac3a871ae45712462e1e6b86d7d5fd56aa98c6bfc')
    zero=pin(Z/'zero_30f.txt','62ba67ac965194135de8121e1e736a975427e51b414daa2c116192bc1037e021')
    pin(Z/'before_30f.txt','b32931ed1e4f03fbdb876794865eac37f41a95c48645b80113871a3becd44006')
    pin(Z/'diag_pre30f.txt','31bd3ecb82ef0ccb96164e627ca57f1db19bcdfcee76c45a372af16bad90c96d')
    correct=q.splitlines()[59].split(' | ')[3]
    eq('independent C7096',correct,'60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945')
    lines=old.decode().splitlines(True)
    first=json.loads(lines[91].strip())
    eq('error reproduced',first,correct.replace('30e','30f'))
    eq('only two substituted bytes',sum(x!=y for x,y in zip(first,correct)),2)
    log('REASON session 34920 replaced two 30e strings inside C7096. These are digest digits, not stage names. Sole edit in new assistant line 92. All 16, 2 plans, prior and window checks preserved. No earlier transmission.')
    lines[91]=lines[91].replace(first,correct)
    new=''.join(lines).encode()
    diff=''.join(difflib.unified_diff(old.decode().splitlines(True),lines,fromfile='step_30f/before_30f.py',tofile='step_30f_r2/before_30f_r2.py'))
    log('DIFF',diff)
    eq('reverse exact',new.replace(correct.encode(),first.encode()),old)
    for i,line in enumerate(Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl').open('rb'),1):
        if i<34939 or not line.endswith(b'\n'):continue
        item=json.loads(line)
        p=item.get('payload',{})
        if isinstance(p,dict) and p.get('type')=='function_call_output' and '同号30F短口仍由你接' in str(p):
            log('HANDOVER',i,item.get('timestamp'),'C7096, once, no retry after issue')
    root=W.parent/'step_30f_r2'
    root.mkdir()
    (root/'records').mkdir()
    put(root/'records/before.diff',diff.encode())
    put(root/'records/zero_30f.txt',zero)
    put(root/'before_30f_r2.py',new)
    log('SCOPE same original T5 and original request. Current receipt, first result and raw diagnostic preserved.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
