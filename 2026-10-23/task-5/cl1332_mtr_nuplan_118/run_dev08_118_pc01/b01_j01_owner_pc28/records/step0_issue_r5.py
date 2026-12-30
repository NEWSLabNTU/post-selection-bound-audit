"""R5 PC-only verification. No scientific module imports or network."""
from pathlib import Path
from datetime import datetime
import ast, contextlib, hashlib, json, os, re, sys, traceback
R=Path(__file__).resolve().parent
W=R.parent
T=W.parents[2]
sha=lambda x:hashlib.sha256(x).hexdigest()
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise ValueError(k)
def verify():
    print('PC',datetime.now().astimezone().isoformat())
    c=T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_RUN_J01_118_OWNER_N14_AM28_r5.txt'
    m=T/'cl_mainline_coord_resume_20261226/takeover/RUN_J01_118_OWNER_N14_AM28_r5.md'
    eq('sidecar',c.is_file(),True)
    sig=c.read_bytes()
    eq('receipt',sha(sig),'674de0cb55a45c60a7debef837c4be29f65584f2f2140f291680cdd49d38ab5d')
    receipt=sig.decode('utf-8-sig').splitlines()
    eq('terminal',receipt[-1],'RESULT: PASS')
    raw=m.read_bytes()
    eq('issue',sha(raw),'9b83f34c3984a776f808404dbe13fd303bedb9ef129ade11d0cd2944c428df4a')
    eq('fill',receipt[1],'draft sha256 after fill: '+sha(raw))
    eq('count',receipt[2],'claims: 69 (deferred to executor: 0)')
    eq('script',sha(Path(__file__).read_bytes()),sys.argv[1])
    eq('plan',sha((R/'PLAN_ISSUE_R5.txt').read_bytes()),'5cca3cb3cf9a1df2dbb3b083549b7bdb433d41794764c2274baeb603749d737e')
    eq('cwd',Path.cwd(),T)
    doc=raw.decode('utf-8-sig').splitlines()
    rows=[l.split(' | ') for l in doc if re.match(r'^C\d+ \| ',l)]
    eq('claim rows',len(rows),69)
    eq('distinct',len(set(r[0] for r in rows)),69)
    eq('sha',sum(r[1]=='sha' for r in rows),59)
    eq('exec',sorted(int(r[0][1:]) for r in rows if r[1]=='exec'),[61,62,63,64,2042,2457])
    data={};paths={}
    for r in rows:
        if r[1] not in ('exec','sha'):continue
        k,role,path,pin=r
        if not path.startswith('T5\\') or '..' in Path(path).parts:raise ValueError('path')
        paths[k]=T/path[3:]
        data[k]=paths[k].read_bytes()
        eq(k+' '+role+' '+path,sha(data[k]),pin)
    eq('bound files',len(data),65)
    def read(k):return data['C'+str(k)].decode('utf-8-sig').replace('\r\n','\n')
    line,=[r for r in rows if r[1]=='line']
    eq('C3170',line,['C3170','line','T5\\'+str(paths['C3086'].relative_to(T)),'8','contains "精度和几何没有输入依赖"'])
    eq('C3170:8','精度和几何没有输入依赖' in read(3086).splitlines()[7],True)
    eq('plans',sorted(r for r in rows if r[1]=='plan'),[['C3171','plan','S08.KEY'],['C3172','plan','S08.FREE'],['C3173','plan','S08.EXIT']])
    eq('owner file',sha(data['C11']),'fd57ab7c2108fd512ee76f57571348e2241465caa80485487199a51f2202123f')
    owner=json.loads(read(11))
    eq('owner message',owner['message'],'01a2ba5a-e388-7d91-9144-3c9f5d453bd7')
    eq('owner range',owner['answers'][0]['question'],'统筹的三项原问还在等你决定。我建议继续 MTR nuPlan 08 的近邻查因。原精度条件未全过，方案把续判留给你。是否准我代转，仅在干预正常退出、三份原表同源同键且控制齐全后，用原结果按 N1–N4 做一次 CPU 合判？不重跑前向，不改阈值，D01 仍记未过，B01、P01 不放行。')
    eq('owner answer',owner['answers'][0]['answer'],'同意，仅做原近邻合判并代转')
    for row in read(27).splitlines():
        skill,h=row.split()
        eq('07 '+skill,sha((Path('C:/Users/12254/.codex/skills')/skill/'SKILL.md').read_bytes()),h)
    def event(n,tag):
        item,=[l for l in read(n).splitlines() if l.startswith(tag+' ')]
        return json.loads(item.split(' ',1)[1])
    d,f,g,b=event(3529,'REVIEW'),event(3587,'REVIEW'),event(3308,'G01_RECONCILE'),event(3580,'D01_FLAGS')
    for k,v,rc,state in [(3529,d,3,'criteria_stop'),(3587,f,0,'checked')]:
        eq(str(k)+' status',[v['stage'],v['workers'],v['state'],v['rc']],['D01' if k==3529 else 'F01',3,state,rc])
    eq('G01 independent',[g['stage'],g['outer_rc'],g['process_rc'],g['status']],['G01',1,0,'existing_verified'])
    eq('D rules',[b['stage'],b['status'],b['rules']],['D01','verified_stop',dict(D1=True,D2=False,D3=False,D4=True)])
    def val(k,name):
        line,=[l for l in read(k).splitlines() if l.startswith(name+'=')]
        return ast.literal_eval(line[len(name)+1:])
    def body(k):return '\n'.join(read(k).splitlines()[4:-1])
    def fn(s,name):
        item,=[i for i in ast.parse(s).body if isinstance(i,ast.FunctionDef) and i.name==name]
        return ast.get_source_segment(s,item)
    eq('request bytes',len(data['C61']),47321)
    eq('first statement',read(61).splitlines()[0],'nvidia-smi -i 1 --query-gpu=index --format=csv,noheader,nounits || exit $?')
    tree=ast.parse(body(61))
    call=tree.body[-1].value
    eq('entry',[ast.unparse(call.func),ast.unparse(call.args[0].func)],['sys.exit','main28'])
    args=call.args[0].args
    eq('role and commitments',[ast.literal_eval(a) for a in args[:4]],['J01',0,[0,2147483648,40000000000,500000000000],[0]*4])
    eq('links',ast.literal_eval(args[-1])==val(61,'EXACT')==dict(D01=d['proof'],F01=f['proof'],G01=g['link']),True)
    eq('G parts',val(61,'G_PARTS')==g['parts_pin'] and val(61,'BOUND')==val(3321,'BOUND'),True)
    eq('D prior',val(61,'PRECISION')==val(3541,'BOUND') and val(61,'D_RULES')==b['rules'],True)
    eq('F input',ast.literal_eval(ast.parse(body(3321)).body[-1].value.args[0].args[-1])==dict(G01=g['link']),True)
    eq('intervals',val(61,'INTERVAL')=={name:[event(k,t)['when'] for t in ['BEGIN','PROCESS_EXIT']] for k,name in [(3529,'D01'),(3587,'F01')]},True)
    eq('original identity',all(val(61,key)==val(q,key) for key in ('CASE','SEED','ORDERS','CK','WL','GATE','CODE','JOB_SHA','DETAIL','PY') for q in [3516,3221,3222,3321]),True)
    eq('gate',val(61,'GATE')==sha(data['C2457']),True)
    eq('programs',list(val(61,'BUNDLE')),['neighbours28.py'])
    n,h=val(61,'BUNDLE')['neighbours28.py']
    eq('original code',sha(n.encode())==h and all(val(q,'BUNDLE')['neighbours28.py']==(n,h) for q in [3516,3222,3321]),True)
    eq('registered judge',fn(n,'judge')==fn(read(2922),'judge'),True)
    eq('bridge and entry',val(61,'BRIDGE')==read(62) and read(63).strip() in body(61),True)
    for t,name in [(tree,'subprocess.run'),(ast.parse(read(62)),'N.judge')]:
        eq(name,sum(isinstance(c,ast.Call) and ast.unparse(c.func)==name for c in ast.walk(t)),1)
    eq('test record',read(76).splitlines()[-1],'PC_SYNTHETIC_ONLY PASS. 5 judge/exit cases, 18 pre-judge refusals, 1 stream and 3 receipt refusals. No real judgment.')
    eq('review',all(s in read(91) for s in ['registered judge observed True expected True','one judge observed 1 expected 1','tied_parents observed True expected True']),True)
    eq('unused original PC log',os.path.lexists(paths['C2042'].parents[1]/'records/dev08_cause28_r2_J01.txt'),False)
    eq('unused PC receipt',os.path.lexists(R/'receive_J01.txt'),False)
    eq('post',sha(Path(__file__).read_bytes()),sys.argv[1])
    print('PC R5 PRECHECK PASS',datetime.now().astimezone().isoformat())
with (R/'step0_issue_r5.txt').open('x',encoding='utf8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
    try:verify()
    except Exception:traceback.print_exc();sys.exit(1)
