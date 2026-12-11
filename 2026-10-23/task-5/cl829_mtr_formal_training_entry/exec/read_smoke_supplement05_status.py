"""Read current CL829 smoke files and GPU occupancy without changing remote state."""

import hashlib
import json
import os
import subprocess
from pathlib import Path


ROOT = Path('/home/thsxw/mtr_formal_118/smoke_v1')


def main():
    if os.uname().nodename != 'newslab-118-server':
        raise ValueError('Expected the 118 host')
    log = ROOT / 'control/segment_a_supp05_stdout.txt'
    if log.is_file():
        with log.open('rb') as stream:
            size = log.stat().st_size
            stream.seek(max(0, size - 14000))
            tail = stream.read().decode('utf-8', errors='replace')
        print('STDOUT_TAIL', json.dumps({'bytes': size, 'tail': tail}), flush=True)
    run = ROOT / 'runs/cl829-smoke-118-a-supp05'
    lineage = run / 'RUN_LINEAGE.jsonl'
    print('SMOKE_FILES', json.dumps({'root_exists': run.exists(), 'lineage_exists': lineage.is_file(),
                                    'checkpoints': sorted(p.name for p in (run / 'checkpoints').glob('*'))}), flush=True)
    raw = subprocess.check_output(['nvidia-smi', '--query-compute-apps=gpu_uuid,pid,used_gpu_memory',
                                   '--format=csv,noheader'], text=True)
    print('COMPUTE_APPS', json.dumps(raw), flush=True)


if __name__ == '__main__':
    main()
