"""Why ref_c of the MIG acceptance was refused: recompute the entry's binding digest on the PC, no server, no GPU.
Uses the entry's own entry_config.resolve and entry_checkpoint.binding_config_sha256 (same bytes as ref_a/entry) on the deployed ref_a configuration.
usage: python -B diagnose_refc_binding.py ENTRY_DIR REF_A_S2_BOUND.json EXPECTED_ENTRY_CHECKPOINT_SHA EXPECTED_CONFIG_SHA RECORDED_BINDING"""
import copy
import hashlib
import json
import sys
from pathlib import Path

entry, cfg, ck_sha, cfg_sha, recorded = Path(sys.argv[1]), Path(sys.argv[2]), *sys.argv[3:6]
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
if sha(entry / 'entry_checkpoint.py') != ck_sha or sha(cfg) != cfg_sha:
    sys.exit('input digest differs')
sys.path.insert(0, str(entry))
import entry_checkpoint as K
import entry_config as C

raw = json.loads(cfg.read_bytes())
PENDING = '__PENDING_DECISION__'


def digest(doc, mode):
    values = C.resolve({k: x for k, x in doc.items() if k != 'mtr'}, mode)
    values['mtr'] = doc['mtr']
    return K.binding_config_sha256(values)


def resumed(doc, replica_changed):
    """The changes prepare_c of accept_mig08.py makes, with or without its replica line."""
    d = copy.deepcopy(doc)
    f, m = d['fields'], d['mtr']
    parent = f['output_dir']['value']
    for k, v in dict(run_identity='cl829-nuplan-mig08-ref_a-c', output_dir=parent[:-1] + 'c', parent_roots=[dict(root_id='cl829-nuplan-mig08-ref_a-a', path=parent, lineage_sha256='0' * 64)],
                     verification_roots=[], approved_verification_rule_version='cl94-crossroot-v1').items():
        f[k]['value'] = v
    m.update(restart={'path': 'r', 'sha256': '0' * 64}, mount_status_path='c')
    if replica_changed:
        m['replica'] = dict(m['replica'], path=m['replica']['path'].rsplit('/', 1)[0] + '/ref_c')
    return d


a = digest(raw, 'segment')
print('REPLICA_PATH_REF_A', raw['mtr']['replica']['path'])
print('BINDING ref_a recomputed', a, 'equals recorded run_start:', a == recorded)
bad, good = digest(resumed(raw, True), 'resume'), digest(resumed(raw, False), 'resume')
print('BINDING ref_c as it ran (replica path changed)', bad, 'equals ref_a:', bad == a)
print('BINDING ref_c without the replica change      ', good, 'equals ref_a:', good == a)
print('DIAGNOSIS', 'CONFIRMED' if a == recorded and bad != a and good == a else 'NOT_CONFIRMED')
