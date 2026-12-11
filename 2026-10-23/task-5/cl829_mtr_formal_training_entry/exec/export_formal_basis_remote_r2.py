"""Export a bound reference config and current MTR code/config metadata, never data H5."""

import base64
import hashlib
import json
from pathlib import Path


def export(path, expected, source_root):
    path, source_root = Path(path), Path(source_root)
    raw = path.read_bytes()
    if path.resolve(strict=True) != path or hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError('The reference config differs from its earlier bound bytes')
    files = [item for item in (source_root / 'unitraj').rglob('*')
             if item.is_file() and item.suffix in ('.py', '.cu', '.cpp', '.h', '.so')
             and 'build' not in item.relative_to(source_root).parts]
    files.extend(source_root / name for name in ('unitraj/configs/config.yaml', 'unitraj/configs/method/MTR.yaml',
                 'unitraj/models/mtr/cluster_64_center_dict_6s.pkl', 'unitraj/models/mtr/cluster_64_center_dict_8s.pkl'))
    hashes = {}
    missing_optional = []
    for item in files:
        if not item.exists() and item.name == 'cluster_64_center_dict_8s.pkl':
            missing_optional.append(str(item))
            continue
        if item.resolve(strict=True) != item:
            raise ValueError('The MTR source chain contains a noncanonical path')
        hashes[item.relative_to(source_root).as_posix()] = hashlib.sha256(item.read_bytes()).hexdigest()
    earlier = {key: value['value'] for key, value in json.loads(raw)['fields'].items()}
    if earlier['unitraj_root'] == str(source_root):
        for name, digest in earlier['bound_source_sha256'].items():
            if hashes.get(name) != digest:
                raise ValueError('Previously bound MTR source digest differs: ' + name)
    result = {'missing_optional_native_anchors': missing_optional, 'reference_config': {'path': str(path), 'sha256': expected, 'base64': base64.b64encode(raw).decode()},
              'mtr_source_root': str(source_root), 'bound_source_sha256': hashes}
    print(json.dumps(result, sort_keys=True), flush=True)
