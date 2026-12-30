from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent.parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)

import ast,json,difflib,types,os
files=[["receive_g_wf.py","7751cfdddcf987722d6fc65337698d58c2abdeba03036823f3cf27c3b65cd695"],["receive_g_resume.py","4b87472ca75ec011312514c447cc05a7270909b10f9f9574d8b8d590a6443d01"],["check_g_wf.py","6c9b3a07546f7621b553c7aab2a842404e36b1e57fead22af651be65f66f2f3f"],["synthetic_g_wf.py","5f9a587910131801ab1b6b984ce8a4f1abc96620e22af79564fb181d27ea6a5c"],["request28g_wf.sh","ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f"]]
for name,pin in files:read(D/name,pin)
p,q,a,syn,req=[D/x for x,h in files]
request=req.read_bytes()
old,new=p.read_bytes(),q.read_bytes()
def identical(x):
    return x==old.replace(b'claimed_g.json',b'claimed_g_resume.json').replace(b'admin_g.json',b'admin_g_resume.json')
ck('only two leaves',identical(new),True)
ck('stale name mutation',identical(new.replace(b'admin_g_resume.json',b'admin_g.json')),False)
ck('two replacements',tuple(new.count(n) for n in (b'claimed_g_resume.json',b'admin_g_resume.json')),(1,1))
print('DELTA')
for line in difflib.unified_diff(old.decode().splitlines(),new.decode().splitlines(),fromfile=p.name,tofile=q.name,n=1,lineterm=''):print(line)
def member(path,name):
    node,=[x for x in ast.parse(path.read_bytes()).body if isinstance(x,ast.FunctionDef) and x.name==name]
    return compile(ast.Module(body=[node],type_ignores=[]),path.name,'exec')
def pure(path):
    # Only the original imports, constants and pure/isolated functions, omitting all real dispatch logic.
    tree=ast.parse(path.read_bytes())
    keep={'h','need','parse','match_exit','accept','write_new','read_file'}
    tree.body=[n for n in tree.body if isinstance(n,(ast.Import,ast.ImportFrom,ast.Assign)) or isinstance(n,ast.FunctionDef) and n.name in keep]
    scope={'__file__':str(path)}
    exec(compile(tree,path.name,'exec'),scope)
    ck('real entry absent',set(scope)&{'one','from_log'},set())
    return types.SimpleNamespace(**{k:v for k,v in scope.items() if not k.startswith('__')})
def mock(mod):
    base={'json':json}
    exec(member(syn,'js'),base)
    env=dict(s=types.SimpleNamespace(js=base['js']),request=request,rx=mod,types=types)
    exec(member(a,'receipt'),env)
    return env['receipt']
prior,candidate=pure(p),pure(q)
ck('fixed anchor',(candidate.HOST,candidate.PIN,candidate.WRAP,candidate.F,candidate.W),('10.4.42.241',files[-1][1],'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2',req,T/'cl131_post_seed2_tools/phase_b/ssh_log.py'))
prev,now=mock(prior),mock(candidate)
for status in ('STORED','MISSING'):
    raw=request if status=='STORED' else request.replace(b'\n',b'\r\n')
    x=now(status,stored=raw)
    ck('same synthetic '+status,x,prev(status,stored=raw))
    ck('status '+status,(x['overall'],x['additional'],x['n']),('IN_DOMAIN_READBACK',status,123))
for key,v,why in [('req',b'bad','request'),('stored',b'bad','audit request'),('rc',1,'wrapper'),('tail',b'X','terminal'),
                  ('err',b'X','wrapper'),('logerr',b'X','streams'),('n',124,'identity'),('station',255,'identity'),
                  ('host','test','identity'),('stdout_sha256','bad','digest'),('end','2026-12-28T09:00:00+08:00','time')]:
    pair=[]
    for f in (prev,now):
        try:f(**{key:v})
        except ValueError as e:pair.append(str(e))
        else:pair.append('accepted')
    ck('same refusal '+key,pair,[why,why])
spot=R/'synthetic_resume_only'
spot.mkdir()
for leaf in ('claimed_g_resume.json','admin_g_resume.json'):
    test=spot/leaf
    payload={'synthetic':True,'leaf':leaf}
    candidate.write_new(test,payload)
    original=test.read_bytes()
    ck('isolated write '+leaf,json.loads(original),payload)
    try:candidate.write_new(test,{'synthetic':False,'leaf':leaf})
    except FileExistsError:state='duplicate'
    else:state='overwritten'
    ck('same name '+leaf,(state,test.read_bytes()==original),('duplicate',True))
    ck('real slot '+leaf,os.path.lexists(R/leaf),False)
for name,pin in files:read(D/name,pin)
print('RESULT: PASS')
