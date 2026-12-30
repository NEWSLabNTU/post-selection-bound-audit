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
    import ast
    d=Z/'volatile7'
    fixed={
     "4800": [
      "cl_mainline_coord_resume_20261226/takeover/P06_CLOSURE_29Q7.md",
      "889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf"
     ],
     "4801": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CLOSURE_29Q7.txt",
      "3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d"
     ],
     "4802": [
      "zero_close7.py",
      "219ebd0ddb84e5e86aa6deb4cbd3455b6c889f565e2c5e66d3f2ee7b101fa3e1"
     ],
     "4803": [
      "records/zero_close7.txt",
      "68078a0455c4639a95714baf89bd6d28bfcea81755318dead53469ed649498e9"
     ],
     "4804": [
      "basis_close7.py",
      "b67107c64ba224d365bd1b2427e7fe9d96fa5fbdb730a1541ed29b8abd53d3fb"
     ],
     "4805": [
      "records/basis_close7.txt",
      "b753d37e2de316510542852c32306cf8ea43c26b04d9368af1c8bb24af189514"
     ],
     "4807": [
      "sources_close7.py",
      "712bafef392c4a825e8db419d1d0bbeeefe93ee4ce9bc6a64c21420bf22a8141"
     ],
     "4808": [
      "records/sources_close7.txt",
      "9b9c6ef1ae6e70805e2f4f1a5b8bb1bc2811c6a404f34243ada5f596077c7ec5"
     ],
     "4809": [
      "P06_ID_29Q7.sh",
      "3eca62f4b0db5d32159cad97ba5c29ee0c331b8f51faa9914f2e4038ee3640d9"
     ],
     "4810": [
      "receive_id7.py",
      "55ab4c60251d022b31980b96de473054c8e594be6064c0ac90f892ee494bdca1"
     ],
     "4811": [
      "build_contact7.py",
      "185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3"
     ],
     "9963": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/HANDOFF_P12_29Q5_r2.md",
      "58d01c3386593274cf0e7520c1daf9f08d413215b4aceef161e13abeec00cdc4"
     ],
     "9964": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/CLAIMS_HANDOFF_P12_29Q5_r2.txt",
      "1303182744ac3755f488395bcc750d31f720cb064051137151663f6003f813cd"
     ]
    }
    src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    turns={}
    with src.open('rb') as f:
        for i,line in enumerate(f,1):
            if i in (33197,33215,33217):turns[i]=json.loads(line)['payload']
            if i==33217:break
    for i in (33197,33215,33217):
        put(d/('original_'+str(i)+'.json'),json.dumps(turns[i],ensure_ascii=False).encode('utf8'))
    claims={}
    def add(k,p,h):
        claims[k]=k+' | sha | T5\\'+p.replace('/','\\')+' | '+h
    name=W.relative_to(T).as_posix()
    for k,(p,h) in fixed.items():add('C'+k,p if p.startswith('cl') else name+'/'+p,h)
    for s in ('basis_close7.py','sources_close7.py'):
        tree=ast.parse((W/s).read_text('utf8'))
        for a in ast.walk(tree):
            if isinstance(a,ast.Assign) and isinstance(a.targets[0],ast.Name) and a.targets[0].id in ('supplied','sources'):
                for k,(p,h) in ast.literal_eval(a.value).items():add(k,p,h)
    # Source table of our existing P12 handoff, not a new observation or command.
    prior=pair(T/fixed['9963'][0],fixed['9963'][1],fixed['9964'][1])
    for row in prior.splitlines():
        if re.fullmatch(r'C\d+ \| sha \| .*',row):claims.setdefault(row.split(' ')[0],row)
    draft=turns[33197]['input']
    a=draft.split('String.raw'+chr(96),1)[-1].rsplit(chr(96),1)[0]
    selected=json.loads(draft.split('let ids=',1)[1].split(';',1)[0])
    subset={}
    for i in selected:
        k='C'+str(i); _,_,path,h=claims[k].split(' | ')
        subset[k]=[path[3:].replace('\\','/'),h]
    a=a.replace(chr(36)+'{eval(load("jsonIso"))(eval(load("isoMap"))(ids))}',json.dumps(subset,indent=1).replace('\n','\n    '))
    put(d/'edit_a.txt',a.encode('utf8'))
    put(d/'restore.json',json.dumps(dict(work=name,test7a=a,claims=claims),ensure_ascii=False).encode('utf8'))
    log('original filter',turns[33215]['input'])
    log('original error',turns[33217]['output'])
    log('P12 text',prior.split('SUPERSEDED-OK')[0])
    log('SCOPE editor inputs only. No test or site action.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
