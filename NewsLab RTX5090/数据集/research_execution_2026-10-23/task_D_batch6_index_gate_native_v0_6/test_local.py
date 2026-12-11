"""Local synthetic verification. No SSH, scheduler, RPC, SDK or H5 execution."""
import ast,copy,hashlib,importlib,json,sqlite3,sys,time,traceback
from pathlib import Path
from budget_inventory import collect as actual_collect,read_database,digest,frozen_content,InventoryRejected,registration_from_bytes,policy_gaps
from shared_budget import evaluate,deploy_boundary,BudgetRejected,FLOOR
from frozen_bindings import sha,closure,closure_documents,BindingRejected,snapshot_proof
H=Path(__file__).resolve().parent
ROOT=H/sys.argv[1]/'tests_run';RESULTS=[]
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def write(p,d):
    with Path(p).open('x',encoding='utf-8') as f:json.dump(d,f,indent=2,ensure_ascii=False);f.write('\n')
def registered(entries):
    raw=json.dumps({'entries':entries},sort_keys=True).encode()
    return registration_from_bytes(raw,hashlib.sha256(raw).hexdigest())
def collect(entries,observed_paths,reader=read_database,registration=None):
    # Tests pin each synthetic inventory before invoking the real collector.
    return actual_collect(entries,observed_paths,registration=registration or registered(entries),reader=reader)
def case(name,fn):
    started=time.time_ns()
    try:result=fn();error=None;passed=True
    except BaseException:error=traceback.format_exc();result=None;passed=False
    item={'case':name,'passed':passed,'result':result,'error':error,'start_ns':started,'finish_ns':time.time_ns()}
    RESULTS.append(item);write(ROOT/(name+'.json'),item)
    print(json.dumps({'case':name,'passed':passed,'error':error}),flush=True)
def rejects(call,exc,fragment):
    try:call()
    except exc as e:
        assert fragment in str(e),(fragment,str(e));return {'type':type(e).__name__,'message':str(e)}
    raise AssertionError('expected rejection did not occur')
def db(name,thin=False):
    p=ROOT/(name+'.sqlite3');c=sqlite3.connect(p)
    c.execute('CREATE TABLE metadata(key TEXT,value TEXT)');c.execute("INSERT INTO metadata VALUES('fixture','synthetic')")
    c.execute('CREATE TABLE events(kind TEXT,task_id TEXT,payload_json TEXT)')
    if not thin:
        c.execute('CREATE TABLE reservations(token TEXT,stage TEXT,state TEXT,reserved_bytes INTEGER,actual_written_bytes INTEGER,task_id TEXT,output_root TEXT)')
        c.execute('CREATE TABLE artifacts(artifact_id TEXT,stage TEXT,actual_allocated_bytes INTEGER,source TEXT,task_id TEXT,path TEXT,sha256 TEXT)')
        c.execute('CREATE TABLE budgets(stage TEXT,cap INTEGER)')
        c.execute('INSERT INTO reservations VALUES(?,?,?,?,?,?,?)',(name,'scenes','HELD',8192,4096,'task-'+name,'root-'+name))
    c.commit();c.close();return p
def entry(p,kind='AUTHORITY'):
    d=read_database(p)
    e={'path':str(p),'kind':kind,'schema_sha256':digest(d['schema']),'metadata_sha256':digest(d['metadata']),
      'frozen_content_sha256':digest(frozen_content(d)),'reason':'controlled synthetic fixture','evidence':[{'local_fixture':str(p)}]}
    if kind in ('SNAPSHOT','MUTATION_FIXTURE','NON_CAPACITY_CONTROL'):
        e['frozen_binding']={'main_sha256':sha(p),'evidence':[{'fixture_created_and_closed':True}]}
    return e
