#!/usr/bin/env python3
"""CL447 supplement 14: build the deployment archive.  Every expected SHA is read from its source file, none is typed.

Sources and what is taken from each (each source file is itself checked first):
  CL133 SHA256SUMS            -> CL133 plan, acceptance config, acceptance result, build receipt, baseline list, code
  CL133 plan                  -> writer base 651d3030, E package, guard, manifest, mapping, interpreter, source roots
  amendment A3 line 125       -> the registered prefix of the writer base
  dispatch 14                 -> the registered prefix of the read config and of the writer base
  training plan (probe input list) -> read config, wf_native, UniTraj sources of the training build
  code/versions/SHA256SUMS    -> CL447 writer entry and wf_native
argv: <cl447 dir> <task-5 dir> <dispatch path> <out .tar.gz> <out record .json>
"""
import gzip
import hashlib
import io
import json
import re
import sys
import tarfile
from pathlib import Path

sys.dont_write_bytecode = True
B, T5, DISPATCH, OUT, RECORD = (Path(a) for a in sys.argv[1:6])
CL = T5 / 'cl133_dev_to_241_and_783'
T = '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer'
CODE = T + '/code'
REHEARSAL = '/mnt/evo/thsxw/cl447_s14_rehearsal'
MIRROR = '/mnt/evo/thsxw/cl447_s13/mnt_disk1'
checks = []


def sha(b):
    return hashlib.sha256(b).hexdigest()


def need(ok, what):
    checks.append({'check': what, 'ok': bool(ok)})
    if not ok:
        print('MISMATCH: ' + what)
        raise SystemExit(1)


def sums(path):
    out = {}
    for line in path.read_text(encoding='utf-8').splitlines():
        m = re.match(r'^([0-9a-f]{64})\s+\*?(.+)$', line) or re.match(r'^# (evidence/\S+): ([0-9a-f]{64})$', line)
        if m:
            a, b = m.groups()
            if len(a) == 64 and '/' not in a:
                out[b.strip()] = a
            else:
                out[a] = b
    return out


CS = sums(CL / 'SHA256SUMS_CL133.txt')


def cl133(rel):
    b = (CL / rel).read_bytes()
    need(sha(b) == CS[rel], 'CL133 recorded SHA: ' + rel)
    return b


cplan_raw = cl133('deploy/plan_cl133_b1.json')
cplan = json.loads(cplan_raw)
caccept = json.loads(cl133('evidence/step2/acceptance_config.json'))
cresult = json.loads(cl133('evidence/step2/acceptance.json'))
creceipt = json.loads(cl133('evidence/step2/build_receipt.json'))
baseline = cl133('evidence/step1/sha_scenes_all_files.txt')
base = cl133('tools/base_dataset_provenance_cl133.py')
guard = cl133('tools/cl133_guard.py')
need(sha(base) == cplan['provenance_base_dataset']['sha256'] == creceipt['provenance_base_sha256'],
     'writer base: file = CL133 plan = CL133 build receipt')
need(sha(guard) == cplan['guard']['sha256'], 'guard: file = CL133 plan')

a3 = (T5 / 'cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md').read_text(encoding='utf-8')
m = re.search(r'`base_dataset_provenance_cl133\.py`（([0-9a-f]{8})）', a3.splitlines()[124])
need(m and sha(base).startswith(m.group(1)), 'writer base: prefix on amendment line 125')
dispatch = DISPATCH.read_text(encoding='utf-8')
m = re.search(r'`base_dataset_provenance_cl133\.py`（`([0-9a-f]{8})…`', dispatch)
need(m and sha(base).startswith(m.group(1)), 'writer base: prefix in dispatch 14')

V = {k.split('/')[-1]: v for k, v in sums(B / 'code/versions/SHA256SUMS.txt').items()}
probe = {}
for line in (B / 'raw/s11/xfer_0001/inputs.sha256').read_text().splitlines():
    h, p = line.split(None, 1)
    probe[p] = h
train_rel = 'thsxw/cl447_wayformer_h5/runtime/train-s02-batch-0001/attempt-2/plan_write.json'
with tarfile.open(B / 'evidence/s12/cl447_b142_evidence.tar.gz') as t:
    train_raw = t.extractfile('mnt_disk1/' + train_rel).read()
    config = t.extractfile('mnt_disk1/thsxw/cl447_wayformer_h5/inputs/wayformer_read_config.json').read()
