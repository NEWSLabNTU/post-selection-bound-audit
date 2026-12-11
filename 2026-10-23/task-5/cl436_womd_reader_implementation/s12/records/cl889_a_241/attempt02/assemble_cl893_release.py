"""Build the released CL893 stand-in binding and preserve on-host evidence."""
import json
import os
from pathlib import Path
from datetime import datetime, timezone
import sys

T = Path('/mnt/evo/thsxw/cl436_a_dev35_02')
sys.path.insert(0, str(T / 'tools/exec'))
from a_exec_common import PKG, PY, TOOLS, bound, command, environment, invoke, put, read, ref, require, sha
from cl888_rehearsal_capacity import RAM_FLOOR, site_observation

B = T / 'bindings/cl893'
AUDIT = T / 'release_assembly'
pre = T / 'prelaunch_acceptance'
CRED = B / 'credentials'
sys.path.insert(1, str(PKG))
from womdr import projection_bindings as PB
from womdr.release import PER_SEED_ITEMS, REGISTERED_CHECKPOINTS, REQUIRED_RELEASE_ITEMS, code_tree, cfg_inputs

inputs = bound({'path': str(B / 'INPUT_BINDINGS.json'),
                'sha256': 'f343b49eeec9469780ac1b1fb73e6a925a0d234791970514376d59db21a4b7a2'})
acceptance = bound({'path': str(pre / 'ACCEPTANCE_RECEIPT.json'),
                    'sha256': '760b8279c9b7d0401a3c8eb7eaa233039440c1f7f65d4d31f2f00f6a2080bad6'})
accepted = read(acceptance)
draft = read(inputs)
cfg_path = bound(draft['config'])
cfg = read(cfg_path)
deployment = draft['deployment']
env = environment(bound(deployment['environment']))
budget = cfg['budget']
site = {'purpose': 'CL436-A-site-r5', 'host': 'newslab-server-241', 'budget': budget,
        'pending_stage_bytes': 0, 'occupancy': {'cl417_second_pair': 'unknown', 'mtr_womd': 'unknown'}}
require(budget['ram_bytes'] == RAM_FLOOR and not any(os.path.lexists(T / p) for p in ('run','ADMISSION.jsonl','audit')),
        'cl893_fresh_reader')
readings = site_observation(site)
require(readings['status'] == 'pass', 'cl893_initial_capacity')
AUDIT.mkdir()
CRED.mkdir()
ledger = {r['path']:r for r in draft['inventory']}
roots = set(draft['label_free_roots'])


def entail(record, group):
    p = Path(record['path'])
    require(p.resolve() == p, 'cl893_inventory_path')
    if str(p) in ledger:
        require(ledger[str(p)]['sha256'] == record['sha256'], 'cl893_inventory_same_digest')
    else:
        ledger[str(p)] = dict(record, group=group)
        roots.add(str(p.parent))
    return record


def pair(p):
    return {'path':p[0], 'sha256':p[1]}


def evidence(p):
    return entail(ref(p),'credentials')


def material(name, obj):
    return entail(put(CRED / name,obj),'credentials')


def generated_receipt(name,obj):
    return entail(put(B / name,obj),'environment')


def gather_expected_plans():
    protected = cfg['protected_roots'] + [str(Path(cfg['standin_truth'][0]).parent)]
    v12 = env['PYTHONPATH'].split(os.pathsep)[-1]
    roots_for_import = [str(PKG), str(TOOLS), str(B), str(PY.resolve().parent.parent), v12,
                        '/usr/lib/python3.10', '/usr/local/lib/python3.10']
    plan = {'purpose':'CL436-A-standin','config':draft['config'],'allowed_roots':roots_for_import,
            'protected_roots':protected,'expected':{'seed':{},'joint':{}}}
    blank=put(AUDIT/'import_plan_input.json',plan)
    collect=TOOLS/'base/import_plan_cl893.py'
    result={}; manifests=[]
    for phase in ('seed','joint'):
        call = [str(PY),'-B',str(collect),phase,blank['path'],blank['sha256']]
        output = invoke(call, PKG, env, AUDIT/f'import_{phase}_discovery.out')
        require(output['provider_calls']==0 and output['disallowed_opens']==0, 'cl893_import_discovery_scope')
        plan['expected'][phase]=output['expected']
        manifests.append(output['manifest'])
    plan_ref=generated_receipt('effective_import_plan.json',plan)
    for phase in ('seed','joint'):
        call=command('base/import_walk.py',phase,plan_ref['path'],plan_ref['sha256'])
        rec=invoke(call,PKG,env,AUDIT/f'import_{phase}_replay.out')
        require(rec['provider_calls']==0 and rec['disallowed_opens']==0,'cl893_import_replay_scope')
        result[phase]=plan_ref
    return result, manifests


