"""CL1110 section 4, point 4: does the device name enter the scientific binding?  Uses the resume entry's own functions on seed 08's configuration.  Local, read-only.
usage: python -B check_mig_in_binding.py REGISTERED_BINDING_SHA256   (from the first line of seed 08's own lineage on 142)"""
import copy
import json
import sys
from pathlib import Path

EXEC = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(EXEC / 'mtr0708_autoresume_20261212/entry_resume'))
import entry_checkpoint
import entry_config

doc = json.loads((EXEC / 'nuplan_mig08_acceptance_20261206/configs/r2/MTR_NUPLAN_S20261008_CANDIDATE.json').read_bytes())


def binding(d):
    values = entry_config.resolve({k: x for k, x in d.items() if k != 'mtr'}, 'train')
    values['mtr'] = d['mtr']
    return entry_checkpoint.binding_config_sha256(values)


def changed(name, change):
    d = copy.deepcopy(doc)
    change(d['fields'])
    h = binding(d)
    print('%-34s %s %s' % (name, h, 'SAME' if h == first else 'DIFFERENT'))
    return h != first


first = binding(doc)
print('%-34s %s %s' % ('as bound', first, 'EQUALS_THE_RUN' if first == sys.argv[1] else 'DIFFERS_FROM_THE_RUN'))
env = changed('another MIG device', lambda f: f['required_process_env']['value'].update(CUDA_VISIBLE_DEVICES='MIG-00000000-c4d5-5325-8248-9d6294931ce8'))
out = changed('another output folder', lambda f: f['output_dir'].update(value='/tmp3/elsewhere'))
print('required_process_env left out of the binding: %s' % ('required_process_env' in entry_checkpoint.BINDING_OUT))
print('RESULT: %s' % ('DEVICE_NAME_IS_IN_THE_BINDING' if env and not out else 'DEVICE_NAME_IS_NOT_IN_THE_BINDING'))
