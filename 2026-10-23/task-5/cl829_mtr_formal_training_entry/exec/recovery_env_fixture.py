"""PC process-inheritance fixture; deliberately no Linux or CUDA claim."""

import json
import os
import subprocess
import sys
from pathlib import Path


policy_file = Path(sys.argv[1])
generation = int(sys.argv[2])
environment = json.loads(policy_file.read_bytes())
observed = {key: os.environ.get(key) for key in environment}
if observed != environment or not sys.flags.no_site or not sys.flags.isolated or not sys.dont_write_bytecode:
    raise RuntimeError('Local fixture effective startup differs')
with (Path(environment['CUDA_CACHE_PATH']) / ('fixture_' + str(generation))).open('x') as handle:
    handle.write('synthetic cache\n')
print('LOCAL_ENV_FIXTURE', json.dumps({'generation': generation, 'pid': os.getpid(),
                                    'environment': observed, 'normal_site_executed': False}, sort_keys=True), flush=True)
if generation == 1:
    subprocess.run([sys.executable, '-I', '-S', '-B', __file__, str(policy_file), '2'],
                   env=dict(os.environ), check=True, timeout=15)