need(sha(train_raw) == probe[train_rel], 'training plan = the recorded training plan')
train = json.loads(train_raw)['writer']
need(sha(config) == train['read_config']['sha256'], 'read config: file = training plan')
m = re.search(r'`wayformer_read_config\.json`（`([0-9a-f]{8})…`', dispatch)
need(m and sha(config).startswith(m.group(1)), 'read config: prefix in dispatch 14')
entry = (B / 'code/run_full_wayformer_h5.py').read_bytes()
native = (B / 'code/wf_native.py').read_bytes()
need(sha(entry) == V['run_full_wayformer_h5.py'], 'writer entry = versions table')
need(sha(native) == V['wf_native.py'] == train['wf_native']['sha256'], 'wf_native = versions table = training plan')
need(train['e_sha256'] == cplan['e_sha256'], 'E package: training plan = CL133 plan')
for rel, h in cplan['unitraj_source_sha256'].items():
    need(train['unitraj_source_sha256'][rel] == h, 'UniTraj source: ' + rel)
xcheck = (B / 'code/wf_xcheck_v3.py').read_bytes()
need(sha(xcheck) == V['wf_xcheck_v3.py'], 'wf_xcheck_v3 = versions table')
old_driver = cl133('tools/run_cl133_b1.py')

space = [s['result']['dev_reserve_bytes']
         for s in json.loads((B / 'evidence/s12/BATCH_RECEIPT_0011_attempt3.json').read_text())['steps']
         if isinstance(s.get('result'), dict) and 'dev_reserve_bytes' in s['result']]
need(len(set(space)) == 1, 'dev reserve bytes from the training space gate')

dev_root = cplan['scenario_root']
need(dev_root == caccept['scenario_root'], 'scenario root: CL133 plan = CL133 acceptance config')
driver_src = old_driver.decode()
prefix = re.search(r"^OLD_PREFIX = '([^']+)'$", driver_src, re.M).group(1)
expect = {'records': creceipt['provenance']['file_list_entries'], 'added': cresult['A3']['records'],
          'ego': cresult['A2']['new_ego_records']}
product = T + '/real/h5/dev-v1-wayformer-full'
code_binding = lambda name, data: {'path': CODE + '/' + name, 'sha256': sha(data)}

wf_plan = {'schema': 'cl447-s14-wayformer-dev-plan-v1', 'batch_id': cplan['batch_id'], 'python': cplan['python'],
           'guard': code_binding('cl133_guard.py', guard),
           'wf_entry': code_binding('run_full_wayformer_h5.py', entry),
           'wf_native': code_binding('wf_native.py', native),
           'provenance_base_dataset': code_binding('base_dataset_provenance_cl133.py', base),
           'read_config': code_binding('wayformer_read_config.json', config),
           'e_dir': cplan['e_dir'], 'e_sha256': cplan['e_sha256'], 'source_roots': cplan['source_roots'],
           'unitraj_root': cplan['unitraj_root'], 'unitraj_source_sha256': train['unitraj_source_sha256'],
           'manifest_path_prefix': prefix}
real_plan = dict(wf_plan, scenario_root=dev_root, scene_manifest=cplan['scene_manifest'],
                 dataset_mapping=cplan['dataset_mapping'], expected_scene_count=cplan['expected_scene_count'],
                 limit_bytes=space[0], output_root=product, work_dir=T + '/real/work')
jbytes = lambda o: json.dumps(o, indent=1, sort_keys=True).encode()
real_plan_raw = jbytes(real_plan)
ab = str(Path(cplan['output_root']).as_posix())
need(creceipt['h5']['sha256'] == caccept['new_h5']['sha256'], 'AutoBot dev H5: build receipt = acceptance config')
need(creceipt['provenance_jsonl']['sha256'] == caccept['new_provenance']['sha256'],
     'AutoBot dev provenance: build receipt = acceptance config')
need(creceipt['plan_sha256'] == sha(cplan_raw), 'AutoBot dev H5 receipt names the CL133 plan')
shared = {'xcheck': code_binding('wf_xcheck_v3.py', xcheck), 'old_provenance': caccept['old_provenance'],
          'scene_manifest': caccept['scene_manifest'], 'manifest_path_prefix': prefix, 'scenario_root': dev_root,
          'targets': caccept['targets'], 'cbound': caccept['cbound'], 'cl75_receipt': caccept['cl75_receipt'],
          'expect': expect, 'ref': {'h5': creceipt['h5'], 'provenance': creceipt['provenance_jsonl']}}
