set -eu
t=/mnt/evo/thsxw/cl436_a_dev35
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
"$py" -I -B - <<'PYEOF'
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import sys

task = Path('/mnt/evo/thsxw/cl436_a_dev35')
sys.path.insert(0, str(task / 'tools/exec'))
from cl888_rehearsal_capacity import RAM_FLOOR, check_write, site_observation

site = {'host': 'newslab-server-241', 'budget': {'ram_bytes': RAM_FLOOR, 'disk_bytes': 8500000000},
        'pending_stage_bytes': 0}
if site_observation(site)['status'] != 'pass':
    raise SystemExit('CL889 source-stage capacity')
data = Path('/mnt/evo/thsxw/womd_eval/formal_v1')
cache = data / 'cache'
cache_sha = 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'
marker_sha = 'cb0f3fdda9748fe544624e43f13aa6de7a3388118f62008592b02ffe5ff04a83'
ident = '018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5'
ledger_pins = {
    '20261006': ('phase_b_r3', 'a540ac6f084f4ca96a01b39f148b343a2d430fea234e9d567174e7492bb9dba9',
                 '54f2277a5b8521217dc2f8d066ecbfa7f2c8d6f6ec33746932b5260d4e841fe1'),
    '20261007': ('phase_b_r3', 'e312c05e1b2de6e4a1e1592887542d2357003989f69e6018c898ab6938b682eb',
                 'd1a0bd25ac81db95f7bac65dc919f5a87805a1f3e3580cb7baffa8eafca1f307'),
    '20261008': ('phase_b_s3', '377c0ffb857496769b7cd9d25ab4eb2c0deb10ac4451ff3859ffc6a93bdfa616',
                 'f9878fb40e41ceb8e990df0908bfb97f5c5599b08c2340ed969604a24d98165c'),
}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def verify(file, expected=None):
    if file.resolve(strict=True) != file or not file.is_file():
        raise SystemExit('CL889 source path identity')
    raw = file.read_bytes()
    if expected is not None and digest(raw) != expected:
        raise SystemExit('CL889 source digest mismatch')
    return raw


def save(file, raw):
    check_write(len(raw))
    if task not in file.parents or file.resolve() != file:
        raise SystemExit('CL889 stage write path')
    file.parent.mkdir(parents=True, exist_ok=True)
    with file.open('xb') as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())


def save_json(file, doc):
    save(file, (json.dumps(doc, sort_keys=True) + '\n').encode())


def ref(file):
    return {'path': str(file), 'sha256': digest(verify(file))}


def leaf(path, pin, group):
    if not re.fullmatch('[0-9a-f]{64}', pin):
        raise SystemExit('CL889 inventory pin')
    return {'path': str(path), 'sha256': pin, 'group': group}


bindings = task / 'bindings'
deploy = json.loads(verify(bindings / 'DEPLOY_RECEIPT.json',
                           'b4ce7e7a4b13aef6cb9a7eee37aeab16928d30428f145b54ff97edc1bc3891ea'))
cohort = task / 'inputs/census'
index_path = cache / 'WINDOWS.jsonl'
rows = [json.loads(line) for line in verify(index_path, cache_sha).splitlines()]
if len(rows) != 5858:
    raise SystemExit('CL889 cache count')
census = {(row['superset_index'], row['scenario_id']) for row in rows}
done = verify(data / 'DONE_windows', marker_sha).decode('ascii').splitlines()
stage0_sha, = [s.split()[0] for s in done if s.split()[-1] == 'stage0/windows.jsonl']
stage0 = data / 'stage0/windows.jsonl'
excluded = data / 'EXCLUDED_INPUT_WINDOWS.jsonl'
stage_raw = verify(stage0, stage0_sha)
excluded_raw = verify(excluded)
exclude_sha = digest(excluded_raw)
native = [json.loads(row) for row in excluded_raw.splitlines()]
all_rows = [json.loads(row) for row in stage_raw.splitlines()]
exceptions = {(row['superset_index'], row['scenario_id']) for row in native}
if (len(native) != 9 or len(all_rows) != 5867 or census & exceptions
        or {(r['superset_index'], r['scenario_id']) for r in all_rows} != census | exceptions):
    raise SystemExit('CL889 source census')