def main():
    ROOT.mkdir()
    a=db('authority');ae=entry(a)
    def live_count():
        out=collect([ae],[str(a)]);assert out['unwritten']==4096;return {'inputs':[ae],'actual':out}
    case('authority_counts_unwritten',live_count)
    def exited():
        e={**ae,'service_exited':True};out=collect([e],[str(a)]);assert out['unwritten']==4096;return out
    case('exited_service_still_counts',exited)
    s=db('frozen');se=entry(s,'SNAPSHOT')
    def frozen_no_mutation():
        before={p.name:sha(p) for p in ROOT.iterdir() if p.is_file()}
        calls=[]
        def live_reader(p):calls.append(p);return read_database(p)
        out=collect([ae,se],[str(a),str(s)],reader=live_reader)
        after={p.name:sha(p) for p in ROOT.iterdir() if p.is_file()}
        assert before==after and calls==[str(a)] and out['unwritten']==4096
        return {'before':before,'after':after,'sqlite_calls':calls,'actual':out}
    case('frozen_file_hash_only_no_directory_change',frozen_no_mutation)
    n=db('noncapacity',True);ne=entry(n,'NON_CAPACITY_CONTROL')
    case('known_noncapacity_no_sqlite',lambda:collect([ne],[str(n)],reader=lambda _:(_ for _ in ()).throw(AssertionError('must not connect'))))
    case('unknown_path_rejected_before_read',lambda:rejects(lambda:collect([ae],[str(a),str(n)],reader=lambda _:(_ for _ in ()).throw(AssertionError('read occurred'))),InventoryRejected,'inventory set mismatch'))
    case('missing_authority_schema_reject',lambda:rejects(lambda:collect([entry(n)],[str(n)]),InventoryRejected,'missing required schema'))
    nohash={k:v for k,v in se.items() if k!='frozen_binding'}
    nohash_registration=registered([nohash])
    def registered_nohash():
        out=collect([nohash],[str(s)],registration=nohash_registration,reader=lambda _:(_ for _ in ()).throw(AssertionError('excluded SQLite opened')))
        assert out['unwritten']==0 and out['inventory'][0]['current_business_content_verified'] is False
        assert out['inventory'][0]['main_sha256_checked'] is None
        return {'entry':nohash,'registered':nohash_registration,'actual':out}
    case('registered_exclusion_without_byte_hash_accepted',registered_nohash)
    def changed_classification(field):
        changed=copy.deepcopy(nohash)
        if field=='kind':changed['kind']='NON_CAPACITY_CONTROL'
        elif field=='evidence':changed['evidence']=[]
        else:changed['path']=str(ROOT/'unregistered.sqlite3')
        return rejects(lambda:collect([changed],[changed['path']],registration=nohash_registration),InventoryRejected,'registered classification rejected BEFORE opening SQLite')
    for field in ('kind','evidence','path'):
        case('registered_'+field+'_change_reject',lambda f=field:changed_classification(f))
    def existing_sha_changed():
        p=db('bound_byte');e=entry(p,'SNAPSHOT');reg=registered([e])
        c=sqlite3.connect(p);c.execute('UPDATE reservations SET actual_written_bytes=0');c.commit();c.close()
        return rejects(lambda:collect([e],[str(p)],registration=reg),InventoryRejected,'frozen main-file binding changed')
    case('existing_byte_SHA_change_reject',existing_sha_changed)
    def file_sha_mismatch():
        raw=json.dumps({'entries':[nohash]}).encode()
        return rejects(lambda:registration_from_bytes(raw),InventoryRejected,'registered inventory file SHA mismatch')
    case('whole_registered_inventory_SHA_reject',file_sha_mismatch)
    def alias_conflict():
        import os
        p=ROOT/'authority_alias.sqlite3';os.link(a,p)
        alias=entry(p,'SNAPSHOT')
        return rejects(lambda:collect([ae,alias],[str(a),str(p)]),InventoryRejected,'identity/alias conflict')
    case('live_exclusion_hardlink_alias_reject',alias_conflict)
    case('duplicate_authority_reject',lambda:rejects(lambda:collect([ae,ae],[str(a)],registration=registered([ae])),InventoryRejected,'duplicate inventory path'))
    def inherited():
        b=db('work');c=sqlite3.connect(b);r=read_database(a)['reservations'][0]
        c.execute('INSERT INTO reservations VALUES(?,?,?,?,?,?,?)',tuple(r.values()));c.commit();c.close()
        e=entry(b,'WORKING_COPY');e['excluded_reservations']={r['token']:digest(r)}
        out=collect([ae,e],[str(a),str(b)]);assert out['unwritten']==8192
        c=sqlite3.connect(b);c.execute('UPDATE reservations SET actual_written_bytes=0 WHERE token=?',(r['token'],));c.commit();c.close()
        failure=rejects(lambda:collect([ae,e],[str(a),str(b)]),InventoryRejected,'inherited reservation changed')
        return {'accepted':out,'mutated_rejection':failure}
    case('exact_inherited_exclusion_and_mutation_reject',inherited)
    def wal_visible():
        p=db('wal_live');c=sqlite3.connect(p);c.execute('PRAGMA journal_mode=WAL');c.execute('PRAGMA wal_autocheckpoint=0')
        # Main file still has 4096 actual; new committed WAL changes it to zero.
        main_before=sha(p);c.execute("UPDATE reservations SET actual_written_bytes=0");c.commit()
        assert Path(str(p)+'-wal').stat().st_size>0
        main_after=sha(p);assert main_before==main_after
        e=entry(p);out=collect([e],[str(p)]);assert out['unwritten']==8192
        raw={'main_before':main_before,'main_after':main_after,'wal_bytes':Path(str(p)+'-wal').stat().st_size,'actual':out}
        # Preserve the observed WAL bytes as evidence; connection close may checkpoint.
        for suffix in ('-wal','-shm'):
            file=Path(str(p)+suffix)
            with (ROOT/('observed_wal_live'+suffix+'.bin')).open('xb') as dest:dest.write(file.read_bytes())
        c.close();return raw
    case('uncheckpointed_committed_WAL_visible',wal_visible)
    def original_commit_twice():
        p=db('original');c=sqlite3.connect(p)
        c.execute('UPDATE reservations SET state=?,actual_written_bytes=?',('COMMITTED',4096))
        source={'token':'original','artifact_id':'art-original','task_id':'task-original','output_root':'root-original','committed_bytes':4096,'old_tree_sha256':'a'*64}
        c.execute('INSERT INTO artifacts VALUES(?,?,?,?,?,?,?)',('art-original','scenes',4096,'PRODUCTION_COMMIT','task-original','root-original','a'*64))
        event={'token':'original','artifact_id':'art-original','actual_allocated_bytes':4096}
        c.execute('INSERT INTO events VALUES(?,?,?)',('reservation_committed','task-original',json.dumps(event)));c.commit();c.close()
        e=entry(p,'SNAPSHOT');b={'path':str(p),'sha256':sha(p)}
        before={q.name:sha(q) for q in ROOT.iterdir() if q.is_file()}
        sys.path.insert(0,str(H/'package/C'));mod=importlib.import_module('published_revalidation')
        collect([e],[str(p)]);mod.original_commit(b,source);mod.original_commit(b,source)
        after={q.name:sha(q) for q in ROOT.iterdir() if q.is_file()}
        assert before==after
        return {'actual_function':str(Path(mod.__file__))+'::original_commit','module_sha256':sha(mod.__file__),
          'calls':2,'source':source,'snapshot':b,'before':before,'after':after}
    case('actual_unchanged_C_original_commit_twice',original_commit_twice)
    def C_snapshot_missing_SHA():
        from published_revalidation import original_commit
        origin=load(ROOT/'actual_unchanged_C_original_commit_twice.json')['result']['source']
        return rejects(lambda:original_commit({'path':str(ROOT/'original.sqlite3')},origin),KeyError,'sha256')
    case('actual_C_source_missing_SHA_reject',C_snapshot_missing_SHA)
    def C_snapshot_bad_SHA():
        from published_revalidation import original_commit
        from index_payloads import IndexRejected
        origin=load(ROOT/'actual_unchanged_C_original_commit_twice.json')['result']['source']
        return rejects(lambda:original_commit({'path':str(ROOT/'original.sqlite3'),'sha256':'0'*64},origin),IndexRejected,'hash mismatch')
    case('actual_C_source_bad_SHA_reject',C_snapshot_bad_SHA)
    req=load(H/'package/inputs/c_request.json');target=load(H/'package/inputs/SNAPSHOT_POLICY.json')['target']
    prefix=target['path'].rsplit('/',1)[0]+'/package/'
    def resolver(p):
        assert p.startswith(prefix);return H/'package'/p[len(prefix):]
    case('actual_candidate_six_snapshot_references',lambda:closure(req,resolver,target))
    def document_loader(b):
        p=resolver(b['path']);assert sha(p)==b['sha256'];return load(p)
    def mutate_reference(batch,field):
        # Load real candidate graphs, then mutate the requested inner binding.
        # Hashes are deliberately ignored only by this injected document loader;
        # closure must still independently reject old/mismatched snapshot content.
        def loader(b):
            d=document_loader(b)
            if b['path'].endswith('/request-%d.json'%batch):d['ledger_snapshot'][field]='old/path' if field=='path' else '0'*64
            return d
        return rejects(lambda:closure_documents(req,loader,target),BindingRejected,'stale/mismatched inner snapshot')
    for batch in range(2,7):
        for field in ('path','sha256'):case('registry_%d_%s_reject'%(batch,field),lambda b=batch,f=field:mutate_reference(b,f))
    def bad_outer():
        d=copy.deepcopy(req);d['source']['ledger_snapshot']['path']='old/path'
        return rejects(lambda:closure(d,resolver,target),BindingRejected,'outer snapshot')
    case('outer_old_snapshot_reject',bad_outer)
    def bad_hash():
        d=copy.deepcopy(req);d['plan']['sha256']='0'*64
        return rejects(lambda:closure(d,resolver,target),BindingRejected,'content binding')
    case('plan_file_hash_mismatch_reject',bad_hash)
    sums={'unwritten':100,'reservations':[],'artifacts':[],'inventory':[]}
    cfg={'reserve_free_bytes':FLOOR,'budgets':{'scenes':{'cap_bytes':1000,'fixed_overhead_bytes':10}}}
    def budget_case(kind):
        free=FLOOR+10000;future={'scenes':100};nxt={'scenes':50};config=copy.deepcopy(cfg);calls=[]
        if kind=='realtime':free=FLOOR+175;future={'scenes':50};nxt={'scenes':100}
        if kind=='completion':free=FLOOR+175
        if kind=='stage_completion':config['budgets']['scenes']['cap_bytes']=75
        if kind=='stage_next':config['budgets']['scenes']['cap_bytes']=75;future={'scenes':50};nxt={'scenes':100}
        result=evaluate(sums,config,free,future,nxt)
        def write_boundary(payload,budget):calls.append({'payload':payload,'budget':budget});return {'actual_call_count':len(calls)}
        payload={'files':{'synthetic':'sha'},'root':'SYNTHETIC_ONLY'}
        if kind=='positive':
            returned=deploy_boundary(lambda:result,write_boundary,payload);assert len(calls)==1 and calls[0]['payload']==payload
        else:
            returned=rejects(lambda:deploy_boundary(lambda:result,write_boundary,payload),BudgetRejected,'four budget gates');assert not calls
        return {'input':{'sums':sums,'cfg':config,'free':free,'future':future,'next':nxt},'computed':result,'calls':calls,'returned':returned}
    for kind in ('positive','realtime','completion','stage_completion','stage_next'):
        case('deployment_boundary_'+kind,lambda k=kind:budget_case(k))
    def equality():
        out=evaluate(sums,cfg,FLOOR+200,{'scenes':100},{'scenes':100});assert out['passed'];return out
    case('exact_4TB_equal_passes',equality)
    def bindings():
        files=load(H/'package/FILES.json')
        for rel,h in files.items():assert sha(H/'package'/rel)==h,rel
        for directory,record in [('C',req),('E',load(H/'package/inputs/e_runtime_unbound_index.json'))]:
            for name,h in record['code_sha256'].items():assert sha(H/'package'/directory/name)==h
        e=load(H/'package/inputs/e_runtime_unbound_index.json');batch=e['batches'][0]
        for field in ('a_targets','sample','identities'):
            b=batch[field];assert sha(resolver(b['path']))==b['sha256']
        expected=load(resolver(batch['models']['autobot']['path']))
        return {'C_codes':len(req['code_sha256']),'E_codes':len(e['code_sha256']),
          'mode_C':req['mode'],'mode_E':e['mode'],'expected_keys':list(expected),'source_reuse':batch['readonly_scene_reuse']}
    case('C_E_and_frozen_input_binding_regression',bindings)
    def syntax_and_flow():
        for p in [*H.glob('*.py'),*H.joinpath('package').glob('*.py')]:ast.parse(p.read_text(encoding='utf-8'),filename=str(p))
        text=(H/'deploy_once.py').read_text(encoding='utf-8');tree=ast.parse(text)
        body=next(n.value.value for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='BODY' for t in n.targets))
        body=body.replace('__ROOT__',repr('/synthetic')).replace('__PAYLOAD__','{}').replace('__FUTURE__','0')
        parsed=ast.parse(body)
        writer=next(n for n in parsed.body if isinstance(n,ast.FunctionDef) and n.name=='write_deployment')
        # All root mkdir/actual file writes and Popen launch live only in callback.
        assert 'ROOT.mkdir()' in ast.get_source_segment(body,writer)
        assert 'subprocess.Popen' in ast.get_source_segment(body,writer)
        last=parsed.body[-1];assert isinstance(last,ast.Expr) and isinstance(last.value,ast.Call) and last.value.func.id=='deploy_boundary'
        remote=(H/'package/remote_run.py').read_text(encoding='utf-8')
        assert 'from preflight import run' in remote and 'from shared_budget import deploy_boundary' in body
        return {'body_parsed':True,'write_callback_lineno':writer.lineno,'final_call':'deploy_boundary',
          'shared_evaluate_module_sha256':sha(H/'package/shared_budget.py'),'no_server_code_executed':True}
    case('deployment_stdin_static_write_order',syntax_and_flow)
    status={'status':'PASS_LOCAL_SYNTHETIC_ONLY' if all(x['passed'] for x in RESULTS) else 'LOCAL_TEST_FAILURE',
      'cases':len(RESULTS),'passed':sum(x['passed'] for x in RESULTS),'results':RESULTS,
      'RPC_SDK_H5_executed':False,'server_connections':0,'production_authorized':False}
    write(ROOT/'RESULT.json',status)
    return 0 if status['passed']==status['cases'] else 1
if __name__=='__main__':raise SystemExit(main())
