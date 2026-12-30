"""MTR nuPlan item 15. Construct unissued interface packets, never call a launcher."""
import ast
import hashlib
import json
import math
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
EXEC = T5 / 'cl829_mtr_formal_training_entry/exec'
R1 = EXEC / 'mtr_policy31_20261212/r1/runtime'
R3 = EXEC / 'mtr_blindfit_20261212/r3/code'
R1SHA = '2cdc5143b1cf11ec429b34fe8611bdcd57eb499642cbe0b3e5905f92550064e9'
R3SHA = '681dc7efcd35c90aea42c31207939f7e771e13d79e33d2f13ad8bd14cc2e5eb9'
STEM = 'policy31/cl1012_r1/'
IDS = (20261006, 20261007, 20261008)
SEEDS = tuple(map(str, IDS))
MODES = ('own','additive','loso_mean')
STAGES = ('convert','fit')
SIX = tuple(f'{folder}/G_direct_s{s}.{ext}' for folder, ext in
            (('actions','csv'),('selection','json')) for s in SEEDS)
ROLES = ('features_manifest','folds_csv','ledger_header','ledger_index','cache_index','input_list')
ARM = ('H_cv','G_direct','P_del')


class Stop(ValueError):
    pass


def need(ok, tag):
    if not ok:
        raise Stop(tag)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(x):
    return (json.dumps(x, sort_keys=True, allow_nan=False, indent=2)+'\n').encode()


def pin(x):
    # For structured test objects only. Production receipts bind the original bytes.
    return digest(encode(x))


def fields(names):
    return dict.fromkeys(names.split())


def fixed(root, rel, name):
    tree = ast.parse((root / rel).read_text(encoding='utf-8-sig'))
    return ast.literal_eval(next(n.value for n in tree.body if isinstance(n, ast.Assign)
                                 and getattr(n.targets[0],'id',None)==name))


def manifest(path, expected):
    raw = path.read_bytes()
    need(digest(raw)==expected, 'software manifest')
    return {row[66:]:row[:64] for row in raw.decode('utf-8').splitlines()}


def source_tables():
    one = manifest(R1/'RUNTIME_SHA256.txt', R1SHA)
    three = manifest(R3.parent/'SHA256SUMS.txt', R3SHA)
    first = [k for k in one if k.endswith('.py') or k in
             [STEM+'wrap_'+s+'_241_r2.sh' for s in STAGES]]
    final = fixed(R3,'cl449/codefiles.py','CODE_FILES')
    for root, table, keys in ((R1,one,first),(R3,three,final)):
        for k in keys:
            need(digest((root/k).read_bytes())==table[k], 'source '+k)
    ordered = {k:three[k] for k in final}
    m = digest(''.join(h+'  '+k+'\n' for k,h in ordered.items()).encode('ascii'))
    return {k:one[k] for k in first}, ordered, m


def first_packet(code):
    profile = dict(model='mtr-nuplan', kind=None, device=None, gpu_uuid=None,
        seeds=[dict(seed=s, **fields('ledger ledger_sha256 scores receipt_sha256')) for s in IDS],
        expected_counts=dict(evaluation_windows=2915, replaceable_windows=1915,
                             replacement_rows=None, deletion_rows=31*1915),
        **fields('features features_sha256 columns_sha256 folds folds_sha256 cache cache_sha256 '
                 'matched matched_sha256 stat_inference stats_sha256 output_root delta_lock '
                 'delta_lock_sha256 delta_mm threads batch budgets rank_windows rank_pairs replicates'))
    stages = {}
    for stage, roles in zip(STAGES,(SEEDS,MODES)):
        auth = dict(stage=stage, approved=None, access_snapshot_sha256=None, profile_sha256=None,
            access_reservations={k:fields('byte_offset byte_count record_sha256') for k in roles})
        if stage=='fit':
            auth.update(mode='all', label_header_sha256=None, unlock=None, unlock_sha256=None)
        entry = STEM+'wrap_'+stage+'_241_r2.sh'
        stages[stage] = dict(wrapper=entry, wrapper_sha256=code[entry], authority=auth,
            flags={'--'+k:None for k in ('profile','profile-sha256','authority','authority-sha256',
                                         'pc-log','log-sha256','run-dir')},
            manifest_flag={'--manifest-sha256':R1SHA}, required_mode='all', resume=False,
            evidence=['JOB.json','ACCESS_LOG_SNAPSHOT.bin','EXIT.json',
                      'CONVERSION_RECEIPT.json' if stage=='convert' else 'fits/FIT_COMPARISON_RECEIPT.json'])
    anchors = {s:fields('checkpoint_sha256 run_id ledger_header_sha256 score_disposition_sha256 '
                        'eligibility_disposition_sha256') for s in SEEDS}
    return dict(stage='first_round', launch_allowed=False, scope='offline-template',
                seed_evidence=anchors, profile=profile, stages=stages, ordered_modes=MODES,
                shared_files=SIX, source_subset=code, registered_slots=31,
                required_references={s:fields('H_cv G_direct P_del') for s in SEEDS},
                own_assets='fits/own_base/final', frozen_reference_export_sha256=None,
                note='Convert before fit. Use same verified profile. Original fixed GPU1 for fit.')


