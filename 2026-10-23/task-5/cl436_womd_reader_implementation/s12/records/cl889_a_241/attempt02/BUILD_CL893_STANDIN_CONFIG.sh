set -eu
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
nice -n 19 ionice -c2 -n7 "$py" -I -B - <<'PYEOF'
from pathlib import Path, PurePosixPath
import ast
import hashlib
import json
import os
import re
import sys

T = Path('/mnt/evo/thsxw/cl436_a_dev35_02')
PKG = T / 'deploy/dev35'
sys.path[:0] = [str(PKG), str(T / 'tools/exec')]
from cl888_rehearsal_capacity import check_write, site_observation, RAM_FLOOR
from womdr.receipts import REGISTERED_POPULATION
from standin.dev_spine import bound_cfg

D = Path('/mnt/evo/thsxw/womd_eval/formal_v1')
C = T / 'inputs/census'
W = Path('/home/thsxw/cl131/cl308_womd_noise_w1/work')
OUT = T / 'bindings/cl893'
TOOLS = T / 'tools'
seeds = (20261006, 20261007, 20261008)
inventory = {}
roots = set()
known = re.compile('[0-9a-f]{64}')
budget = {'ram_bytes': RAM_FLOOR, 'disk_bytes': 8500000000}
if site_observation({'host':'newslab-server-241','budget':budget,'pending_stage_bytes':0})['status'] != 'pass':
    raise SystemExit('CL893 input-config capacity')
def require(ok, reason):
    if not ok:
        raise SystemExit('CL893 ' + reason)
def sha(raw):
    return hashlib.sha256(raw).hexdigest()
def verify(p, pin=None):
    p = Path(p)
    require(p.resolve(strict=True) == p and p.is_file(),'input path identity')
    raw=p.read_bytes()
    require(pin is None or sha(raw)==pin, 'recorded digest mismatch')
    return raw
def add(p, pin, group, root=None):
    p=Path(p)
    require(p.is_absolute() and '..' not in p.parts and known.fullmatch(pin), 'inventory identity')
    old=inventory.get(str(p))
    require(old is None or old['sha256']==pin, 'conflicting inventory digest')
    if old is None:
        inventory[str(p)] = {'path':str(p),'sha256':pin,'group':group}
    roots.add(str(root or p.parent))
    return [str(p),pin]
def bind(p,pin,group,root=None):
    raw=verify(p,pin)
    return add(p,sha(raw),group,root)
def write(p, raw):
    p=Path(p)
    require(T in p.parents and p.resolve()==p,'owned binding destination')
    check_write(len(raw))
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('xb') as f:
        f.write(raw)
        f.flush()
        os.fsync(f.fileno())
    return sha(raw)
