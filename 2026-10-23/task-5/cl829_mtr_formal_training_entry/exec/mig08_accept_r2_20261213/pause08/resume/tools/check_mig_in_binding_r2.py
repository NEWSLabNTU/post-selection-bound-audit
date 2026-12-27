"""supersedes check_mig_in_binding.py (stopped at the entry's own path check, which wants Linux paths; it printed no result).  Now run on 142, and the MTR
options pass the entry's own check_options as in the real start.
CL1110 section 4, point 4: does the device name enter the scientific binding?  Uses the resume entry's own functions on seed 08's configuration.  Read-only.
usage: /usr/bin/python3 -I -S -B check_mig_in_binding_r2.py EXEC_FOLDER REGISTERED_BINDING_SHA256   (from the first line of seed 08's own lineage)"""
import copy
import json
import sys
from pathlib import Path

EXEC = Path(sys.argv[1])
sys.path.insert(0, str(EXEC / 'mtr0708_autoresume_20261212/entry_bound_142'))
import entry_checkpoint
import entry_config
import mtr_runtime

doc = json.loads((EXEC / 'nuplan_mig08_acceptance_20261206/configs/r2/MTR_NUPLAN_S20261008_CANDIDATE.json').read_bytes())


def binding(d):
    values = entry_config.resolve({k: x for k, x in d.items() if k != 'mtr'}, 'train')
    values['mtr'] = mtr_runtime.check_options(values, d['mtr'], 'train', {})
    return entry_checkpoint.binding_config_sha256(values)


def changed(name, change):
    d = copy.deepcopy(doc)
    change(d['fields'])
    h = binding(d)
    print('%-34s %s %s' % (name, h, 'SAME' if h == first else 'DIFFERENT'))
    return h != first


first = binding(doc)
print('%-34s %s %s' % ('as bound', first, 'EQUALS_THE_RUN' if first == sys.argv[2] else 'DIFFERS_FROM_THE_RUN'))
env = changed('another MIG device', lambda f: f['required_process_env']['value'].update(CUDA_VISIBLE_DEVICES='MIG-00000000-c4d5-5325-8248-9d6294931ce8'))
out = changed('another free disk floor', lambda f: f['budget_log_reserve_bytes'].update(value=f['budget_log_reserve_bytes']['value'] + 1))
print('required_process_env left out of the binding: %s' % ('required_process_env' in entry_checkpoint.BINDING_OUT))
print('RESULT: %s' % ('DEVICE_NAME_IS_IN_THE_BINDING' if env and not out and first == sys.argv[2] else 'NOT_SHOWN'))