def final_packet(code, code_sha):
    counts = fixed(R3,'cl449/realbind.py','EXPECTED_FOLD_COUNTS')
    feat = fixed(R3,'cl449/inputs.py','FEATURE_FILES_OPENED')[1:]
    jobs = {}
    for s in IDS:
        inp = dict(split='dev', ledger_batch_size=128, features_files=dict.fromkeys(feat),
                   **fields('features_dir folds_csv ledger_dir cache_dir input_list run_id checkpoint_sha256'),
                   **{k+'_sha256':None for k in ROLES})
        binding = dict(schema='cl449-blindfit-binding-v1', system=s, run_root=None,
            mode=None, fixture=None, code=None, expected_fold_counts=counts, inputs=inp,
            labels=fields('kind h5_path h5_sha256 groups_path groups_sha256 unlock_path unlock_sha256 release_path'),
            runtime=fields('device device_name threads numpy torch cuda cuda_visible_devices cublas_workspace_config'),
            **fields('publish_delay_s publish_period_s max_runtime_s'))
        jobs[str(s)] = dict(binding=binding, release=dict(schema='cl449-release-v1', system=s,
           **fields('binding_sha256 code_manifest_sha256 phrase')), launch_id=None,
           attestation=fields('access_reservation_sha256 supervisor_exit receipt_sha256 seal_confirmed'))
    return dict(stage='final_blind_fit', launch_allowed=False, scope='offline-template', jobs=jobs,
        reference_only_source_digest=code_sha, reference_only_code=code, deployment_code_sha256=None,
        original_wrapper='launch/blindfit_launch.sh',
        positions=['CODE_ROOT','BINDING','RUN_ROOT','LAUNCH_ID','SYSTEM'],
        required_previous=fields('accepted_first_round_sha256 delta_lock_sha256'),
        frozen_policies=['C-med','N6','S'], preassigned=['N6','S'], new_dev_access_required=True,
        heldout_release=False, heldout_scope_sha256=None,
        note='Rebind code after approved realbind identities. No execution, release phrase or access granted.')


def check_scale(link):
    need(link.get('test') is True, 'offline only')
    p = link['profile']
    need(p['model']=='mtr-nuplan' and [a['seed'] for a in p['seeds']]==list(IDS), 'seed order')
    lock = link.get('lock')
    need(lock and pin(lock)==p['delta_lock_sha256'] and sorted(lock['seeds'])==list(SEEDS),'lock')
    means = []
    for s, item in zip(SEEDS,p['seeds']):
        ident, receipt = link['identity'][s], link['receipts'][s]
        ls = lock['seeds'][s]
        need(ident['packing']=='formal' and ident['batch_size']==128 and ident['scientific_ledger'] is True
             and ident['model']['seed']==int(s) and ident['cache_sha256']==p['cache_sha256'],'packing')
        need(ident['model']['checkpoint_sha256']==link['designated'][s]['checkpoint_sha256']
             and ident['model']['run_id']==link['designated'][s]['run_id'],'checkpoint')
        need(item['ledger_sha256']==ls['formal_sha256']==receipt['ledger_sha256']
             and item['receipt_sha256']==ls['receipt']['sha256']==pin(receipt)
             and receipt['status']=='passed' and receipt.get('split')!='synthetic','score link')
        need(all(ls[k]['sha256']==receipt[k+'_sha256'] for k in ('actions','windows')),'score source')
        val = ls['mean_mm']
        need(math.isfinite(val) and val>=0 and repr(val)==ls['mean_mm_repr']==ls['second_path_mean_mm_repr'],'native')
        means.append(val)
    d = 0.01 * (sum(means)/3.0)
    need(type(p['delta_mm']) is float and math.isfinite(d) and d>0 and
         repr(d)==lock['delta_mtr_mm_repr']==repr(lock['delta_mtr_mm'])==repr(p['delta_mm']),'scale')
    return d


