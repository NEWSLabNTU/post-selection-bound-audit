nvidia-smi -L
set -eu
date -Ins
CUDA_VISIBLE_DEVICES='' timeout 1200s nice -n 19 ionice -c 2 -n 7 \
    /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import json
import math
from collections import defaultdict

import h5py

path = '/mnt/disk1/thsxw/cl680_mtr_pilot/a/out/0.h5'
field_sizes = defaultdict(set)
maximum_batch_payload = {768: 0, 256: 0}
map_fields = {'map_polylines', 'map_polylines_mask', 'map_polylines_center'}
with h5py.File(path, 'r') as training:
    records = len(training)
    for group in training.values():
        row = {768: 0, 256: 0}
        for key, dataset in group.items():
            shape = tuple(dataset.shape)
            dtype = dataset.dtype
            field_sizes[key].add((shape, dtype.name))
            if dtype.kind not in 'biufc' or key == 'center_objects_type':
                continue
            if key in map_fields and (not shape or shape[0] != 768):
                raise ValueError(f'{key} map dimension expected=768 observed={shape}')
            for cap in row:
                effective_shape = (cap, *shape[1:]) if key in map_fields else shape
                row[cap] += math.prod(effective_shape) * dtype.itemsize
        for cap, size in row.items():
            maximum_batch_payload[cap] = max(maximum_batch_payload[cap], size)

print('RECORDS', records)
print('FIELDS', json.dumps({key: sorted(values) for key, values in field_sizes.items()}, sort_keys=True))
print('MAX_TENSOR_BYTES_PER_RECORD', json.dumps(maximum_batch_payload, sort_keys=True))
PY
date -Ins
