"""Print the deployed smoke source's actual native-anchor metadata and prior config bindings."""

import json
from pathlib import Path


base = Path('/home/thsxw/cl820/cl823/src/unitraj/models/mtr')
for name in ('cluster_64_center_dict_6s.pkl', 'cluster_64_center_dict_8s.pkl'):
    path = base / name
    try:
        info = path.stat()
        record = {'path': str(path), 'bytes': info.st_size, 'exists': True}
    except OSError as error:
        record = {'path': str(path), 'errno': error.errno, 'exists': False}
    print('DEPLOYED_NATIVE_ANCHOR', json.dumps(record, sort_keys=True))
config = json.loads(Path('/home/thsxw/mtr_formal_118/smoke_v1/configs/segment_a_supp05.json').read_bytes())
chain = config['fields']['bound_source_sha256']['value']
print('PRIOR_SMOKE_ANCHOR_BINDINGS', json.dumps({key: value for key, value in chain.items() if 'cluster_64' in key}, sort_keys=True))