def test_first(x):
    d = check_scale(x)
    for name, keys in zip(STAGES,(SEEDS,MODES)):
        j = x[name]
        auth = j['authority']
        need(auth['stage']==name and auth['approved'] is True and auth['profile_sha256']==pin(x['profile'])
             and digest(j['snapshot'])==auth['access_snapshot_sha256'],'stage')
        for k in keys:
            a = auth['access_reservations'][k]
            i,n = a['byte_offset'],a['byte_count']
            need(type(i) is int and i>=0 and type(n) is int and 0<n<=65536 and
                 i+n<=len(j['snapshot']) and digest(j['snapshot'][i:i+n])==a['record_sha256'],'reservation')
        need(type(j['exit']) is int and j['exit']==0,'exit '+name)
        if name=='convert':
            need(j['receipt']['label_header_sha256']==x['header']
                 and j['receipt']['slice_header_sha256']==x['slices'] and len(x['slices'])==3,'conversion')
        else:
            need(auth['mode']=='all' and auth['label_header_sha256']==x['header'] and
                 auth['unlock_sha256']==x['unlock'],'fit linkage')
            got = j['receipt']
            need(set(got['modes'])==set(MODES),'modes')
            for mode in MODES:
                a = got['modes'][mode]
                need(a['delta_source']==repr(d) and a['delta_mm']==d and
                     a.get('report_sha256')==x['reports'][mode],'mode')
            for mode in MODES[1:]:
                need(got['six_equal'][mode]==x['shared'] and set(x['shared'])==set(SIX),'shared files')
    for s in SEEDS:
        r = x['references'][s]
        need(all(r.get(a)==x['own'][s][a] for a in ARM),'reference')
        for a in ARM[1:]:
            need(all(r[a][k+'_file_sha256']==x['assets'][s][a][k] for k in ('weights','standardizer')),'assets')
    return dict(first_sha256=pin([x['header'],x['fit']['receipt'],x['references']]),
                delta_lock_sha256=x['profile']['delta_lock_sha256'])


def test_final(x, prior, jobs):
    need(test_first(x)==prior,'previous')
    need(set(jobs)==set(SEEDS),'systems')
    for s, e in zip(SEEDS,x['profile']['seeds']):
        j = jobs[s]
        b,rel = j['binding'], j['release']
        u = b['inputs']
        need(b['system']==int(s)==rel['system'] and b['mode']=='offline-test','system')
        need(u['features_manifest_sha256']==x['profile']['features_sha256'] and
             u['folds_csv_sha256']==x['profile']['folds_sha256'] and
             u['cache_index_sha256']==x['profile']['cache_sha256'] and
             u['ledger_header_sha256']==pin(x['identity'][s]) and u['ledger_index_sha256']==e['ledger_sha256']
             and u['input_list_sha256']==x['input_list_sha256'] and
             all(u[k]==x['designated'][s][k] for k in ('checkpoint_sha256','run_id')),'inputs')
        need(rel['binding_sha256']==pin(b) and rel['code_manifest_sha256']==j['code']
             and rel['synthetic_release_token']==pin([s,pin(b),j['code']]),'release')
        r = j.get('receipt')
        need(r and r['status']=='SUCCESS' and r['exit_status']==0 and r['system']==int(s)
             and r['binding_sha256']==pin(b) and r['code_manifest_sha256']==j['code']
             and r['input_sha256']=={k:u[k+'_sha256'] for k in ROLES}
             and r['launch_id']==j['launch_id'] and r['nonfinite_flag']==0
             and r['fold_counts_days_recordings_windows_replaceable']==b['expected_fold_counts']
             and r['h5_sha256']==b['labels']['h5_sha256'] and r['handoff_sha256']==j['handoff'],'receipt')
        need(type(j['exit']) is int and j['exit']==0 and j['seal_confirmed'] is True,'closure')
    return dict(heldout_release=False, stage='offline-test', systems=len(jobs))


def build(stage):
    source1, source2, sha = source_tables()
    if stage=='first':
        return first_packet(source1)
    if stage=='final':
        return final_packet(source2,sha)
    raise Stop('no real launch')


def cli(argv):
    if argv not in (['first'], ['final']):
        return 2
    packet = build(argv[0])
    name = HERE / (argv[0]+'.unissued.json')
    with name.open('xb') as f:
        f.write(encode(packet))
    print(name.name,digest(name.read_bytes()),'launch_allowed',packet['launch_allowed'])
    return 0


if __name__=='__main__':
    sys.exit(cli(sys.argv[1:]))
