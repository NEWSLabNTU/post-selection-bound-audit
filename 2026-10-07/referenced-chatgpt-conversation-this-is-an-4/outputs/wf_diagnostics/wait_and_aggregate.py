"""Wait for immutable mode artifacts, then aggregate on CPU."""
import json
from pathlib import Path
import subprocess
import sys
import time

root=Path('/root/autodl-tmp/wf_selector_diagnostics_v1')
deadline=time.monotonic()+1800
while json.loads((root/'mode_progress.json').read_text())['status']!='complete':
    if time.monotonic()>deadline:raise TimeoutError('Mode worker did not complete; inspect modes.log')
    time.sleep(2)
raise SystemExit(subprocess.run([sys.executable,'-u','aggregate.py','--out',str(root)]).returncode)