def credential(name, records, identities=None):
    acts=[]
    for r in records:
        if r not in acts:
            acts.append(entail(r,'credentials'))
    require(bool(acts),'cl893_empty_credential')
    body={'item':name,'status':'pass','date':datetime.now(timezone.utc).isoformat(timespec='seconds'),
          'evidence_sha256':sorted(r['sha256'] for r in acts),
          'identities':identities or {}}
    if name in PER_SEED_ITEMS:
        body['seeds']=[20261006,20261007,20261008]
    return [*acts, material('CREDENTIAL_'+name+'.json',body)]


def capture_search():
    code="import json,os,sys; print(json.dumps(dict(status='pass',path=[os.path.abspath(p) for p in sys.path])))"
    return invoke([str(PY),'-B','-c',code],PKG,env,AUDIT/'entry_search.out')['path']


evidence_root = B / 'prior'
runner=entail(ref(TOOLS/'exec/launch_a_cl893.py'),'launcher')
t3=entail(ref(Tools_T3 := TOOLS/'preaccess/s1_prepare_check_r2.py'),'launcher')
members=entail(ref(T/'archives/dev35.tar.sha256'),'bound_code')
stage_records = read(bound(draft['stage_receipt']))
require(stage_records['tools_manifest']==deployment['tools_manifest'] and accepted['status']=='pass'
        and accepted['environment']==deployment['environment']
        and accepted['tools_manifest']==deployment['tools_manifest'], 'cl893_acceptance_identity')
comparison=bound(accepted['compare_receipt'])
case=bound(accepted['case_capture'])
bound(accepted['comparator_capture'])
require(read(comparison)['status']=='pass' and any(read(comparison)['action_coverage'].values()),
        'cl893_legacy_comparison_identity')

seed_plans, manifests=gather_expected_plans()
search_path=capture_search()
t3out=invoke([str(PY),'-B',str(Tools_T3),'--config',str(cfg_path),'--config-sha',draft['config']['sha256'],
              '--package-root',str(PKG)],PKG,env,AUDIT/'t3.out',level='boolean')
site_ref=generated_receipt('site.json',site)
site_pass=generated_receipt('site_pass.json',site_observation(site))
require(read(Path(site_pass['path']))['status']=='pass','cl893_late_capacity')
envrec=generated_receipt('environment_attested.json',{'state':'pass','env':deployment['environment'],
    'python':deployment['python'],'import_plans':seed_plans,'search_path':search_path,'T3':ref(AUDIT/'t3.out')})
entail(deployment['environment'],'environment')
recorded_study=bound({'path':str(evidence_root/'reader_spec.md'),
                      'sha256':'6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12'})
ruling=evidence(T/'bindings/authorizations/CL893.md')
timestamp=material('A_OPERATOR_TIMESTAMP.json',{'historical_amendment_push':'9f96c37de7458995456719b4b3d58b658b9bb444',
    'operator_scope':'standin rehearsal A only, under owner-forwarded CL886 through CL893',
    'cl893_ruling_sha256':ruling['sha256'],'recorded_at':datetime.now(timezone.utc).isoformat(timespec='seconds')})
cp={}
for s, ck in REGISTERED_CHECKPOINTS.items():
    l=cfg['ledgers'][str(s)]
    h=read(bound({'path':str(Path(l['dir'])/'HEADER.json'),'sha256':l['header_sha256']},Path(l['dir'])))
    require(ck in json.dumps(h.get('checkpoint'),sort_keys=True),'cl893_registered_checkpoint_identity')
    cp[str(s)]=ck
checkpoint=material('CHECKPOINT_IDENTITIES.json',{'registered_final_checkpoint_sha256':cp})
current_files=code_tree(str(PKG))
versions={'python': sys.version.split()[0]}
for manifest in manifests:
    for name,pin in manifest['files'].items():
        require(current_files.get(name,pin)==pin,'cl893_code_origin')
        current_files[name]=pin
    for name,ver in manifest['versions'].items():
        require(versions.get(name,ver)==ver,'cl893_module_version')
        versions[name]=ver
code_manifest = {'files':current_files,'inputs':cfg_inputs(cfg),'versions':versions}
manifest_evidence=material('A_CODE_MANIFEST.json',code_manifest)
code_manifest['manifest_sha256']=manifest_evidence['sha256']

def training_config(seed):
    return pair(cfg['population']['training_config'][str(seed)])


labels = ('cl250_label_free_controls_rows_001_004','stage_a_census_and_exception_manifest','cl429_tables_bound',
          'training_completion','checkpoints','scientific_freeze','governing_specifications',
          'cl308_gates_all_seeds','cl308_root_seal','final_code_freeze','standin_pass',
          'independent_recomputation','scorer_equivalence','release_for_this_read','fresh_run_state')
wanted = {k:[] for k in labels}
def push(k,docs):
    wanted[k].extend(docs)
push(labels[0],[pair(v['verification']) for v in cfg['receipts'].values()])
excluded = {'path':str(Path(cfg['formal_root']) / cfg['excluded'][0]),'sha256':cfg['excluded'][1]}
push(labels[1],[pair(cfg['population'][k]) for k in ('eval_conversion','eval_input')]+[excluded])
push(labels[2],[{'path':str(Path(cfg['cl429']['dir'])/'TABLES_SHA256SUMS.txt'),'sha256':cfg['cl429']['list_sha256']}])
push(labels[3],[pair(cfg['population'][k]) for k in ('training_summary','training_aggregate')]
     +[training_config(s) for s in REGISTERED_CHECKPOINTS])
