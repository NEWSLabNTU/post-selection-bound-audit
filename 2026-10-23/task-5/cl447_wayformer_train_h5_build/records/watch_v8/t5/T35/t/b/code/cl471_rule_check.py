#!/usr/bin/env python3
"""CL447 supplement 09 item 3: apply CL471's receipt-to-product rule (cl471_wayformer_training/remote/s_receipts.sh,
copied verbatim below) to every fetched BATCH_RECEIPT.json and compare with each receipt's own output_root."""
import glob
import json
import os
import sys

root = sys.argv[1] if len(sys.argv) > 1 else 'code/versions/runtime'
for r in sorted(glob.glob(os.path.join(root, 'train-s02-batch-*', 'attempt-*', 'BATCH_RECEIPT.json'))):
    r = r.replace(os.sep, '/')
    d = json.load(open(r, encoding='utf-8'))
    # --- CL471 rule (verbatim logic) ---
    prod = None
    for s in d.get('steps', []):
        p = s.get('path') if isinstance(s, dict) else None
        if p and '/h5/' in p:
            prod = os.path.basename(p.rstrip('/'))
            break
    w = (d.get('writer') or {}).get('h5') or {}
    if not prod and w.get('path'):
        prod = os.path.basename(os.path.dirname(w['path']))
    # --- end ---
    out = os.path.basename(d.get('output_root', '').rstrip('/'))
    print('%-42s %-6s rule=%s output_root=%s match=%s h5_bytes=%s manifest=%s' % (
        r.split('runtime/')[1], d.get('status'), prod, out, prod == out, d.get('h5_bytes'), d.get('manifest_sha256')))