configs = {
    'real/plan.json': real_plan_raw,
    'real/accept.json': jbytes(dict(shared, mode='real', new={
        'dir': product, 'receipt': product + '/build_receipt.json', 'plan_sha256': sha(real_plan_raw)})),
    'real/ties.json': jbytes({'receipt': product + '/build_receipt.json', 'plan_sha256': sha(real_plan_raw),
                              'read_config': wf_plan['read_config'], 'expected_records': expect['records']}),
    'real/inputs.json': jbytes({
        'scenario_root': dev_root, 'baseline': code_binding('dev_scenes_baseline.txt', baseline),
        'scene_manifest': cplan['scene_manifest'], 'manifest_path_prefix': prefix,
        'expected_scene_count': cplan['expected_scene_count'],
        'bound_files': dict(
            {k: caccept[k] for k in ('targets', 'cbound', 'cl75_receipt', 'old_provenance')},
            dataset_mapping=cplan['dataset_mapping'], read_config=wf_plan['read_config'],
            writer_base=wf_plan['provenance_base_dataset'], writer_entry=wf_plan['wf_entry'], wf_native=wf_plan['wf_native'],
            autobot_provenance=creceipt['provenance_jsonl'],
            **{'E/' + k: {'path': cplan['e_dir'] + '/' + k, 'sha256': v} for k, v in cplan['e_sha256'].items()},
            **{k: {'path': cplan['unitraj_root'] + '/' + k, 'sha256': v} for k, v in train['unitraj_source_sha256'].items()})}),
    'selfcheck/accept.json': jbytes(dict(shared, mode='selfcheck', new={
        'dir': ab, 'receipt': ab + '/build_receipt.json', 'plan_sha256': sha(cplan_raw)})),
    'selfcheck/ties.json': jbytes({'receipt': ab + '/build_receipt.json', 'plan_sha256': sha(cplan_raw),
                                   'read_config': cplan['read_config'], 'expected_records': expect['records']})}
bindings = {'manifest_path_prefix': prefix, 'cl133_plan': cplan, 'wf_plan': wf_plan, 'xcheck': shared['xcheck'],
            'substitute': {'mirror': MIRROR,
                           'train_plan': {'path': MIRROR + '/' + train_rel, 'sha256': sha(train_raw)}}}

code = {'run_full_wayformer_h5.py': entry, 'wf_native.py': native, 'base_dataset_provenance_cl133.py': base,
        'cl133_guard.py': guard, 'wayformer_read_config.json': config, 'wf_xcheck_v3.py': xcheck,
        'dev_scenes_baseline.txt': baseline, 'bindings.json': jbytes(bindings),
        'cl133_driver.sha256': ('%s  run_cl133_b1.py\n' % sha(old_driver)).encode()}
for n in ('run_wf_dev_h5_v1.py', 'accept_wf_dev_v1.py', 'list_map_ties_v1.py', 'check_inputs_v1.py',
          'test_synthetic_v1.py', 'host_info_v1.py', 'make_rehearsal_v1.py', 'pipeline_v1.sh', 'rehearsal_v1.sh'):
    code[n] = (B / 'code/s14' / n).read_bytes()
    need(b'\r\n' not in code[n], 'LF line endings: ' + n)
code['cl133_src.sha256'] = cl133('evidence/step2/src_sha256.txt')
files = {'code/' + n: b for n, b in code.items()}
files.update(configs)
names = {('%s' % n[5:]) if n.startswith('code/') else '../' + n: b for n, b in files.items()}
files['code/FROZEN'] = ''.join('%s  %s\n' % (sha(b), n) for n, b in sorted(names.items())).encode()
bio = io.BytesIO()
with gzip.GzipFile(filename='', mode='wb', fileobj=bio, mtime=0) as z, tarfile.open(fileobj=z, mode='w') as t:
    for n in sorted(files):
        i = tarfile.TarInfo(n)
        i.size, i.mode = len(files[n]), 0o644
        t.addfile(i, io.BytesIO(files[n]))
with open(OUT, 'xb') as f:
    f.write(bio.getvalue())
record = {'schema': 'cl447-s14-deploy-v1', 'script_sha256': sha(Path(__file__).read_bytes()),
          'dispatch_sha256': sha(DISPATCH.read_bytes()), 'target': T, 'rehearsal': REHEARSAL,
          'archive_sha256': sha(bio.getvalue()), 'files': {n: sha(b) for n, b in sorted(files.items())},
          'expect': expect, 'limit_bytes': space[0], 'product': product, 'checks': checks}
with open(RECORD, 'x', encoding='utf-8', newline='\n') as f:
    f.write(json.dumps(record, indent=1, sort_keys=True) + '\n')
print('DEPLOY_ARCHIVE %s checks=%d expect=%s limit=%d' % (record['archive_sha256'], len(checks), expect, space[0]))
