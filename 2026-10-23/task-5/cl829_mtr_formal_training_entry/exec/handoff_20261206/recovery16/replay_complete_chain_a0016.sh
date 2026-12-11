#!/usr/bin/env bash
# CL829 WOMD 241, written 2026-12-07 19:46 +0800: read-only replay of run_three_seeds_nas.py complete_chain (:57-84) on the
# real files of attempt a0016 while seed 06 is still training (user request 19:4x, item 2). Same interpreter and the same
# import as the driver (/usr/bin/python3 -I -S -B; lineage_check from evo_nas_cuda_recovery16/entry_evo). The leaf is the
# last checkpoint_complete row of a0016 so far, because run_end_record.json does not exist yet.
# Opens files for reading and lists one directory; writes nothing, sends no signal, touches no process.
date '+%Y-%m-%dT%H:%M:%S%z'
/usr/bin/python3 -I -S -B - <<'CL829_REPLAY'
import hashlib, json, os, sys, traceback
from pathlib import Path

ROOT = Path('/home/thsxw/mtr_formal_241')
PACKAGE = ROOT / 'evo_nas_cuda_recovery16'
CONFIG = PACKAGE / 'MTR_WOMD_S20261006_NAS.json'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


out = {'config_sha256': sha(CONFIG), 'lineage_check_sha256': sha(PACKAGE / 'entry_evo/lineage_check.py')}
document = json.loads(CONFIG.read_bytes())
fields = document['fields']
output = Path(fields['output_dir']['value'])
out['output_dir'] = str(output)
out['run_identity'] = fields['run_identity']['value']
out['max_epochs'] = fields['max_epochs']['value']
runs = sorted(p.name for p in (output / 'runs').iterdir())
out['native_runs'] = runs
out['run_end_record_present'] = [r for r in runs if (output / 'runs' / r / 'run_end_record.json').exists()]
archive = Path(document['mtr']['replica']['path'])
out['archive'] = str(archive)
out['archive_mount_is_mount'] = os.path.ismount('/home/thsxw/labdrive_home')
sys.path.insert(0, str(PACKAGE / 'entry_evo'))
import lineage_check
parents = fields['parent_roots']['value']
if not isinstance(parents, list):
    parents = []
out['parent_root_ids'] = [p['root_id'] for p in parents]
lineage = output / 'RUN_LINEAGE.jsonl'
try:
    view = lineage_check.load_bound_roots(parents + [{'root_id': out['run_identity'], 'path': str(output),
                                                      'lineage_sha256': sha(lineage)}])
    own = [r for r in lineage_check.checkpoints(view['rows']) if r.get('_root_id') == out['run_identity']]
    leaf = own[-1]
    out['leaf'] = {k: leaf[k] for k in ('epoch', 'global_step', 'checkpoint_sha256', 'root_id')}
    chain = lineage_check.main_chain(view['rows'], leaf['checkpoint_sha256'])
    problems = view['problems'] + lineage_check.check_structure(view['rows']) + lineage_check.check_running_prefix(chain)
    out['problems'] = problems
    out['chain_epochs'] = [r['epoch'] for r in chain]
    by_root = {}
    for r in chain:
        by_root.setdefault(r['root_id'], []).append(r['epoch'])
    out['chain_by_root'] = by_root
    present, missing = [], []
    for r in chain:
        replica = archive / (Path(r['checkpoint_path']).name + '.replica')
        digests = Path(str(replica) + '.tensor_digests.json')
        (present if replica.is_file() and digests.is_file() else missing).append(
            {'epoch': r['epoch'], 'replica': replica.is_file(), 'tensor_digests': digests.is_file(), 'name': replica.name})
    out['replicas_present'] = len(present)
    out['replicas_missing'] = missing
except Exception:
    out['exception'] = traceback.format_exc()[-2000:]
print('CL829_REPLAY', json.dumps(out, sort_keys=True))
CL829_REPLAY
echo CL829_REPLAY_END
