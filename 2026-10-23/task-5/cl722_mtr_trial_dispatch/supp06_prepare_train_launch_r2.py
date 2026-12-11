"""Bind every production batch or shard to its read-only source and write a launch request."""

import argparse
import hashlib
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
T5 = HERE.parent
PILOT = T5 / 'cl680_cl678_mtr_pilot_build_exec'
WF = T5 / 'cl447_wayformer_train_h5_build'
OUT = HERE / 'records/supp06_20261129'
ROOTS = {'nuplan': '/mnt/disk1/thsxw/cl722_supp06_20261129', 'womd': '/home/thsxw/cl722_supp06_20261129'}
HOST_LOG = {'nuplan': T5 / 'cl131_post_seed2_tools/phase_b/ssh_log/3214_10.4.42.243',
            'womd': T5 / 'cl250_womd_eval_ledger_forward/phase_b/ssh_log/0188_10.4.42.241'}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def observations(mode, prefix):
    directory = HOST_LOG[mode]
    raw = (directory / 'stdout.txt').read_bytes()
    info = json.loads((directory / 'meta.json').read_bytes())
    assert info['rc'] == 0 and info['stdout_sha256'] == sha(raw)
    return [json.loads(line.removeprefix(prefix + ' ')) for line in raw.decode().splitlines() if line.startswith(prefix + ' ')]


def nuplan():
    full = (WF / 'records/final20/final_table_v2.out.md').read_text(encoding='utf-8', errors='replace')
    expectations = {}
    for line in full.splitlines():
        match = re.match(r'^\| (00(?:0[1-9]|1[0-9]|20)) \|', line)
        if not match:
            continue
        columns = [s.strip() for s in line.split('|')][1:-1]
        if len(columns) != 15:
            continue
        key = 'train-s02-batch-' + columns[0]
        assert key not in expectations
        expectations[key] = int(columns[3].replace(',', '')), re.search('[0-9a-f]{16}', columns[13])[0]
    assert len(expectations) == 20 and sum(c for c, _ in expectations.values()) == 705832
    source_sets = {r['batch_id']: {fld: r[fld] for fld in ('scenario_root', 'scene_manifest', 'dataset_mapping')}
                   for r in json.loads((WF / 'deploy/wf_config_v4.json').read_bytes())['batches']}
    for filename in ('wf_config_v5b.json', 'wf_config_v5c.json', 'wf_config_v5d.json', 'wf_config_v5e.json', 'wf_config_v5g.json'):
        for item in json.loads((WF / 'deploy' / filename).read_bytes())['batches']:
            assert all(item[fld] == value for fld, value in source_sets[item['batch_id']].items() if fld in item)
    work = []
    rows = observations('nuplan', 'SUPP06_NUPLAN_SOURCE')
    assert len(rows) == 20 and len({r['batch'] for r in rows}) == 20
    for row in rows:
        label, count = row['batch'], row['scenes']
        latest, prefix = expectations[label]
        gold = [r for r in row['wf_refs'] if r['sha256'].startswith(prefix)]
        assert count > 0 and count == row['present_scenes'] and row['manifest_schema'] and len(gold) == 1
        bindings = {}
        for name, facts in row['files'].items():
            assert facts['observed'] == facts['expected'] == source_sets[label][name]['sha256']
            assert facts['path'] == source_sets[label][name]['path']
            bindings[name] = {'path': facts['path'], 'sha256': facts['expected']}
        assert row['scene_root'] == source_sets[label]['scenario_root']
        if label.endswith('0001'):
            assert gold[0]['sha256'] == 'c19fa662cefd2d767f234c490a85bcac413a222a2cf2f0438816a12a48de6e4c'
            continue
        work.append({'batch': label, 'scenes': count, 'scene_root': row['scene_root'], 'wayformer': gold[0],
                     'reference_rows': latest, **bindings})
    assert len(work) == 19
    return work


