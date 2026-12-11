"""Republish the refused smoke configuration under a fresh name."""

import hashlib
import json
import os
import sys
from pathlib import Path


ROOT = Path('/home/thsxw/mtr_formal_118/smoke_v1')
ORIGINAL_SHA = 'e81a41d687ae625a0471cc4bd767d7be29de77137f22a50c0341f3f46867abd3'


def main():
    if os.uname().nodename != 'newslab-118-server' or os.getuid() != 1000090:
        raise ValueError('Smoke config repair on wrong host or account')
    original = ROOT / 'configs/segment_a.json'
    contents = original.read_bytes()
    if hashlib.sha256(contents).hexdigest() != ORIGINAL_SHA:
        raise ValueError('First smoke configuration bytes differ')
    original_receipt = json.loads((ROOT / 'prepare_receipt.json').read_bytes())
    document = json.loads(contents)
    fields = document['fields']
    before = fields['local_budget']['value']['free_floor_bytes']
    if before != 0 or fields['first_seed_lineage_sha256']['value'] is not None:
        raise ValueError('Refused smoke values differ from the saved diagnosis')
    fields['first_seed_lineage_sha256']['value'] = '__PENDING_DECISION__'
    fields['local_budget']['value']['free_floor_bytes'] = 1
    fields['output_dir']['value'] += '-r2'
    sys.path.insert(0, str(ROOT / 'entry'))
    import entry_config

    core = {key: value for key, value in document.items() if key != 'mtr'}
    values = entry_config.resolve(core, 'segment')
    entry_config.check_flow(values, 'segment', 'segment')
    corrected = ROOT / 'configs/segment_a_r2.json'
    with corrected.open('x', encoding='utf-8') as stream:
        json.dump(document, stream, ensure_ascii=False, sort_keys=True, indent=2)
        stream.write('\n')
    fact = {'path': str(corrected), 'sha256': hashlib.sha256(corrected.read_bytes()).hexdigest()}
    corrected_receipt = {**original_receipt, 'kind': 'CL829_SMOKE_PREPARED_R2', 'config': fact,
                         'supersedes_config_sha256': ORIGINAL_SHA}
    with (ROOT / 'prepare_receipt_r2.json').open('x', encoding='utf-8') as stream:
        json.dump(corrected_receipt, stream, sort_keys=True)
    print(json.dumps(corrected_receipt, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
