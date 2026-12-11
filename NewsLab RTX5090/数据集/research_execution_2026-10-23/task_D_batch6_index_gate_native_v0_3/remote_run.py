"""One finite C-index-only -> native E gate attempt; never production mutation/retry."""
import hashlib,json,os,shutil,signal,sqlite3,subprocess,sys,time,traceback
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1')
EXPECTED_ROOT=P/'isolation/task_D_batch6_index_gate_native_v0_3_attempt1'
PKG=ROOT/'package'
CPY=P/'env/miniforge3/envs/convert_nuplan/bin/python'
EPY=P/'env/miniforge3/envs/unitraj_cu128/bin/python'
PRODCFG=P/'configs/task_C_cross_stage_ledger_v1_0/production.json'
PRODSHA='1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3'
ENV={'CUDA_VISIBLE_DEVICES':'','OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1','MKL_NUM_THREADS':'1',
     'NUMEXPR_NUM_THREADS':'1','VECLIB_MAXIMUM_THREADS':'1','PYTHONDONTWRITEBYTECODE':'1'}
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return h.hexdigest()
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def bind(p):return {'path':str(Path(p).resolve()),'sha256':sha(p)}
def save(p,d):
    with Path(p).open('x',encoding='utf-8') as f:json.dump(d,f,ensure_ascii=False,sort_keys=True,indent=2,default=str);f.write('\n')
def ident(pid):
    try:
        raw=Path('/proc',str(pid),'stat').read_text();a=raw.rsplit(')',1)[1].split()
        argv=Path('/proc',str(pid),'cmdline').read_bytes().replace(b'\0',b' ').decode()
        return {'pid':pid,'start_ticks':int(a[19]),'ppid':int(a[1]),'pgid':int(a[2]),'sid':int(a[3]),'tty_nr':int(a[4]),'cmdline':argv}
    except FileNotFoundError:return None
def dbrows(path):
    c=sqlite3.connect(Path(path).as_uri()+'?mode=ro',uri=True);c.row_factory=sqlite3.Row
    c.execute('PRAGMA query_only=ON');c.execute('BEGIN')
    try:return {t:[dict(r) for r in c.execute('SELECT * FROM '+t+' ORDER BY rowid')] for t in ('reservations','artifacts','events','budgets','metadata')}
    except sqlite3.Error as exc:raise RuntimeError('ledger query failed: '+str(path)+': '+str(exc)) from exc
    finally:c.close()