push(labels[4],[checkpoint])
push(labels[5],[evidence(recorded_study)])
push(labels[6],[evidence(recorded_study),pair(cfg['addendum']),evidence(evidence_root/'amendment02_r5.md')]
     +[{'path': str(PKG / rel),'sha256': pin} for rel,pin in PB.evidence_files()])
push(labels[7],[pair(ent) for g in cfg['noise_gates'].values() for ent in g.values()]
     +[pair(ent) for wave in cfg['noise']['waves'] for ent in wave.values() if isinstance(ent,list)])
root30=ref(B/'CL308_ROOT_30.json')
noise_proof=read(bound(draft['root30_receipt']))
require(root30==noise_proof['root30'],'cl893_30_set_root')
push(labels[8],[root30]+[pair(g['positive_seal']) for g in cfg['noise_gates'].values()])
push(labels[9],[manifest_evidence, members,runner,envrec])
push(labels[10],[ref(acceptance),ref(comparison)])
push(labels[11],[ref(acceptance),ref(case),ref(comparison)])
scorer=evidence(evidence_root/'keyed_scorer_report.md')
push(labels[12],[scorer])
push(labels[13],[ruling,timestamp])
fresh=material('A_FRESH_ROOT.json',{'run_root':str(T/'run'),'admission_present':False,'run_present':False})
push(labels[14],[fresh])
require(set(wanted)==set(REQUIRED_RELEASE_ITEMS),'cl893_release_item_schema')
identities={
    labels[4]:{'final_checkpoint_sha256':cp}, labels[5]:{'push_commit':'25271c869a931aa5211a3e80c96396ef4d191af5'},
    labels[6]:{'reader_spec_sha256':sha(recorded_study),'addendum_sha256':cfg['addendum'][1],
               'projection_sign':PB.release_identity()},
    labels[9]:code_manifest, labels[13]:{'run_root':str(T/'run')},labels[14]:{'run_root':str(T/'run')}}
for k,n,e in ((labels[10],1,ref(comparison)),(labels[11],1,ref(case)),(labels[12],1,scorer)):
    identities[k]={'result':'pass','checks_failed':0,'checks_total':n,'evidence_sha256':e['sha256']}
items={k:credential(k,v,identities.get(k)) for k,v in wanted.items()}

full=put(T/'bindings/final_binding.json',{'purpose':'CL436-A','mode':'standin',
    'run_root':str(T/'run'),'protected_roots':cfg['protected_roots'],'label_free_roots':sorted(roots),
    'inventory':list(ledger.values()),'config':draft['config'],'environment':deployment['environment'],
    'candidate_manifest':members,'environment_receipt':envrec,'t3':t3,'launch_checker':runner,
    'items':items,'user_release_ruling':ruling,'timestamp_record':timestamp,
    'push_commit':'9f96c37de7458995456719b4b3d58b658b9bb444','configured_leaves':[] ,
    'release_evidence_roots':sorted({str(Path(r['path']).parent) for records in items.values() for r in records}
                                    | {str(CRED),str((T/'bindings/authorizations'))})})
approval=put(T/'bindings/release_approval.json',{'purpose':'CL436-A-release-approval-r5',
    'tools_manifest':deployment['tools_manifest'],'environment':deployment['environment'],'python':deployment['python'],
    'stage_receipt':draft['stage_receipt'],'final_binding':full})
inv=invoke(command('exec/prepare_a_cl889.py','release',approval['path'],approval['sha256']),
           PKG,env,AUDIT/'release.out')
release=bound(inv['receipt'])
rr=read(release)
from womdr.release import verify_release
verify_release(rr['release']['path'],rr['release']['sha256'],cfg,str(T/'run'),'standin')
archives={}
for p in ('dev34','dev35'):
    archives[p]={'archive':ref(T/'archives'/(p+'.tar')), 'members':ref(T/'archives'/(p+'.tar.sha256'))}
launch=put(T/'bindings/launch.json',{'purpose':'CL436-A-launch-r5','registered_identity':'CL436-A-dev35-241',
    'prior_claim':False,'tools_manifest':deployment['tools_manifest'],'python':deployment['python'],
    'environment':deployment['environment'],'release_receipt':inv['receipt'],'site_binding':site_ref,
    'site_approval_receipt':site_pass,'wording':ref(TOOLS/'exec/wording_r5.json'),'cases':accepted['cases'],
    'prelaunch_acceptance':ref(acceptance),'archives':archives,'import_plans':seed_plans,
    'rss_sample_interval_seconds':1,'search_path':search_path})
print(json.dumps({'status':'pass','launch':launch,'launcher':runner,'release':inv['receipt'],'inventory_rows':len(ledger)},
                 sort_keys=True),flush=True)
