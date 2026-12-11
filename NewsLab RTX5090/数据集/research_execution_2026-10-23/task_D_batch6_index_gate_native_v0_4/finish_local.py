"""Local evidence supplement and report generation; never contacts a server."""
import ast,collections,difflib,json,time
from pathlib import Path
from frozen_bindings import sha,closure,snapshot_proof
from budget_inventory import digest,policy_gaps
H=Path(__file__).resolve().parent
R=Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23')
OLD=R/'task_D_batch6_index_gate_native_v0_3'
PKG=H/'package';DEL=H/'delivery'
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def save(p,d):
    with Path(p).open('x',encoding='utf-8') as f:json.dump(d,f,ensure_ascii=False,indent=2,sort_keys=True);f.write('\n')
def bound(p):return {'path':str(p),'sha256':sha(p)}
def lines(p,words):
    return [{'line':i,'text':s} for i,s in enumerate(Path(p).read_text(encoding='utf-8').splitlines(),1) if any(w in s for w in words)]
def main():
    if (H/'HANDOFF.json').exists():raise RuntimeError('handoff already exists')
    inventory=load(PKG/'inputs/BUDGET_INVENTORY.json')
    # Two objects created after the original inventory capture, proven by prior
    # v0.3 run files. Do not drop its empty-but-authoritative ledger due to exit.
    finalp=OLD/'readback_01/files/reports/test_ledger_final.json'
    final=load(finalp);cfgp=OLD/'package/inputs/ledger_config.json';cfg=load(cfgp)
    runp=OLD/'readback_01/files/reports/FINAL.json';run=load(runp)
    launchp=OLD/'readback_01/files/reports/scheduler.launch.json';launch=load(launchp)
    assert not final['reservations'] and not final['artifacts']
    assert launch['config']['sha256']==sha(cfgp)
    inherited_schema=inventory['entries'][0]['schema_sha256']
    inventory['entries'].append({'path':cfg['ledger_path'],'kind':'AUTHORITY','schema_sha256':inherited_schema,
      'metadata_sha256':digest(final['metadata']),'evidence':[bound(finalp),bound(launchp),bound(cfgp)],
      'reason':'Prior v0.3 actual test ledger; authoritative even after its service exit. Observed zero commitments is historical only.'})
    oldrequest=load(OLD/'package/inputs/c_request.json');s=oldrequest['source']['ledger_snapshot']
    inventory['entries'].append({'path':s['path'],'kind':'SNAPSHOT','evidence':[bound(runp),bound(OLD/'package/remote_run.py')],
      'frozen_binding':{'main_sha256':s['sha256'],'evidence':[bound(OLD/'package/inputs/c_request.json'),bound(runp)]},
      'reason':'Prior v0.3 byte-bound source copy (copy+SHA step completed before recorded C call); not a new capacity authority.'})
    save(PKG/'inputs/BUDGET_INVENTORY_EFFECTIVE.json',inventory)
    gaps=policy_gaps(inventory['entries']);save(DEL/'MISSING_BINDINGS_EFFECTIVE.json',gaps)
    assert len(gaps)==37
    save(DEL/'PRIOR_ATTEMPT_OBJECTS.json',{'config':bound(cfgp),'launch':bound(launchp),'final_ledger':bound(finalp),'final_run':bound(runp),
      'additions':inventory['entries'][-2:],'fresh_server_observation':False})
    # Four exact known historical frozen main-file SHAs; all other excluded
    # database byte identities stay unresolved, never inferred from row digests.
    save(DEL/'INVENTORY_READ_MODES.json',{'roles':dict(collections.Counter(e['kind'] for e in inventory['entries'])),
      'file_hash_only':[e for e in inventory['entries'] if 'frozen_binding' in e],
      'live_WAL_aware':[{'path':e['path'],'kind':e['kind'],'mode':'mode=ro;query_only;BEGIN'} for e in inventory['entries'] if e['kind'] in ('AUTHORITY','WORKING_COPY')],
      'missing_count':len(gaps),'immutable_in_budget_collector':False})
    request=load(PKG/'inputs/c_request.json');policy=load(PKG/'inputs/SNAPSHOT_POLICY.json');prefix=policy['target']['path'].rsplit('/',1)[0]+'/package/'
    def resolver(p):
        if not p.startswith(prefix):raise RuntimeError('not packaged: '+p)
        return PKG/p[len(prefix):]
    graph=closure(request,resolver,policy['target']);snapshot_proof(policy,resolver)
    e=load(PKG/'inputs/e_runtime_unbound_index.json');expected=load(PKG/'inputs/autobot_expected.json');sample=load(PKG/'inputs/sample.json')
    assert expected['expected_target_count']==len(expected['expected_training_triplets'])==859
    assert expected['a_sha256']==e['batches'][0]['a_targets']['sha256']
    assert expected['sample_sha256']==e['batches'][0]['sample']['sha256']
    assert expected['read_config_sha256']==e['read_config']['sha256']
    cl=R/'task_CL_v0_51_recovery_prep/C_index_only_b/evidence_b/readback_final/files'
    success=load(cl/'reports/item1_exact_regenerated.json');source_request=load(cl/'config/item1_exact_regenerated.json')
    assert sha(cl/'config/item1_exact_regenerated.json')==success['request']['sha256']
    assert source_request['source']['ledger_snapshot']==policy['original'] and success['pass'] is True
    save(DEL/'ORIGINAL_SNAPSHOT_PROOF_CHAIN.json',{'backup':bound(cl/'reports/source_snapshot.json'),
      'successful_receipt':bound(cl/'reports/item1_exact_regenerated.json'),'original_request':bound(cl/'config/item1_exact_regenerated.json'),
      'request_reference':success['request'],'source':source_request['source']['ledger_snapshot'],
      'local_snapshot_main_available':False,'current_sidecars_observed':False,'historical_mutation_absence_proven':False})
    rows=[
      ('deployment manifest','local package builder','deploy_once rawfiles hash checks',bound(PKG/'FILES.json'),'all payload bytes SHA before write; final manifest refreshed separately'),
      ('full budget','inventory+live df+consistent live SQLite','shared_budget.evaluate via preflight.run',bound(H/'shared_budget.py'),'same four gates before write callback and before reserves; 37 unresolved evidence bindings reject'),
      ('snapshot copy','source_snapshot backup/success records','frozen_bindings.copy_frozen then C immutable original_commit',policy['target'],'hash original before/after; no original sidecar operations; copy not made locally'),
      ('five registry requests','mechanical original requests and record.request edits','C approved_records->generate->original_commit',request['source']['revalidation_registry'],'all five+outer same target SHA; C fresh runtime revalidation not executed'),
      ('C index-only','c_request plan and admission','C index_only_entry.dispatch_index_only',request['plan'],'ISOLATION; full code/ledger_config/source bindings; no recording conversion'),
      ('VALIDATED_INDEX','C runtime index_validation_record','remote_run->resolve_validated_index',{'path':prefix.rsplit('/package/',1)[0]+'/reports/VALIDATED_INDEX.json','sha256':None},'generated only at runtime; path/hash are consumed, not inferred from directory listing'),
      ('E runtime','validated index products + fixed E template','E execute/native_inputs',bound(PKG/'inputs/e_runtime_unbound_index.json'),'4 product bindings generated at runtime from same validated record; E runtime SHA is its own runtime-plan hash, not C plan SHA'),
      ('old-scene readonly allowlist','original source_manifest','E native_inputs before deserialization',e['batches'][0]['readonly_scene_reuse']['source_manifest'],'3532 original scenes, no data copies; source_root exact old recording publication root'),
      ('859 target expectation','frozen A/sample/expected','E build expectations and corrected checker',e['batches'][0]['models']['autobot'],'859 training triplets; 21 expected ego training targets; 24 expected scene sdc mappings; no actual gate run'),
      ('submit and exit','E session.commit/hold and subprocess exit','remote_run finally + supervise_once',bound(PKG/'remote_run.py'),'failure stops; failed tokens preserved; only own test scheduler normal termination; production unchanged check still runtime-only')]
    save(DEL/'STATIC_BINDING_GRAPH.json',{'rows':[{'edge':a,'producer':b,'consumer':c,'binding':d,'relation':f} for a,b,c,d,f in rows],
      'snapshot_edges':graph,'C_SHA':{p.name:sha(p) for p in (PKG/'C').glob('*.py')},'E_SHA':{p.name:sha(p) for p in (PKG/'E').glob('*.py')},
      'runtime_generated':['source_snapshot.sqlite3 (byte copy)','DEPLOYMENT.json','LAUNCH.json','test SQLite/WAL/SHM/socket','C five index files','VALIDATED_INDEX.json','E_runtime.json','E reservation','H5/checker/commit receipts','CONTROLLER_EXIT.json'],
      'expected_not_actual':{'targets':859,'ego_training_targets':21,'scene_sdc':24},'production_authorized':False})
    save(DEL/'STATIC_CALLS.json',{str(p.relative_to(H)):{'sha256':sha(p),'lines':lines(p,words)} for p,words in [
      (H/'deploy_once.py',['run_preflight','deploy_boundary','ROOT.mkdir','Popen']),
      (PKG/'remote_run.py',['def global_gates','copy_frozen','closure(','C_index_only','resolve_validated','products[n]','before_E','client.reserve','E_native','session','SIGTERM']),
      (PKG/'C/index_only_entry.py',['def dispatch_index_only','approved_records','verify_committed_snapshot','aggregate_index_payloads','reserve(','write_reserved_index']),
      (PKG/'C/published_revalidation.py',['def original_commit','sqlite3.connect','standalone']),
      (PKG/'E/run_dynamic_autobot_sample.py',['def execute','def native_inputs','native_inputs(','before_chunk','subprocess.run','session.commit','session.hold'])]})
    save(DEL/'FINALIZATION_INPUTS.json',{'expected_effective_inventory':bound(PKG/'inputs/BUDGET_INVENTORY_EFFECTIVE.json'),
      'next_action':'local-only final static verification and manifest publication; no server permission',
      'tests':bound(H/'tests_run/RESULT.json'),'process':bound(H/'TEST_PROCESS.json')})
    print(json.dumps({'inventory_entries':len(inventory['entries']),'missing':len(gaps),'graph_rows':len(rows),'local_only':True}))
if __name__=='__main__':main()
