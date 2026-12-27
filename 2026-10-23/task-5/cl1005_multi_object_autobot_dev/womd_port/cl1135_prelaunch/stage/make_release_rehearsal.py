"""Release file of the one formal run, made from three inputs (dispatch CL1135, P-8; delivery CL1020-29 section 6.3).
usage: /usr/bin/python3 -I -B make_release.py RULING_PATH RULING_SHA256 SHARED_LOG_START_LINE_SHA256 CONFIG_SHA256
Writes OUT (never overwrites) and prints its path and SHA-256.  Checks both files against the given digests first.
"""
import hashlib
import json
import os
import re
import sys

# ---- literals
CONFIG = '/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/config_reh.json'
RUN_ROOT = '/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/reh/formal/root'
OUT = '/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/reh/formal_release/RELEASE.json'
# ---- end of literals
REGISTERED = ['/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json', '6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588']


def sha(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def no(text):
    print('NOT WRITTEN: ' + text)
    sys.exit(3)


if len(sys.argv) != 5:
    no('four arguments are needed')
ruling, ruling_sha, line_sha, config_sha = sys.argv[1:]
if not all(re.fullmatch('[0-9a-f]{64}', x) for x in (ruling_sha, line_sha, config_sha)):
    no('a digest is not 64 hex characters')
if not os.path.isabs(ruling) or not os.path.isfile(ruling) or sha(ruling) != ruling_sha:
    no('ruling file absent or digest differs')
if sha(CONFIG) != config_sha:
    no('config digest differs')
if sha(REGISTERED[0]) != REGISTERED[1]:
    no('registered release digest differs')
if os.path.lexists(OUT):
    no('release file exists')
os.umask(0o077)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
rel = {'purpose': 'CL1005-WOMD-multi-object-single-read', 'mode': 'real', 'run_root': RUN_ROOT, 'config_sha256': config_sha,
       'registered_release': REGISTERED, 'owner_ruling': [ruling, ruling_sha], 'shared_log_start_line_sha256': line_sha}
with open(OUT, 'x', encoding='utf-8', newline='\n') as f:
    f.write(json.dumps(rel, indent=1, ensure_ascii=False) + '\n')
    f.flush()
    os.fsync(f.fileno())
print(OUT)
print(sha(OUT))
