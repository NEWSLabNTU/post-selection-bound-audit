import time,subprocess
from pathlib import Path
r=Path('/root/autodl-tmp/selector_selection_conditioned_v1')
p=Path('/proc/1666/cmdline')
while p.exists() and b'orchestrate.py' in p.read_bytes():time.sleep(5)
assert (r/'results/tables/summary.json').exists(), 'Original training/report failed before count audit'
subprocess.run(['/root/autodl-tmp/selector_listwise_v1/env/bin/python','-u',str(r/'audit_repair.py')],check=True)
