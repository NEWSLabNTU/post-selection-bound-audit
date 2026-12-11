"""Finite static check of this candidate's actual launch expressions and paths.

Reads Python AST and JSON bytes only. Never imports/runs deploy, supervisor, C or E.
"""
import ast,hashlib,json
from pathlib import Path,PurePosixPath
from frozen_bindings import closure,snapshot_proof,sha

class ChainRejected(RuntimeError):pass
def need(ok,reason):
    if not ok:raise ChainRejected(reason)
def norm(text):return ast.dump(ast.parse(text),include_attributes=False)
def expression(text):return ast.dump(ast.parse(text,mode='eval').body,include_attributes=False)
def assignments(tree,name):
    return [n.value for n in ast.walk(tree) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id==name for t in n.targets)]
def one(tree,name):
    vals=assignments(tree,name);need(len(vals)==1,'ambiguous/missing assignment: '+name);return vals[0]
def calc(n,env):
    if isinstance(n,ast.Constant):return n.value
    if isinstance(n,ast.Name):return env[n.id]
    if isinstance(n,ast.BinOp):
        a,b=calc(n.left,env),calc(n.right,env)
        if isinstance(n.op,ast.Div):return PurePosixPath(a)/b
        if isinstance(n.op,ast.Add):return a+b
    if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id in ('Path','str') and len(n.args)==1:
        v=calc(n.args[0],env);return PurePosixPath(v) if n.func.id=='Path' else str(v)
    raise ChainRejected('unrecognized path expression: '+ast.unparse(n))
def expect(n,text,label):need(ast.dump(n,include_attributes=False)==expression(text),'unexpected '+label+': '+ast.unparse(n))
def has(tree,text,label):
    expected=expression(text)
    found=[n for n in ast.walk(tree) if isinstance(n,ast.Call) and ast.dump(n,include_attributes=False)==expected]
    need(len(found)==1,'missing/changed command or binding: '+label)
    return {'label':label,'line':found[0].lineno,'expression':ast.unparse(found[0])}
def path_leaves(x,at=()):
    if isinstance(x,dict):
        for k,v in x.items():yield from path_leaves(v,at+(k,))
    elif isinstance(x,list):
        for k,v in enumerate(x):yield from path_leaves(v,at+(k,))
    elif isinstance(x,str) and (x.startswith('/') or (len(x)>2 and x[1:3]==':\\')):yield at,x