def womd():
    rows = observations('womd', 'SUPP06_WOMD_TRAIN_SOURCE')
    assert len(rows) == len({r['shard'] for r in rows}) == 100 and sum(r['identity_rows'] for r in rows) == 486484
    result = []
    for row in rows:
        assert row['conversion_failures'] == 0 and row['conversion_stop'] is False and len(row['metadata_present']) == 4
        result.append({'shard': row['shard'], 'identity_rows': row['identity_rows'], 'scenes': row['converted']})
    return result


def payload(source, name):
    delimiter = 'SUPP06_' + name.upper().replace('.', '_')
    if not source.endswith(b'\n') or b'\r' in source or delimiter.encode() in source:
        raise ValueError('Invalid file for exact heredoc transfer')
    return f"cat > {name} <<'{delimiter}'\n".encode() + source + f'{delimiter}\n'.encode()


def emit_request(mode, shared, work):
    root = ROOTS[mode]
    paths = {name: PILOT / 'code' / name for name in ('mtr_read_config.json', 'mtr_build.py', 'run_measured.py')}
    paths.update({name: HERE / name for name in ('supp06_build_train.py', 'supp06_pack_training.py')})
    sources = {name: path.read_bytes() for name, path in paths.items()}
    assert sha(sources['mtr_build.py']) == '88bea1269e51b378a5b682eee1ac7d8e31f49080ec1523d693baa826356f86f6'
    assert sha(sources['mtr_read_config.json']) == 'c8e7364b1697ada463f8ee00d7bd51bff5cf018209d8f77e44aa5635edb8f97b'
    bound = json.dumps({'shared': shared, 'work': work, 'files': {k: sha(v) for k, v in sources.items()}}, indent=2, sort_keys=True)
    sources['build_bindings.json'] = (bound + '\n').encode()
    bound_sha = sha(sources['build_bindings.json'])
    python = shared['python'] if mode == 'nuplan' else shared['python'].replace('/mnt/disk1/', '/mnt/evo/')
    boot = f'''set -euo pipefail
nvidia-smi -L
date -Ins
umask 077
test ! -e {root}
mkdir -m 700 {root}
cd {root}
set -C
mkdir -m 700 products tmp cache
'''.encode()
    for name, source in sources.items():
        boot += payload(source, name)
        boot += f"printf '%s  %s\\n' {sha(source)} {name} | sha256sum -c -\n".encode()
    boot += b'''export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export TMPDIR="$PWD/tmp" XDG_CACHE_HOME="$PWD/cache" MPLCONFIGDIR="$PWD/cache" XDG_CONFIG_HOME="$PWD/cache"
'''
    if mode == 'womd':
        boot += b'export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet\n'
    boot += f'''ulimit -v 16777216
setsid nohup timeout 160h ionice -c3 nice -n 19 {python} -B supp06_build_train.py {mode} {bound_sha} > build.log 2>&1 < /dev/null &
printf '%s\\n' "$!" > build.pid
printf 'SUPP06_BUILD_LAUNCH_REQUESTED %s %s\\n' "$!" '{mode}'
date -Ins
'''.encode()
    for name, content in [(mode + '_launch.sh', boot), (mode + '_bindings.json', sources['build_bindings.json'])]:
        target = OUT / name
        with target.open('xb') as dest:
            dest.write(content)
        print('SUPP06_BIND', name, sha(content), flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=('nuplan', 'womd'))
    args = parser.parse_args()
    original = (PILOT / 'plans/plan_a.json').read_bytes()
    assert sha(original) == '38fbdbe73ed480ad231f6d5219b2c32ce986d3f46c618815690465110614d35c'
    plan = json.loads(original)
    shared = {key: plan[key] for key in ('mode', 'python', 'unitraj_root', 'unitraj_source_sha256')}
    work = nuplan() if args.mode == 'nuplan' else womd()
    OUT.mkdir(exist_ok=True)
    emit_request(args.mode, shared, work)
    print('SUPP06_WORK_SCOPE', args.mode, len(work), sum(r['scenes'] for r in work))


if __name__ == '__main__':
    main()
