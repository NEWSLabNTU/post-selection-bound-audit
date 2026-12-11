#!/usr/bin/env python3
"""CL447 supplement 09 item 1: per batch and attempt, which driver / config / cross-model-check version produced and
verified it, from the fetched receipts (config_sha256) and configs (wf_code paths + SHA).  Output: markdown table."""
import glob
import hashlib
import json
import os
import sys

root = sys.argv[1] if len(sys.argv) > 1 else 'code/versions'
cfgs = {}
for p in glob.glob(os.path.join(root, 'inputs', 'wf_config_v*.json')):
    raw = open(p, 'rb').read()
    cfgs[hashlib.sha256(raw).hexdigest()] = (os.path.basename(p), json.loads(raw))
rows = []
for r in sorted(glob.glob(os.path.join(root, 'runtime', '*', 'attempt-*', 'BATCH_RECEIPT.json'))):
    raw = open(r, 'rb').read()
    d = json.loads(raw)
    name, c = cfgs.get(d.get('config_sha256'), ('?', {}))
    code = c.get('wf_code', {})
    drv = os.path.basename(code.get('wf_driver.py', {}).get('path', '?'))
    xck = os.path.basename(code.get('wf_xcheck.py', {}).get('path', '?'))
    tool = drv
    if d.get('resumed_from'):
        tool = 'wf_resume_xcheck.py (driver module %s)' % drv
    steps = [s['step'] for s in d.get('steps', [])]
    xcheck_ran = 'shell_XCHECK' in steps
    batch = r.replace(os.sep, '/').split('runtime/')[1].split('/')[0]
    rows.append('| %s | %s | %s | %s (%s) | %s | %s | %s | `%s` |' % (
        batch, d.get('attempt'), d.get('status'), tool, code.get('wf_driver.py', {}).get('sha256', '?')[:8],
        '%s (%s)' % (name, (d.get('config_sha256') or '?')[:8]),
        ('%s (%s)' % (xck, code.get('wf_xcheck.py', {}).get('sha256', '?')[:8])) if xcheck_ran else '— (not reached)',
        (d.get('failure') or '')[:60], hashlib.sha256(raw).hexdigest()[:16]))
print('| batch | attempt | status | driver (SHA) | config (SHA) | cross-model check (SHA) | failure | receipt SHA-256 |')
print('|---|---|---|---|---|---|---|---|')
print('\n'.join(rows))
