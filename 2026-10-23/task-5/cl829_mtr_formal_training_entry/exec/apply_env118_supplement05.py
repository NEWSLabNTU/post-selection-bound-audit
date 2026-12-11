"""Publish a fresh smoke config containing the three exact owner-approved entries."""

import hashlib
import json
import os
import sys
from pathlib import Path


ROOT = Path('/home/thsxw/mtr_formal_118/smoke_v1')
OLD_SHA = 'bc8162fb391cb1d2b0dd3093a1b2c04c2cfda473e08cbfbf5465553228e13081'
TABLE_SHA = '5d0622049eeaec3bd4b85c2fa4c16543538117fb73246b10c895828dc1e5f9a4'


def apply(encoded_table):
    import base64

    if os.uname().nodename != 'newslab-118-server' or os.getuid() != 1000090:
        raise ValueError('Wrong host/account for the CL829 smoke config')
    old = ROOT / 'configs/segment_a_r2.json'
    raw = old.read_bytes()
    if hashlib.sha256(raw).hexdigest() != OLD_SHA:
        raise ValueError('Prior smoke config differs from the stopped bytes')
    raw_table = base64.b64decode(encoded_table, validate=True)
    if hashlib.sha256(raw_table).hexdigest() != TABLE_SHA:
        raise ValueError('Approved environment table differs')
    config = json.loads(raw)
    if config['fields']['approved_environment_exceptions']['value'] != []:
        raise ValueError('Stopped config already contained exceptions')
    config['fields']['approved_environment_exceptions']['value'] = json.loads(raw_table)
    config['fields']['output_dir']['value'] = str(ROOT / 'runs/cl829-smoke-118-a-supp05')
    sys.path.insert(0, str(ROOT / 'entry'))
    import entry_config

    core = {key: value for key, value in config.items() if key != 'mtr'}
    values = entry_config.resolve(core, 'segment')
    entry_config.check_flow(values, 'segment', 'segment')
    target = ROOT / 'configs/segment_a_supp05.json'
    with target.open('x', encoding='utf-8') as stream:
        json.dump(config, stream, ensure_ascii=False, sort_keys=True, indent=2)
        stream.write('\n')
    receipt = json.loads((ROOT / 'prepare_receipt_r2.json').read_bytes())
    receipt.update(kind='CL829_SMOKE_SUPP05_CONFIG', config={
        'path': str(target), 'sha256': hashlib.sha256(target.read_bytes()).hexdigest()},
        prior_config_sha256=OLD_SHA, environment_table_sha256=TABLE_SHA)
    with (ROOT / 'prepare_receipt_supp05.json').open('x', encoding='utf-8') as stream:
        json.dump(receipt, stream, sort_keys=True)
        stream.write('\n')
    print(json.dumps(receipt, sort_keys=True), flush=True)
