"""One local delta test. No business entry point is invoked, even with a stand-in."""
import ast,importlib,json,sys,zipfile
from copy import deepcopy
from types import SimpleNamespace,ModuleType
from pathlib import Path
from intake_o import here,root,eq,verified,read
verified(here/'assemble_o.py','a1836fbcf065f651d15c56477c650ee4499367a7a535fae33935076f89b361ca')
from assemble_o import H,load,contract,catalog,folder,pack,edits,patch

def refuse(key,f,reason,typ=ValueError):
    try:f()
    except typ as e:
        eq(key,str(e),reason)
        return
    eq(key,'unexpected acceptance',reason)

def apply(source,record):
    rows=source.splitlines(True)
    eq('base for edit',H(source),record['before'])
    for d in reversed(record['edits']):
        i,j=d['start'],d['end']
        eq('removed line commitment',H(b''.join(rows[i:j])),d['removed_sha256'])
        rows[i:j]=[d['insert'].encode()]
    return b''.join(rows)

def validate(data,expected):
    return all(H(data[k])==expected[k]['sha256'] for k in data) and set(data)==set(expected)

def software(manifest):
    info=json.loads(verified(catalog,manifest))
    verified(pack,info['archive'])
    delta=json.loads(verified(edits,info['edits']))
    verified(patch,info['display_diff'])
    inventory=json.loads(load(157))
    sources=list(inventory['sources'].values())
    plan=load(158)
    lines=plan.decode('utf-8-sig').splitlines()
    for n,word in ((75,'20261006/07/08'),(81,'20261008'),(397,'not a new training release or access permission'),(411,'TO COMPLETE AT SIGNATURE')):
        eq('text L'+str(n),word in lines[n-1],True)
    eq('same independent text',info['registration_text'],H(plan))
    eq('no authority or real paths',[info[k] for k in ('signature_A','permission','approved_deployment','ROOT','REAL_H5','REAL_SHA','prior')],[None]*7)
    names=set(sources[0])-{'registered_scores.py','wfledger/radii.py','wfledger/scoring.py','rehearsal_faults.py'}
    names.update(('dev08_entry.py','boundary08.py','joint08.py'))
    members=info['members']
    with zipfile.ZipFile(pack) as z:
        eq('exact zip readback',z.namelist(),sorted(names))
        data={n:z.read(n) for n in names}
    eq('member versions',validate(data,members),True)
    eq('changed member barred',validate(dict(data,**{'boundary08.py':data['boundary08.py']+b' '}),members),False)
    eq('exact edits',sorted(delta),sorted(['access_io.py','scoring_entries.py','f3_inputs.py',
                                           'boundary08.py','mtr_binding.py','dev08_entry.py','joint08.py']))
    for name in sorted(data):
        b=data[name]
        eq(name+' installed in local tree',(folder/name).read_bytes()==b,True)
        compile(b,name,'exec')
        if name in ('boundary08.py','dev08_entry.py','joint08.py'):
            old=b''
            eq(name+' administrative file',b=={'boundary08.py':load,'dev08_entry.py':read,'joint08.py':read}[name](
                {'boundary08.py':187,'dev08_entry.py':133,'joint08.py':75}[name]),True)
        elif name=='mtr_binding.py':old=read(132)
        else:
            eq(name+' historical pair',sources[0][name],sources[1][name])
            old=(root/next(iter(inventory['sources']))/name).read_bytes()
            eq(name+' source version',H(old),sources[0][name])
        recovered=apply(old,delta[name]) if name in delta else old
        eq(name+' whole reconstruction',recovered==b,True)
    return data

def forbidden(*a,**kw):
    raise RuntimeError('business or external function invoked')

def standins():
    stubs={n:ModuleType(n) for n in ('fcntl','numpy','h5py','cl131','cl131.common','cl131.scoring','cl149_gate')}
    stubs['cl131'].__path__=[]
    stubs['cl131.common'].check_split=forbidden
    stubs['cl131.common'].canonical_json=forbidden
    stubs['cl131.scoring'].H5Truth=type('DummyTruthBase',(),{'__init__':forbidden})
    stubs['cl149_gate'].run_gate=forbidden
    return stubs

def combination(data):
    # Import the actual tree without real nonstandard or host dependencies.
    stubs=standins()
    sys.modules.update(stubs)
    sys.path.insert(0,str(folder))
    importlib.invalidate_caches()
    entry=importlib.import_module('scoring_entries')
    for path in sorted(data):
        if path=='cl807_forward.py':continue
        name=path.removesuffix('.py').replace('/','.').removesuffix('.__init__')
        module=sys.modules.get(name)
        eq(name+' reached by import',getattr(module,'__file__',None) is not None,True)
        eq(name+' resolved only in new PC tree',Path(module.__file__).resolve()==(folder/path).resolve(),True)
    eq('ordinal source not imported','cl807_forward' in sys.modules,False)
    eq('only expected placeholders',[sys.modules[n] is stubs[n] for n in sorted(stubs)],[True]*7)
    b=sys.modules['mtr_binding']
    eq('text regenerated',b.PLAN_SHA,H(load(158)))
    eq('same dev constants',[b.SEED,b.CHECKPOINT,b.FORMAL]==[sys.modules['dev08_entry'].TARGET[k]
       for k in ('seed','checkpoint','formal_index')],True)
    for name in ('ROOT','REAL_H5','REAL_SHA'):
        refuse('unissued '+name,lambda:getattr(b,name),'08 release binding not issued: '+name,ImportError)
    return entry