def check_candidate(home,overrides=None):
    home=Path(home);overrides=overrides or {}
    def text(rel):return overrides.get(rel,(home/rel).read_text(encoding='utf-8'))
    def doc(rel):return json.loads(text(rel))
    config=doc('CHAIN_PATHS.json');root=config['expected_root'];package=home/'package'
    need(root=='/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_D_batch6_index_gate_native_v0_6_attempt1','unexpected candidate root')
    for rel,h in doc('package/FILES.json').items():
        need(sha(package/rel)==h,'package SHA mismatch: '+rel)
    for rel,h in doc('LAUNCH_FILES.json').items():
        need(sha(home/rel)==h,'launch SHA mismatch: '+rel)
    # Negative tests supply text overrides in memory only, after verifying the
    # real on-disk final package. Production invocation has no overrides.
    dep=ast.parse(text('deploy_once.py'));P=calc(one(dep,'P'),{})
    deployed=str(calc(one(dep,'ROOT'),{'P':P}))
    need(deployed==root,'deployment ROOT mismatch: '+deployed)
    body=ast.literal_eval(one(dep,'BODY'))
    main=next(n for n in dep.body if isinstance(n,ast.FunctionDef) and n.name=='main')
    body_assignment=ast.unparse(one(main,'body'))
    need(".replace('__ROOT__', repr(ROOT))" in body_assignment,'deployment BODY not bound to actual ROOT')
    body=body.replace('__ROOT__',repr(deployed)).replace('__PAYLOAD__','{}').replace('__FUTURE__','0')
    bt=ast.parse(body);expect(one(bt,'ROOT'),repr(root),'rendered deployment root') if isinstance(one(bt,'ROOT'),ast.Constant) else expect(one(bt,'ROOT'),'Path('+repr(root)+')','rendered deployment root')
    supervisor_text=text('package/supervise_once.py');st=ast.parse(supervisor_text)
    expect(one(st,'root'),'Path(__file__).resolve().parents[1]','supervisor root derivation')
    remote_text=text('package/remote_run.py');rt=ast.parse(remote_text)
    expect(one(rt,'ROOT'),'Path(__file__).resolve().parents[1]','controller root derivation')
    need(str(calc(one(rt,'EXPECTED_ROOT'),{'P':PurePosixPath(P)}))==root,'controller EXPECTED_ROOT mismatch')
    expect(one(rt,'PKG'),"ROOT/'package'",'controller package root')
    expect(one(rt,'CPY'),"P/'env/miniforge3/envs/convert_nuplan/bin/python'",'C interpreter')
    expect(one(rt,'EPY'),"P/'env/miniforge3/envs/unitraj_cu128/bin/python'",'E interpreter')
    lt=ast.parse(text('package/link_checks.py'));expect(one(lt,'ROOT'),'Path(__file__).resolve().parents[1]','link-check root')
    expect(one(lt,'root'),"ROOT/'synthetic'",'link fixture root')
    # Exact argv expressions, cwd, stdin BODY injection and receipt locations.
    expect(one(bt,'argv'),"[str(P/'env/miniforge3/envs/convert_nuplan/bin/python'),'-B',str(ROOT/'package/supervise_once.py')]",'deployer supervisor argv')
    expect(one(st,'argv'),"[sys.executable,'-B',str(root/'package/remote_run.py')]",'supervisor controller argv')
    remote_main=next(n for n in rt.body if isinstance(n,ast.FunctionDef) and n.name=='main')
    expect(one(remote_main,'argv'),"[str(CPY),'-B',str(PKG/'C/production_entry.py'),'--config',str(PKG/'inputs/ledger_config.json'),'serve']",'test scheduler argv')
    expect(one(rt,'request'),"PKG/'inputs/c_request.json'",'C request location')
    expect(one(rt,'runtimefile'),"ROOT/'reports/E_runtime.json'",'E generated runtime location')
    expect(one(rt,'vr'),"ROOT/'reports/VALIDATED_INDEX.json'",'validated receipt location')
    calls=[]
    checks=[(main,"subprocess.Popen(SSH+[P+'/env/miniforge3/envs/convert_nuplan/bin/python -B -'],stdin=subprocess.PIPE,stdout=out,stderr=err)",'stdin deploy command'),
      (main,"p.communicate(body.encode(),timeout=600)",'rendered BODY stdin'),
      (bt,"subprocess.Popen(argv,stdin=subprocess.DEVNULL,stdout=out,stderr=err,cwd=ROOT,env=env,start_new_session=True)",'supervisor launch'),
      (st,"subprocess.Popen(argv,stdin=subprocess.DEVNULL,stdout=out,stderr=err,cwd=root,env=dict(os.environ),start_new_session=True)",'controller launch'),
      (rt,"execute([CPY,'-B',PKG/'C/index_only_entry.py','--request',request,'--request-sha256',sha(request)],'C_index_only',deadline)",'C index CLI'),
      (rt,"resolve_validated_index(bind(vr),batch_id='train-s02-batch-0006',plan_sha256=cp['sha256'],requested_root=ROOT/'artifact/index')",'accepted index consumer'),
      (rt,"execute([EPY,'-B',PKG/'E/run_dynamic_autobot_sample.py','--plan',runtimefile,'--plan-sha256',sha(runtimefile),'--batch-id','train-s02-batch-0006','--reservation-token',grant['token']],'E_native_autobot',deadline)",'E gate CLI'),
      (rt,"save(ROOT/'reports/FINAL.json',result)",'final result collection'),
      (st,"(root/'CONTROLLER_EXIT.json').open('x')",'OS exit receipt')]
    for tree,source,label in checks:calls.append(has(tree,source,label))
    # Fixed wrapper source expressions contain no independent alternate attempt
    # root. Historical roots live in JSON and are accepted only by exact pointer.
    for rel in ('deploy_once.py','package/remote_run.py','package/supervise_once.py','package/link_checks.py','package/preflight.py','package/frozen_bindings.py'):
        trees=[ast.parse(text(rel))]+([bt] if rel=='deploy_once.py' else [])
        for tree in trees:
            for n in ast.walk(tree):
                if isinstance(n,ast.Constant) and isinstance(n.value,str) and '\n' not in n.value and 'task_D_batch6_index_gate_native_v0_' in n.value:
                    need('task_D_batch6_index_gate_native_v0_6_attempt1' in n.value,'stale wrapper attempt root: '+rel+':'+n.value)
    expected={}
    for role,key in [('CURRENT_ATTEMPT','attempt_paths_exact'),('HISTORICAL_READONLY','historical_readonly_exact')]:
        for e in config[key]:expected[(e['document'],tuple(e['pointer']))]=(e['value'],role)
    observed={};rows=[]
    for p in sorted(package.rglob('*.json')):
        if p.name=='FILES.json':continue
        rel=p.relative_to(package).as_posix()
        for pointer,value in path_leaves(doc('package/'+rel)):
            key=(rel,pointer);need(key in expected,'unregistered JSON path: '+repr(key))
            wanted,role=expected[key];need(value==wanted,'JSON path mismatch: '+repr(key)+' -> '+value)
            if role=='CURRENT_ATTEMPT':need(value==root or value.startswith(root+'/'),'output escaped candidate root')
            observed[key]=value;rows.append({'document':rel,'pointer':list(pointer),'path':value,'role':role})
    need(set(observed)==set(expected),'missing expected path occurrence')
    def resolve(p):
        prefix=root+'/package/';need(p.startswith(prefix),'nonpackage candidate binding: '+p);return package/p[len(prefix):]
    request=doc('package/inputs/c_request.json');policy=doc('package/inputs/SNAPSHOT_POLICY.json')
    graph=closure(request,resolve,policy['target']);snapshot_proof(policy,resolve)
    cfg=doc('package/inputs/ledger_config.json');e=doc('package/inputs/e_runtime_unbound_index.json');batch=e['batches'][0]
    need(cfg['project_root']==root and cfg['ledger_path']==root+'/test.sqlite3','ledger write root mismatch')
    need(cfg['endpoint']==request['endpoint'] and cfg['endpoint']['path']==root+'/s','endpoint mismatch')
    need(request['output_root']==batch['scenario_root']==root+'/artifact/index','C to E index root mismatch')
    need(batch['batch_artifact_root']==root+'/artifact' and batch['writer_output_root']==root+'/autobot_sample','E outputs mismatch')
    need(e['isolation_root']==request['isolation_root']==root,'isolation root mismatch')
    need(e['ledger_config']==request['ledger_config'],'C/E ledger binding mismatch')
    for k in ('ledger_config','formal_plan','read_config'):
        b=e[k];need(sha(resolve(b['path']))==b['sha256'],'E input SHA mismatch: '+k)
    return {'status':'PASS_STATIC_ACTUAL_LAUNCH_CHAIN','root':root,'deployment_root_extracted':deployed,
        'supervisor_file':root+'/package/supervise_once.py','controller_file':root+'/package/remote_run.py',
        'command_expressions':calls,'paths':rows,'snapshot_closure':graph,
        'package_sha256':sha(package/'FILES.json'),'launch_manifest_sha256':sha(home/'LAUNCH_FILES.json'),
        'server_execution':False,'native_C_to_E_run':'NOT_RUN'}