def digest(d):return hashlib.sha256(json.dumps(d,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def prod_snapshot():
    assert sha(PRODCFG)==PRODSHA
    cfg=load(PRODCFG);data=dbrows(cfg['ledger_path'])
    return {'business_sha256':digest(data),'counts':{k:len(v) for k,v in data.items()},
      'unsettled':[r for r in data['reservations'] if r['state'] in ('ACTIVE','HELD')],
      'process':ident(893054),'config_sha256':PRODSHA,'endpoint':cfg['endpoint'],
      'server_ns':time.time_ns(),'free_bytes':shutil.disk_usage(P).free}
def global_gates(label,future_by_stage,next_by_stage):
    from budget_inventory import collect,read_database,digest as inv_digest
    cfg=load(PRODCFG);inventory=load(PKG/'inputs/BUDGET_INVENTORY.json');entries=inventory['entries']
    observed=[cfg['ledger_path']]+[str(p) for p in sorted((P/'isolation').glob('**/*.sqlite3'))]
    testcfg=load(PKG/'inputs/ledger_config.json');testdb=Path(testcfg['ledger_path'])
    if testdb.exists():
        d=read_database(testdb);meta={r['key']:r['value'] for r in d['metadata']};actual=json.loads(meta['config_json'])
        # Exact unchanged v1.2 LedgerScheduler._config_identity fields.
        expected={k:testcfg[k] for k in ('project_root','reserve_free_bytes','budgets','legacy_committed')}
        assert actual==expected,'new test ledger persisted config differs from bound config'
        entries.append({'path':str(testdb),'kind':'AUTHORITY','schema_sha256':entries[0]['schema_sha256'],
          'metadata_sha256':inv_digest(d['metadata']),'evidence':[bind(PKG/'inputs/ledger_config.json')],
          'reason':'This attempt exact bound test config; all newly allocated test obligations counted.'})
    snapshot=ROOT/'source_snapshot.sqlite3'
    if snapshot.exists():
        old=next(e for e in entries if e['path']==str(P/'isolation/cl51b_idx_a1/source_snapshot.sqlite3'))
        assert sha(snapshot)==load(PKG/'inputs/c_request.json')['source']['ledger_snapshot']['sha256']
        entries.append({**old,'path':str(snapshot),'reason':'Byte-identical source snapshot, not a new authority; original backup provenance retained.'})
    sums=collect(entries,observed)
    all_r={r['token']:r for r in sums['reservations']};all_a={a['artifact_id']:a for a in sums['artifacts']}
    ledgers=sums['inventory'];inflight=sums['unwritten']
    free=shutil.disk_usage(P).free;future=sum(future_by_stage.values());nxt=sum(next_by_stage.values())
    gates={'realtime':free-inflight-nxt>=4000000000000,'completion':free-inflight-future>=4000000000000}
    stages={}
    for st,b in cfg['budgets'].items():
        committed=sum(a['actual_allocated_bytes'] for a in all_a.values() if a['stage']==st)
        reserved=sum(r['reserved_bytes'] for r in all_r.values() if r['stage']==st and r['state'] in ('ACTIVE','HELD'))
        base=committed+reserved+b['fixed_overhead_bytes']
        stages[st]={'committed':committed,'reserved':reserved,'fixed':b['fixed_overhead_bytes'],'cap':b['cap_bytes'],
          'future':future_by_stage.get(st,0),'next':next_by_stage.get(st,0),
          'completion_pass':base+future_by_stage.get(st,0)<=b['cap_bytes'],
          'next_pass':base+next_by_stage.get(st,0)<=b['cap_bytes']}
    result={'server_ns':time.time_ns(),'free':free,'all_unique_unwritten':inflight,'future':future,'next':nxt,
      'projected_realtime_free':free-inflight-nxt,'projected_completion_free':free-inflight-future,
      'gates':gates,'stages':stages,'ledgers':ledgers,'dedup':'Audited copy provenance and exact frozen inherited rows; unexplained duplicate authority IDs reject.'}
    save(ROOT/'reports'/('budget_'+label+'.json'),result)
    assert all(gates.values()) and all(s['completion_pass'] and s['next_pass'] for s in stages.values()),'four budget gates rejected'
    return result
def execute(argv,label,deadline):
    start=time.time_ns();out=ROOT/'reports'/(label+'.stdout');err=ROOT/'reports'/(label+'.stderr')
    with out.open('xb') as fo,err.open('xb') as fe:
        proc=subprocess.Popen([str(v) for v in argv],stdin=subprocess.DEVNULL,stdout=fo,stderr=fe,cwd=ROOT/'work',env=dict(os.environ),start_new_session=True)
        identity=ident(proc.pid);save(ROOT/'reports'/(label+'.launch.json'),{'argv':[str(v) for v in argv],'identity':identity,'start_ns':start})
        try:code=proc.wait(timeout=max(0.1,deadline-time.monotonic()))
        except subprocess.TimeoutExpired:
            save(ROOT/'reports'/(label+'.timeout.json'),{'identity_now':ident(proc.pid),'original_identity':identity,'no_signal_sent':True})
            raise RuntimeError('TIMEOUT_STILL_RUNNING_NO_KILL:'+label)
    receipt={'argv':[str(v) for v in argv],'exit_code':code,'start_ns':start,'finish_ns':time.time_ns(),'identity':identity,
       'stdout':bind(out),'stderr':bind(err)}
    save(ROOT/'reports'/(label+'.receipt.json'),receipt)
    if code!=0:raise RuntimeError('CLI_FAILED:'+label+':exit='+str(code)+':'+err.read_text(errors='replace')[-1200:])
    return load(out),receipt
def physical_total():
    return sum(p.lstat().st_blocks*512 for p in [ROOT,*ROOT.rglob('*')])
def main():
    assert ROOT==EXPECTED_ROOT and Path(sys.executable).resolve()==CPY.resolve()
    started=time.time_ns();deadline=time.monotonic()+3600
    result={'status':'STOPPED','production_authorized':False,'scope':'ISOLATION_NEW_INDEX_TO_NATIVE_AUTOBOT_ONLY','started_ns':started}
    svc=None;svc_id=None;cfg=load(PKG/'inputs/ledger_config.json');worker_timeout=False
    before=None
    os.environ.update(ENV)
    for n in ('reports','work','artifact'):(ROOT/n).mkdir()
    for n in ('tmp','cache','mpl','home'):(ROOT/'work'/n).mkdir()
    os.environ.update(TMPDIR=str(ROOT/'work/tmp'),TMP=str(ROOT/'work/tmp'),TEMP=str(ROOT/'work/tmp'),
      XDG_CACHE_HOME=str(ROOT/'work/cache'),MPLCONFIGDIR=str(ROOT/'work/mpl'),HOME=str(ROOT/'work/home'),NUMBA_CACHE_DIR=str(ROOT/'work/cache'))
    try:
        gpu=subprocess.run(['nvidia-smi'],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=30,check=True)
        save(ROOT/'reports/nvidia.json',{'stdout':gpu.stdout,'stderr':gpu.stderr,'exit_code':gpu.returncode})
        for rel,h in load(PKG/'FILES.json').items():assert sha(PKG/rel)==h,rel
        before=prod_snapshot();save(ROOT/'reports/production_before.json',before)
        assert before['process']['start_ticks']==629264735
        assert {r['token'] for r in before['unsettled']}=={'973eb53b534e4845af2ae608751484f2','0c32815340eb493787ceeb2b2bb9c852'}
        assert all(r['state']=='HELD' for r in before['unsettled'])
        budget=load(PKG/'inputs/BUDGET.json');metadata=budget['metadata_runtime_code_logs_ledger_allowance_bytes'];eres=budget['E_reservation_bytes'];imax=budget['index_maximum_reserved_bytes']
        global_gates('before_index',{'scenes':imax+metadata,'autobot_h5':eres},{'scenes':imax})
        # Isolated link fixtures only, before any index reservation.
        result['link_checks'],_=execute([EPY,'-B',PKG/'link_checks.py'],'link_checks',deadline)
        source=P/'isolation/cl51b_idx_a1/source_snapshot.sqlite3'
        want=load(PKG/'inputs/c_request.json')['source']['ledger_snapshot']['sha256']
        assert sha(source)==want and not (ROOT/'source_snapshot.sqlite3').exists()
        shutil.copyfile(source,ROOT/'source_snapshot.sqlite3');assert sha(ROOT/'source_snapshot.sqlite3')==want
        # No production records are imported into the empty test ledger.
        argv=[str(CPY),'-B',str(PKG/'C/production_entry.py'),'--config',str(PKG/'inputs/ledger_config.json'),'serve']
        so=(ROOT/'reports/scheduler.stdout').open('xb');se=(ROOT/'reports/scheduler.stderr').open('xb')
        svc=subprocess.Popen(argv,stdin=subprocess.DEVNULL,stdout=so,stderr=se,cwd=ROOT/'work',env=dict(os.environ),start_new_session=True)
        svc_id=ident(svc.pid);save(ROOT/'reports/scheduler.launch.json',{'identity':svc_id,'argv':argv,'config':bind(PKG/'inputs/ledger_config.json'),'endpoint':cfg['endpoint']})
        for _ in range(100):
            if Path(cfg['endpoint']['path']).exists():break
            if svc.poll() is not None:raise RuntimeError('test scheduler exited before ready')
            time.sleep(.1)
        else:raise RuntimeError('test scheduler readiness timeout')
        sys.path.insert(0,str(PKG/'C'))
        from ledger_client import LedgerClient
        from index_publisher import resolve_validated_index
        from reservation_semantics_v1 import reservation_for_logical_limit
        client=LedgerClient(cfg['endpoint']);st=client.status();assert not st['reservations']
        openers={}
        for p in (cfg['ledger_path'],cfg['ledger_path']+'-wal',cfg['ledger_path']+'-shm',cfg['endpoint']['path']):
            x=subprocess.run(['fuser',p],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=30)
            ids=set(x.stdout.split());assert ids=={str(svc.pid)},(p,ids)
            openers[p]={'exit_code':x.returncode,'pids':sorted(ids)}
        save(ROOT/'reports/test_unique_writer.json',openers)
        request=PKG/'inputs/c_request.json'
        index,ireceipt=execute([CPY,'-B',PKG/'C/index_only_entry.py','--request',request,'--request-sha256',sha(request)],'C_index_only',deadline)
        assert index['new_recording_reservations']==0
        vr=ROOT/'reports/VALIDATED_INDEX.json';save(vr,index['index_validation_record'])
        cp=load(request)['plan'];validated=resolve_validated_index(bind(vr),batch_id='train-s02-batch-0006',plan_sha256=cp['sha256'],requested_root=ROOT/'artifact/index')
        assert all(r['state']=='COMMITTED' for r in client.status()['reservations'])
        result['index']={'result':index,'receipt':ireceipt,'validated_record':bind(vr)}
        save(ROOT/'reports/INDEX_COMPLETE.json',result['index'])
        print('INDEX_COMPLETE '+json.dumps({'committed_bytes':index['committed_bytes'],'new_recording_reservations':0}),flush=True)
        runtime=load(PKG/'inputs/e_runtime_unbound_index.json');batch=runtime['batches'][0]
        products=validated['products']
        for k,n in [('scene_manifest','scene_manifest.json'),('conversion_binding','conversion_binding.json'),('dataset_mapping','dataset_mapping.pkl'),('batch_index','production_manifest.json')]:batch[k]=products[n]
        assert sha(Path(batch['readonly_scene_reuse']['source_manifest']['path']))==batch['readonly_scene_reuse']['source_manifest']['sha256']
        runtimefile=ROOT/'reports/E_runtime.json';save(runtimefile,runtime)
        global_gates('before_E',{'scenes':metadata,'autobot_h5':eres},{'autobot_h5':eres})
        size=reservation_for_logical_limit(logical_limit_bytes=batch['logical_limit_bytes']).as_dict();assert size['reservation_bytes']==eres
        grant=client.reserve(task_id='D-b6-native-v03-AutoBot-once',stage='autobot_h5',component='autobot_frozen_sample',output_root=batch['writer_output_root'],bytes_requested=eres)
        save(ROOT/'reports/E_reservation.json',grant)
        er,ereceipt=execute([EPY,'-B',PKG/'E/run_dynamic_autobot_sample.py','--plan',runtimefile,'--plan-sha256',sha(runtimefile),
           '--batch-id','train-s02-batch-0006','--reservation-token',grant['token']],'E_native_autobot',deadline)
        assert er['status']=='PASS' and er['plan_sha256']==sha(runtimefile)
        result['E']={'result':er,'receipt':ereceipt,'runtime':bind(runtimefile),'same_index_validation_record':bind(vr)}
        result['status']='ISOLATION_INDEX_TO_NATIVE_AUTOBOT_PASS'
    except BaseException as exc:
        worker_timeout='TIMEOUT_STILL_RUNNING' in str(exc)
        result.update(error=type(exc).__name__+': '+str(exc),traceback=traceback.format_exc(),worker_timeout=worker_timeout)
    finally:
        if svc is not None:
            try:
                data=dbrows(cfg['ledger_path']);save(ROOT/'reports/test_ledger_final.json',data)
                result['test_reservations']=data['reservations'];result['test_artifacts']=data['artifacts']
                active=[r for r in data['reservations'] if r['state']=='ACTIVE']
                now=ident(svc.pid)
                if not worker_timeout and svc.poll() is None and now and now['start_ticks']==svc_id['start_ticks'] and str(PKG/'inputs/ledger_config.json') in now['cmdline']:
                    # Stop own service only after the synchronous worker exited; failed tokens stay unchanged.
                    svc.send_signal(signal.SIGTERM)
                    try:svc.wait(timeout=15)
                    except subprocess.TimeoutExpired:result['scheduler_stop']='SIGNAL_SENT_STILL_LIVE_NO_RETRY'
                result['scheduler']={'original':svc_id,'last_observed':now,'exit_code':svc.poll(),'active_remaining':len(active),'failed_tokens_not_closed':True}
            except Exception as exc:result['scheduler_final_error']=str(exc)
        try:
            after=prod_snapshot();save(ROOT/'reports/production_after.json',after)
            result['production_records_unchanged']=before is not None and before['business_sha256']==after['business_sha256'] and before['counts']==after['counts']
            if not result['production_records_unchanged']:result['status']='STOPPED_PRODUCTION_READBACK_MISMATCH'
        except Exception as exc:result['production_after_error']=str(exc);result['status']='STOPPED_PRODUCTION_READBACK_UNAVAILABLE'
        result.update(finished_ns=time.time_ns(),test_allocated_bytes=physical_total(),no_scene_conversion=True,no_original_scene_reservation=True,no_production_write=True,no_retries=True,no_failed_token_cleanup=True)
        if result['test_allocated_bytes']>4294967296:result['status']='STOPPED_TEST_CAP_EXCEEDED'
        save(ROOT/'reports/FINAL.json',result)
        print(json.dumps({'status':result['status'],'error':result.get('error'),'production_records_unchanged':result.get('production_records_unchanged')}),flush=True)
    return 0 if result['status']=='ISOLATION_INDEX_TO_NATIVE_AUTOBOT_PASS' else 1
if __name__=='__main__':raise SystemExit(main())