def fn(data,path,name):
    return next(n for n in ast.parse(data[path]).body if isinstance(n,ast.FunctionDef) and n.name==name)

def named_call(node,name):
    return [n for n in ast.walk(node) if isinstance(n,ast.Call) and ast.unparse(n.func)==name]

def sole(node,name):
    calls=named_call(node,name)
    eq('one call '+name,len(calls),1)
    return calls[0]

def flow(data):
    run=fn(data,'scoring_entries.py','run')
    inputs=fn(data,'f3_inputs.py','assemble')
    main=fn(data,'scoring_entries.py','checked_dev08')
    access=fn(data,'access_io.py','open_access')
    eq('no optional observer',[a.arg for a in run.args.kwonlyargs],['prior'])
    eq('proof required',run.args.kw_defaults,[None])
    for f in (main,run):
        site=next(n for n in f.body if isinstance(n,ast.ImportFrom) and n.module=='mtr_binding')
        eq(f.name+' early binding',[n.name for n in site.names],['ROOT','REAL_H5','REAL_SHA'])
        eq(f.name+' before request or ledger',site.lineno<sole(f,'json_verified' if f is main else 'ledger_from').lineno,True)
    eq('checked wrapper',ast.unparse(sole(main,'run')),"run('f3', json_verified(request_path, request_sha256), prior=prior)")
    def order(body,names):
        return [sole(body,k).lineno for k in names]
    seq=order(run,['BeforeRead','ledger_from','observe08.entry','unlocks','check_preconditions','assemble',
                   'observe08.match','gate.wid_of','observe08.before_open','primary.mkdir','backup.mkdir','open_access','gate.run_gate'])
    eq('mandatory before reservation',seq,sorted(set(seq)))
    seq2=order(inputs,['load_cache_index','observe08.mapping','load_window','ledger.read_predictions'])
    eq('mapping at cache join',seq2,sorted(set(seq2)))
    seq3=[min(n.lineno for n in named_call(access,k)) for k in ('check_split','log_row','os.open')]
    eq('original order to opening',seq3,sorted(set(seq3)))
    eq('mandatory top-level stop',any(isinstance(n,ast.Expr) and n.lineno==seq[8] for n in run.body),True)
    eq('same instance forwarded',"options['observe08'] = observe08" in ast.unparse(run),True)
    eq('assembly receives options','**options' in ast.unparse(sole(run,'assemble')),True)
    eq('C5 original condition', "asm['identities_sha256'] == a1['identities_sha256'] == req['identities_sha256']" in ast.unparse(run),True)
    eq('reader uses exact original key mapping', "reader.get(mapping[wid])" in ast.unparse(run),True)
    eq('only one original F3 invocation',ast.unparse(sole(run,'gate.run_gate')),'gate.run_gate(es, asm, F3Reader())')
    eq('no production CLI',b'__main__' in data['scoring_entries.py'],False)
    eq('no direct score collection',named_call(run,'formal_files.collect'),[])
    # Lift only the new join statements and the pure dict construction. Do NOT invoke run, assemble or checked_dev08.
    create=next(n for n in run.body if isinstance(n,ast.Assign) and ast.unparse(n.targets[0])=='observe08')
    mapping=next(n for n in run.body if isinstance(n,ast.Assign) and ast.unparse(n.targets[0])=='mapping')
    lane1=sole(run,'observe08.entry')
    lane2=sole(inputs,'observe08.mapping')
    lane5=sole(run,'observe08.match')
    close=sole(run,'observe08.before_open')
    eq('exact stage wiring',[ast.unparse(v) for v in (create,lane1,lane2,lane5,close)],
       ['observe08 = BeforeRead(mode, req, prior)','observe08.entry(formal, mtr_binding)',
        'observe08.mapping(ledger, cached)','observe08.match(formal, req, inputs, asm, wid_map, a1, groups)',
        'observe08.before_open(mapping, wid_map, groups)'])
    nodes=[create,ast.Expr(lane1),ast.Expr(lane2),ast.Expr(lane5),mapping,ast.Expr(close)]
    return compile(ast.fix_missing_locations(ast.Module(body=nodes,type_ignores=[])),'<join-only>','exec')

