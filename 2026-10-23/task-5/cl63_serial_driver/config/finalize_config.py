"""Bind the template's PREFLIGHT_REQUIRED items from a read-only preflight result and write the launch config.

argv: <SERIAL_CONFIG_TEMPLATE.json> <preflight.json> <out.json>
preflight.json: {"file_sha256": {"<server path of each sample file_list.pkl>": "<sha256>", ...}}
Only the placeholders listed in the template are filled; every one must get a 64-hex SHA; nothing else changes."""
import hashlib
import json
import re
import sys
from pathlib import Path


def finalize(template, preflight):
    cfg = json.loads(json.dumps(template))
    found = preflight['file_sha256']
    filled = {}
    for entry in cfg['sequence']:
        sample = entry.get('sample')
        if sample and sample['file_list']['sha256'] == 'PREFLIGHT_REQUIRED':
            digest = found.get(sample['file_list']['path'])
            if not isinstance(digest, str) or not re.fullmatch('[0-9a-f]{64}', digest):
                raise ValueError('no preflight SHA for ' + sample['file_list']['path'])
            sample['file_list']['sha256'] = digest
            filled[sample['file_list']['path']] = digest
    if set(found) != set(filled):
        raise ValueError('preflight lists files the template does not ask for: %s' % sorted(set(found) - set(filled)))
    if len(filled) != len(template['preflight_required']['items']):
        raise ValueError('not every preflight item was bound')
    cfg['status'] = 'BOUND_FOR_REVIEW'
    cfg['preflight_required'] = {'items': [], 'bound_from_template_sha256':
                                 hashlib.sha256(json.dumps(template, sort_keys=True).encode('utf-8')).hexdigest()}
    return cfg


def main(argv):
    template = json.loads(Path(argv[1]).read_text(encoding='utf-8'))
    cfg = finalize(template, json.loads(Path(argv[2]).read_text(encoding='utf-8')))
    raw = json.dumps(cfg, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    with open(argv[3], 'xb') as handle:
        handle.write(raw)
    print(argv[3], hashlib.sha256(raw).hexdigest())


if __name__ == '__main__':
    main(sys.argv)