def doc(p,obj):
    return write(p,(json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode())
def file_ref(pair):
    return {'path':pair[0],'sha256':pair[1]}
def relative(row):
    p=PurePosixPath(row)
    require(not p.is_absolute() and '..' not in p.parts and '\\' not in row, 'native indexed leaf path')
    return p

stage = json.loads(verify(T/'stage/STAGE_RECEIPT.json','bd61e138c988c60bde58853d6f28969940fd4321294b4469623567818a4cf1a0'))
plan = json.loads(verify(Path(stage['source_plan']['path']),stage['source_plan']['sha256']))
deployment = json.loads(verify(T/'bindings/DEPLOY_RECEIPT.json','f23ea260f4ef22741baa1b7b6aa738234f2807d194629209d8d0d6da8d6304f0'))
noise_receipt = json.loads(verify(OUT/'NOISE_ROOT_RECEIPT.json','60f21751cc18ac677ae4ef98fa5235736a55c0fdc2faee72d40468678b97cde5'))
cfg = dict(plan['inputs'],task_root=str(T),budget=budget,protected_roots=[str(D/'converted')],
           stages=['arms','item12','noise','projection_sign'], workers=1)
for row in plan['inventory']:
    add(row['path'],row['sha256'],row['group'])

# Preserve the exact producer exception file and bind an explicitly derived classification view.
orig = C/cfg['excluded'][0]
raw = verify(orig,cfg['excluded'][1])
base = Path('/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/common_utils.py')
base_sha='f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a'
src = verify(base,base_sha)
functions = [n for n in ast.walk(ast.parse(src)) if isinstance(n,ast.FunctionDef) and n.name=='find_true_segments']
require(len(functions)==1 and any(isinstance(n,ast.ListComp) and n.lineno<=197<=n.end_lineno
                                  for n in ast.walk(functions[0])),'producer exception frame scope')
exceptions=[json.loads(line) for line in raw.splitlines()]
require(len(exceptions)==9,'registered exception count')
for r in exceptions:
    require((r['exception_type'],r['message'],r['file'],r['line'],r['function']) ==
            ('IndexError','index 0 is out of bounds for axis 0 with size 0',str(base),197,'<listcomp>'),
            'registered exception identity')
    r['producer_terminal_function']=r['function']
    r['function']='find_true_segments'
derived = C/'EXCLUDED_INPUT_WINDOWS_A.jsonl'
derived_pin=write(derived,''.join(json.dumps(r,sort_keys=True)+'\n' for r in exceptions).encode())
cfg['excluded']=[derived.name,derived_pin]
add(derived,derived_pin,'exclusions')
proof=OUT/'EXCLUSIONS_PROVENANCE.json'
proof_pin=doc(proof,{'source':{'path':str(orig),'sha256':sha(raw)},'view':{'path':str(derived),'sha256':derived_pin},
                     'enclosing_function':'find_true_segments','terminal_frame':'<listcomp>','producer_code_sha256':base_sha,
                     'preserved_rows':9})
add(proof,proof_pin,'exclusions')

cache=Path(cfg['cache']['dir'])
idx=verify(cache/'WINDOWS.jsonl',cfg['cache']['index_sha256'])
for line in idx.splitlines():
    r=json.loads(line)
    for f,key in (('meta_file','meta_sha256'),('npz_file','npz_sha256')):
        add(cache/relative(r[f]),r[key],'cache',cache)
features=D/'cl279_port'
cfg['folds']=bind(features/'FOLDS_WOMD.csv','400fcf4769ed723feec129e0d8dc5e03de3024de320c1d0481bd93a2d104a064','folds')
cfg['history']=bind(features/'FEATURES_WOMD_HISTORY.csv','2decaf62a49f8b8423cf1df393949c3eba86bec21c39a814a0d86eb8a7dff792','history_s0')
s_pins=('7dfd7efe064b55ece4864206552e35d284a6c869a5c867acb48b6d407ce61276',
        '9e355d5ca2fd95a7497dec3b094ea36003a1fe608aed9966b66866ef0ea435ba',
        '373b256b273853d4d7b5aa42c3d53d7247f8ed175046c19d13d28ea8e6b0798d')
cfg['s0_features']={str(s):bind((features if s!=20261008 else Path('/home/thsxw/cl436_womd_reader/f0')) /
                                f'FEATURES_WOMD_S0_s{s}.csv',pin,'history_s0') for s,pin in zip(seeds,s_pins)}
known_a={'INPUT_SUMMARY.json':'d8d296a4f9be277f2e770b1f6d69db1a2cf19258087444eb2a5cb78c9fc43471',
         'STORAGE_POLICY.json':'54ff7fc1bb237aba0fefdcc0e4eee415b8b116a83c7323831c4dfb75739be4c3',
         'CONFIG_DIFF_CL250.json':'65884be38ac87af1aeb0666e8cb00b1fe4e6380deadd918fba6f5babeca4746e',
         'cache/WINDOWS.jsonl':cfg['cache']['index_sha256']}
marks=verify(D/'DONE_windows','cb0f3fdda9748fe544624e43f13aa6de7a3388118f62008592b02ffe5ff04a83')
producer_windows={line.split()[1]:line.split()[0] for line in marks.decode().splitlines()}
require(producer_windows['stage0/windows.jsonl']==cfg['stage0'][1], 'stage A original census pin')
for k,pin in known_a.items():
    write(C/k,verify(D/k,pin))
    add(C/k,pin,'stage_a')
shared_raw=verify(D/'DONE_inputs_shared')
require(json.loads(shared_raw)['artifacts']==known_a,'stage-A shared producer inputs')
cfg['stage_a']={}
for name,raw in (('DONE_conversion',verify(D/'DONE_conversion')),('DONE_windows',marks),
                 ('DONE_inputs_shared',shared_raw)):
    cfg['stage_a'][name]=add(C/name,write(C/name,raw),'stage_a')
for k in ('CONFIG_DIFF_CL250.json','STORAGE_POLICY.json'):
    cfg['stage_a'][k]=add(C/k,known_a[k],'stage_a')

vfirst=bind(D/'phase_b_r3/VERIFICATION_PHASE_B.json',
            '883705fd1eee203c16188e9911bdec1e3da193bd1489a5b864417dbf052dffe7','cl250')
vlast=bind(D/'phase_b_s3/VERIFICATION_PHASE_B_S3.json',
           'd02b5c9117eedd83e8cc0e16fc849938f47050066768641ad19140c51c30a3a9','cl250')
cfg['receipts']={str(s):{'verification':vfirst if s!=20261008 else vlast} for s in seeds}
for s in seeds:
    ledger=cfg['ledgers'][str(s)]
    marker=Path(ledger['dir']).parent/f'DONE_ledger_{s}'
    done=verify(marker)
    obj=json.loads(done)
    require(str(obj['seed'])==str(s) and obj['windows']==5858 and obj['actions']==2505514
            and obj['store']=='xy30' and obj['artifacts']=={n:ledger[k] for n,k in
              (('HEADER.json','header_sha256'),('INDEX.json','index_sha256'),('ACTION_IDENTITIES.jsonl','identities_sha256'))},
            'original ledger completion record')
    ledger['done_sha256']=add(marker,sha(done),'original_'+str(s)[-2:])[1]

tr=PKG/'receipts_real/cl211'
conv = C/'CONVERSION_SUMMARY.json'
conv_pin = write(conv,verify(D/'CONVERSION_SUMMARY.json',producer_windows['CONVERSION_SUMMARY.json']))
train_pins=(
    '9dd4e6ead9254e266a53f142ab830bd7e0e30f90ed108392ae5afaacb3af21aa',
    '78d0f56233b5001069d0d11b14781e0e74b7e41afe28109e9cd4d90aab066dc4',
    '2b8fcfe822f1744482a4258a88d29b771952f7a00bffbf3221a96f3b6f683c61')
cfg['population']={'registered':REGISTERED_POPULATION,
    'eval_conversion':add(conv,conv_pin,'population'),
    'eval_input':add(C/'INPUT_SUMMARY.json',known_a['INPUT_SUMMARY.json'],'population'),
    'training_summary':bind(tr/'final_summary.json',None,'population'),
    'training_aggregate':bind(tr/'final_aggregate.json',None,'population'),
    'training_config':{str(s):bind(Path(f'/home/thsxw/womd_training/cl213/restart_v2/womd-s{s}-v2/configs/womd-s{s}-v2.json'),
                                    pin,'population') for s,pin in zip(seeds,train_pins)}}
tables=Path('/home/thsxw/cl429_womd_train_tables/out')
table_sha='f2b79434f24b54660343277b619ce4d1903757f6af36b1f0f25fd332d3792458'
tl=verify(tables/'TABLES_SHA256SUMS.txt',table_sha)
add(tables/'TABLES_SHA256SUMS.txt',table_sha,'cl429')
table_names={f'C_TRAIN_{s}{end}' for s in seeds for end in ('.npz','_META.json')} | {f'TABLE_12B_{s}.json' for s in seeds}
table_rows={name:pin for pin,name in map(str.split,tl.decode().splitlines())}
require(table_names<=table_rows.keys(),'CL429 manifest incomplete')
for name in sorted(table_names):
    bind(tables/name,table_rows[name],'cl429')
cfg['cl429']={'dir':str(tables),'list_sha256':table_sha,'records_sha256':REGISTERED_POPULATION['cl429']['records_sha256']}

g1, g2=W/'gates_wave1', W/'gates'
code1,code2=g1/'code_wave1', W.parent/'code'
def g(p,pin):
    return bind(p,pin,'noise_gates')
guard=g(g1/'GUARD_CHANGE_RECORD.json','6dc2126f381c172260e6fb06c16e65d8d0cb97d33aad3693540dcb248bdb7b1b')
wave1={'name':'wave1','gates_dir':str(g1),'data_dir':str(W/'data'),'guard_change':guard,
       'code_pin':g(g1/'CODE_PIN.json','4da65dcd043aed70c9ec25833b75127c058dc5a4e5aa6d3116c83146387a6a30'),
       'identity_map':g(g1/'IDENTITY_MAP.jsonl','844bae602b8460739c72a05308284c06734e75b20baadac2572ddcd060e850b7'),
       'common_py':g(code1/'cl308_common.py','7704c4ad89f2a63edbba22792ef21d18c709abfce561bd731e9f6d8583947faa'),
       'config_json':g(code1/'cl308_config.json','e713eff6c7cceb4bf08a84ecca01d1dd757ceab3513f3157a4b10de6c2a20cb7'),
       'sandbox_sh':g(code1/'sandbox.sh','83e468adb4dc21057428fcb3cee2f118747cd763aecee78c40bdf2f7fba708d0')}
wave2={'name':'wave2','gates_dir':str(g2),'data_dir':str(W/'data'),
       'deviation':g(W/'DEVIATION_WAVE2.md','06e8668acb72c168615a90ad1b43330755309871b3c6d62290d5cda2991b6349'),
       'code_pin':g(g2/'CODE_PIN.json','137e83277299a7f16192dc265b8d0ce06c7ff7856a11e6b716dc6d93c1448aab'),
       'identity_map':g(g2/'IDENTITY_MAP.jsonl','baa343d75363b1fb73bfaea5689fb87072812776ef8d93ab3024d423c565487a'),
       'common_py':g(code2/'cl308_common.py','6918ead2ad4d660dbf98a088920711b938700fada36f1febb58abf168ff8eed7'),
       'config_json':g(code2/'cl308_config.json','d6fb735716872cca6d8cc2e23060c9f8141e5a8bf448a6ba28bea390d8a125b0'),
       'sandbox_sh':g(code2/'sandbox.sh','c43347ad8372d869ccc31b6d26dc2148480dcd8b0fe6ba69c681a0769aaf993f')}
shared_g={k:g(g1/f'GATE_{k}.json',pin) for k,pin in (
    ('P','1756636cd3ec506af6a83e27d8c62613b81b484781ea9c254957ca80ab3c74c3'),
    ('T','166b758b2f358db19c37c9049298551f3d9cd81e988227d6b6c0a211e4588623'),
    ('U','0d2361457eedee52d757ce74baf70b22a8dd0d9cf563ba99802d4a0bf300207b'))}
pseudo=(g(W/'gates_wave1_moved/GATE_PSEUDOTRUTH.json','b8aec9547000e72bcaf37c7e3bc86fe240be4c897bfabfaf7b9a24ff913d1659'),
        g(g2/'GATE_PSEUDOTRUTH.json','86649a855091c889b32a37d8da36d20192e51f27fad65dcdbcfea02ef4d0375b'))
cfg['noise_gates']={}
seal_pins={}
for s in seeds:
    stamp=noise_receipt['three_manifest_bindings'][str(s)]
    sp=stamp['seal']
    seedseal=g(Path(sp['path']),sp['sha256'])
    sj=json.loads(verify(Path(sp['path']),sp['sha256']))
    for key in ('ROSTER','K',f'R_{s}',f'V_{s}'):
        require(key in sj['gate_receipts_sha256'],'seed gate pin missing')
    gs=sj['gate_receipts_sha256']
    wave, gd = (wave2,g2) if s==20261008 else (wave1,g1)
    pair = pseudo[int(s==20261008)]
    require(pair[1]==gs['PSEUDOTRUTH'], 'producer pseudo gate binding')
    refs={}
    for k in ('R','V'):
        key=f'{k}_{s}'
        gp=gd/f'GATE_{key}.json'
        # The wave-1 producer retained its original R/V in work/gates.
        if s!=20261008:
            gp=g2/f'GATE_{key}.json'
        refs[k]=g(gp,gs[key])
    cfg['noise_gates'][str(s)] = dict(shared_g, **refs, ROSTER=g(gd/'GATE_ROSTER.json',gs['ROSTER']),
                                     K=g(gd/'GATE_K.json',gs['K']),pseudo_reference_array=pair,
                                     positive_seal=seedseal,code_pin=wave['code_pin'],guard_change=guard)
    mp=stamp['manifest']
    add(mp['path'],mp['sha256'],'noise_waves')
    seal_pins[str(s)]=sp['sha256']
cfg['noise']={'seal_sha256':seal_pins,'cache_windows_sha256':cfg['cache']['index_sha256'],'waves':[wave1,wave2]}
rr=noise_receipt['root30']
bind(Path(rr['path']),rr['sha256'],'noise_waves')
for k in ('stage','extract','extract_verify','adapter_check','adapter'):
    r=stage[k]
    bind(Path(r['path']),r['sha256'],'adapter')
cfg['standin_truth']=[stage['adapter']['path'],stage['adapter']['sha256']]
cfg.update(bound_cfg(str(PKG)))
for pair in cfg['bound_code'].values():
    add(pair[0],pair[1],'bound_code',PKG)
add(*cfg['addendum'],'supp04',PKG)
for row in verify(T/'archives/dev35.tar.sha256',
                  '09dfa22b1b0ca5369482bf7ed26f9f335382f9b6b90fb5f07fa2eaa60cb9ddf5').decode().splitlines()[1:]:
    pin,rel=row.split('  ',1)
    group='scorer_cores' if rel.startswith('scorer/') else 'bound_code'
    add(PKG/relative(rel),pin,group,PKG)
cfgfile=OUT/'config.json'
cfgpin=doc(cfgfile,cfg)
config_ref=file_ref(add(cfgfile,cfgpin,'environment'))
draft=doc(OUT/'INPUT_BINDINGS.json',{'purpose':'CL893 standing A input bindings','config':config_ref,
    'protected_roots':cfg['protected_roots'],'label_free_roots':sorted(roots),
    'inventory':sorted(inventory.values(),key=lambda r:r['path']),
    'stage_receipt':{'path':str(T/'stage/STAGE_RECEIPT.json'),'sha256':'bd61e138c988c60bde58853d6f28969940fd4321294b4469623567818a4cf1a0'},
    'root30_receipt':{'path':str(OUT/'NOISE_ROOT_RECEIPT.json'),'sha256':'60f21751cc18ac677ae4ef98fa5235736a55c0fdc2faee72d40468678b97cde5'},
    'deployment':deployment})
print(json.dumps({'status':'pass','config':config_ref,'input_bindings_sha256':draft,
                  'inventory_leaves':len(inventory)},sort_keys=True))
PYEOF
