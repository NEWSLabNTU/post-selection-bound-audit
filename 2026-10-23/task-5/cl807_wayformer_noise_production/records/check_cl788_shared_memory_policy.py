"""Exercise shared-device memory admission without touching CUDA or the server."""

import importlib.util
from pathlib import Path

source = Path(__file__).resolve().parents[1]/'code/cl788_shared_memory_resume.py'
spec = importlib.util.spec_from_file_location('shared_memory_candidate',source)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def identity(listing, processes, visible):
    if (listing,processes,visible)!=('bound-device','',module.MIG):
        raise ValueError('device identity differs')


occupied = module.GPU_PARENT+', 1234\n'
result = module.admit_device('bound-device',occupied,module.MIG,identity,module.REQUIRED_BYTES)
if result!=[dict(uuid=module.GPU_PARENT,pid=1234)]:
    raise ValueError('occupied device was not admitted with sufficient free memory')
print('PASS occupied_device_at_required_memory')

cases = (
    ('one_byte_below_floor','bound-device',occupied,module.MIG,module.REQUIRED_BYTES-1),
    ('wrong_device','other-device',occupied,module.MIG,module.REQUIRED_BYTES),
    ('wrong_visible','bound-device',occupied,'other-MIG',module.REQUIRED_BYTES),
    ('malformed_process','bound-device','malformed\n',module.MIG,module.REQUIRED_BYTES),
)
for name, listing, processes, visible, free in cases:
    try:
        module.admit_device(listing,processes,visible,identity,free)
    except ValueError as error:
        print('PASS expected_refusal',name,str(error))
    else:
        raise ValueError('expected refusal missing: '+name)
print('CL788_SHARED_POLICY_TEST_PASS cases=5 required_bytes='+str(module.REQUIRED_BYTES))