def toy(suite,entry):
    bound=sys.modules['boundary08']
    mod=sys.modules['mtr_binding']
    m=sys.modules['dev08_entry']
    compare=sys.modules['joint08']
    def fake(name):return H(('NO-DATA-'+name).encode())
    keys=['dummy-%05d'%i for i in range(m.TARGET['formal_count'])]
    formal=SimpleNamespace(windows=[dict(window_id=k) for k in keys],sha256=mod.FORMAL,
       header=dict(packing='formal',model=dict(seed=mod.SEED,checkpoint_sha256=mod.CHECKPOINT),
                   cache_sha256=m.TARGET['cache_index']))
    common={k:m.TARGET[k] for k in compare.COMMON}
    v=dict(C1=dict(package=fake('pkg'),registration=mod.PLAN_SHA),
           C2=dict(m.ORIGINAL_CODE,cache_index=m.TARGET['cache_index']),
           C5={name:fake(name) for name in compare.VER['C5']})
    source={k:dict(common,**vs) for k,vs in v.items()}
    source['C2'].update(formal_count=len(keys))
    source['C5'].update(formal_count=len(keys),registered_count=2)
    eq('three independent joins',[bound.file_check(k,source[k],v[k]) for k in ('C1','C2','C5')],['files-only']*3)
    eq('file stage no actual assembly',bound.file_stage(source,v),{k:'files-only' for k in source})
    for key,field in (('C1','package'),('C2','cache_index'),('C5','groups')):
        change=deepcopy(v)
        change[key][field]=fake('other')
        refuse('A wrong '+key,lambda:bound.file_stage(source,change),key+' file '+field)
    prior=dict(source=source,measured=v,ordinal_reference=H(json.dumps(keys,separators=(',',':')).encode()))
    ident=fake('test-only')
    req=dict(split='dev',formal={'sha256':mod.FORMAL},identities_sha256=ident,
             **{k:{'sha256':v['C5'][k]} for k in ('a1','groups','f3_inputs')})
    def row(i):return dict(slot=i,handle='f'+str(i))
    values=dict(mode='f3',req=req,prior=prior,formal=formal,ledger=formal,cached=set(keys),
              inputs=dict(files={k:('unused',v['C5'][k]) for k in m.ROLES},a1=ident),
              asm=dict(eval_list=[row(0),row(1)],identities_sha256=ident),
              wid_map={0:keys[0],1:keys[1]},a1=dict(identities_sha256=ident),
              groups={k:'toy-'+k for k in keys})
    def trial(label,expected,mutate=lambda x:None):
        x=deepcopy(values)
        x.update(BeforeRead=entry.BeforeRead,mtr_binding=mod,
                 gate=SimpleNamespace(wid_of=lambda r:r['handle'],identity=lambda r:r['slot']))
        mutate(x)
        marker=[]
        try:
            exec(suite,x)
            marker.append('dry boundary')
            outcome='joined'
        except ValueError as e:outcome=str(e)
        eq('B '+label,(outcome,marker),(expected,['dry boundary'] if expected=='joined' else []))
        return x
    x=trial('full chain','joined')
    refuse('repeat join',lambda:x['observe08'].before_open(x['mapping'],x['wid_map'],x['groups']),'incomplete or consumed')
    refuse('early crossing',lambda:entry.BeforeRead('f3',req,prior).before_open({}, {}, {}),'incomplete or consumed')
    trial('scope','dev08 f3',lambda t:t.update(mode='score'))
    trial('A only','prior fields',lambda t:t.update(prior=bound.file_stage(source,v)))
    trial('changed request','request f3_inputs',lambda t:t['req']['f3_inputs'].update(sha256=fake('other')))
    trial('C1 observed module drift','C1 export-PLAN_SHA',lambda t:t.update(mtr_binding=SimpleNamespace(
          SEED=mod.SEED,CHECKPOINT=mod.CHECKPOINT,FORMAL=mod.FORMAL,PLAN_SHA=fake('wrong text'))))
    trial('changed C2 independent reference','C2 violations-normalized_digest_mismatches',
          lambda t:t['prior'].update(ordinal_reference=fake('different ordinals')))
    trial('unobserved C5 support','C5 matched-support',
          lambda t:t['prior']['source']['C5'].update(registered_count=1))
    trial('reader key collision','reader map',lambda t:t['asm']['eval_list'][1].update(handle='f0'))
    trial('reader lexical conflict','reader group',lambda t:t['groups'].update({keys[0]:'toy/0'}))
    trial('C5 version drift','C5 different-matched',
          lambda t:t['inputs']['files'].update(matched=('unused',fake('new file'))))

if __name__=='__main__':
    me,plan,ticket,manifest=sys.argv[1:]
    verified(Path(__file__),me)
    try:
        contract(plan,ticket)
        contents=software(manifest)
        entry=combination(contents)
        suite=flow(contents)
        toy(suite,entry)
        verified(catalog,manifest)
        print('PC ASSEMBLY AND TWO STAGES PASS')
    finally:verified(Path(__file__),me)