ledger_cfg = {}
inventory = [leaf(index_path, cache_sha, 'cache'), leaf(cohort / 'stage0/windows.jsonl', stage0_sha, 'stage0'),
             leaf(cohort / 'EXCLUDED_INPUT_WINDOWS.jsonl', exclude_sha, 'exclusions')]
roots = [cache, cohort]
for seed, (phase, index_sha, header_sha) in ledger_pins.items():
    ledger = data / phase / f'ledger_{seed}'
    group = 'original_' + seed[-2:]
    roots.append(ledger)
    index = json.loads(verify(ledger / 'INDEX.json', index_sha))
    verify(ledger / 'HEADER.json', header_sha)
    verify(ledger / 'ACTION_IDENTITIES.jsonl', ident)
    if len(index) != 5858 or {(r['superset_index'], r['scenario_id']) for r in index} != census:
        raise SystemExit('CL889 ledger census')
    for name, pin in (('INDEX.json', index_sha), ('HEADER.json', header_sha), ('ACTION_IDENTITIES.jsonl', ident)):
        inventory.append(leaf(ledger / name, pin, group))
    seen = set()
    for row in index:
        name = row['file']
        rel = PurePosixPath(name)
        if (rel.is_absolute() or '..' in rel.parts or '\\' in name or rel.suffix != '.npz' or name in seen
                or re.search('truth|sealed|confirmation|judgement', name, re.I)):
            raise SystemExit('CL889 index shard path')
        seen.add(name)
        inventory.append(leaf(ledger / rel, row['sha256'], group))
    ledger_cfg[seed] = {'dir': str(ledger), 'index_sha256': index_sha, 'header_sha256': header_sha,
                        'identities_sha256': ident}
save(cohort / 'stage0/windows.jsonl', stage_raw)
save(cohort / 'EXCLUDED_INPUT_WINDOWS.jsonl', excluded_raw)
provenance = {'stage0': {'path': str(stage0), 'sha256': stage0_sha},
              'excluded': {'path': str(excluded), 'sha256': exclude_sha},
              'stage0_producer_marker': {'path': str(data / 'DONE_windows'), 'sha256': marker_sha}}
save_json(bindings / 'source_census_provenance.json', provenance)
source = bindings / 'source_plan.json'
save_json(source, {'purpose': 'CL436-A-source', 'mode': 'standin',
                   'protected_roots': [str(data / 'converted'), '/home/thsxw/cl131/cl308_womd_noise_w1/work'],
                   'label_free_roots': [str(root) for root in roots], 'inventory': inventory,
                   'source_census_provenance': ref(bindings / 'source_census_provenance.json'),
                   'inputs': {'ledgers': ledger_cfg, 'formal_root': str(cohort),
                              'cache': {'dir': str(cache), 'index_sha256': cache_sha, 'expected_n': 5858},
                              'stage0': ['stage0/windows.jsonl', stage0_sha],
                              'excluded': ['EXCLUDED_INPUT_WINDOWS.jsonl', exclude_sha]}})
approval = bindings / 'source_approval.json'
save_json(approval, {'purpose': 'CL436-A-source-approval-r5', 'source_plan': ref(source),
                     'tools_manifest': deploy['tools_manifest'], 'environment': deploy['environment'],
                     'python': deploy['python'], 'operator_authorization': ref(bindings / 'authorizations/CL889.md')})
print(json.dumps({'status': 'pass', 'source_plan': ref(source), 'source_approval': ref(approval),
                  'inventory_leaves': len(inventory)}, sort_keys=True))
PYEOF
set -C
s256=$(sha256sum -- "$t/bindings/source_approval.json")
cd "$t/deploy/dev35"
setsid nohup nice -n 19 ionice -c2 -n7 bash -c '
  "$1" -B "$2/tools/exec/prepare_a.py" source "$2/bindings/source_approval.json" "$3"
  rc=$?
  printf "%s\n" "$rc" > "$2/source_stage.exit"
  exit "$rc"
' _ "$py" "$t" "${s256%% *}" < /dev/null > "$t/source_stage.out" 2>&1 &
printf 'stage_pid=%s\n' "$!"
