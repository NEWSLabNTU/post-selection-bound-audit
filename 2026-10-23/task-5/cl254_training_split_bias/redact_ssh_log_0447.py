"""redact_ssh_log_0447.py: replaces the gzip + base64 line of the unstripped SUMMARY_DEV.json in
phase_b/ssh_log/0447_10.4.42.241/stdout.txt by one line of explanation and records the change in meta.json
(original stdout_sha256 kept; new SHA, time and reason added).  User instruction 2026-11-18.  Runs once."""
import base64
import gzip
import hashlib
import json
import os
import time

H = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(os.path.dirname(H), 'cl131_post_seed2_tools', 'phase_b', 'ssh_log', '0447_10.4.42.241')
sp, mp = os.path.join(D, 'stdout.txt'), os.path.join(D, 'meta.json')
raw = open(sp, 'rb').read()
meta = json.load(open(mp, encoding='utf-8'))
old = hashlib.sha256(raw).hexdigest()
if old != meta['stdout_sha256'] or 'stdout_redaction' in meta:
    raise SystemExit('stdout.txt is not the recorded original (or already redacted)')
lines = raw.split(b'\n')
i = [k for k, l in enumerate(lines) if l.strip() == b'=== B64 SUMMARY_DEV']
if len(i) != 1:
    raise SystemExit('marker')
payload = lines[i[0] + 1]
inner = hashlib.sha256(gzip.decompress(base64.b64decode(payload.strip()))).hexdigest()
if inner != 'bc9d630124653061391a5133713b1cfd34360811e9d1f4c0d1bc9059b03c534b':
    raise SystemExit('payload is not the unstripped SUMMARY_DEV.json: %s' % inner)
note = ('[redacted 2026-11-18: gzip + base64 of the unstripped SUMMARY_DEV.json (sha256 bc9d6301...c534b, %d base64 characters) '
        'removed on the user\'s instruction; the stripped file is ee94bc83...0ab2; see meta.json and DEV_TRUTH_ACCESS_LOG.md entry 39]'
        % len(payload.strip())).encode('utf-8')
lines[i[0] + 1] = note + (b'\r' if payload.endswith(b'\r') else b'')
new = b'\n'.join(lines)
open(sp, 'wb').write(new)
meta['stdout_redaction'] = {
    'original_stdout_sha256': old, 'original_bytes': len(raw),
    'redacted_stdout_sha256': hashlib.sha256(new).hexdigest(), 'redacted_bytes': len(new),
    'modified': time.strftime('%Y-%m-%dT%H:%M:%S%z'),
    'removed': 'the one line after "=== B64 SUMMARY_DEV": gzip + base64 of SUMMARY_DEV.json bc9d630124653061391a5133713b1cfd34360811e9d1f4c0d1bc9059b03c534b',
    'reason': 'CL254: quantiles of four dev T1 cells with <= 4 windows in that file determine per-window u_x (dev truth relative to a '
              'label-free extrapolation); user instruction 2026-11-18 to redact. The top-level stdout_sha256 is the original record and '
              'no longer matches stdout.txt; index.jsonl is unchanged.',
    'tool': 'cl254_training_split_bias/redact_ssh_log_0447.py'}
open(mp, 'w', encoding='utf-8').write(json.dumps(meta, indent=1))
print(json.dumps(meta['stdout_redaction'], indent=1))
