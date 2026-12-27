"""Release file of the one formal run (supplement CL1142, P-8; fields of delivery CL1020-29 section 6.3).
usage: /usr/bin/python3 -I -S -B make_release.py RULING_PATH START_LINE_SHA256 CONFIG_SHA256 REGISTERED_PATH REGISTERED_SHA256
The digest of the signature record is the literal below: the coordinator gives it with the approval, fill_ruling_sha.py
puts it in.  Writes OUT and OUT.sha256 (never overwrites) and prints both.  Keep the two files until the close."""
import hashlib
import json
import os
import re
import sys

# ---- literals
RULING_SHA256 = '9515de3024b705da9e98ea99d2bc9bf2e1c4227728705ed3f17bd15ede26887f'
CONFIG = '/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s06/config_reh.json'
RUN_ROOT = '/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s06/reh/formal/root'
OUT = '/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s06/reh/formal_release_2/RELEASE.json'
# ---- end of literals


def sha(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def no(text):
    print('NOT WRITTEN: ' + text)
    sys.exit(3)


def put(p, text):
    with open(p, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())


if len(sys.argv) != 6:
    no('five arguments are needed')
ruling, line_sha, config_sha, reg, reg_sha = sys.argv[1:]
if not re.fullmatch('[0-9a-f]{64}', RULING_SHA256):
    no('the digest of the signature record is not filled in')
if not all(re.fullmatch('[0-9a-f]{64}', x) for x in (line_sha, config_sha, reg_sha)):
    no('a digest is not 64 hex characters')
if not os.path.isabs(ruling) or not os.path.isfile(ruling):
    no('signature record absent')
if sha(ruling) != RULING_SHA256:
    no('signature record differs from the approved digest')
if sha(CONFIG) != config_sha:
    no('config digest differs')
if not os.path.isabs(reg) or not os.path.isfile(reg) or sha(reg) != reg_sha:
    no('registered release absent or digest differs')
if os.path.lexists(OUT) or os.path.lexists(OUT + '.sha256'):
    no('release file exists')
os.umask(0o077)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
put(OUT, json.dumps({'purpose': 'CL1005-WOMD-multi-object-single-read', 'mode': 'real', 'run_root': RUN_ROOT, 'config_sha256': config_sha,
                     'registered_release': [reg, reg_sha], 'owner_ruling': [ruling, RULING_SHA256], 'shared_log_start_line_sha256': line_sha}, indent=1, ensure_ascii=False) + '\n')
put(OUT + '.sha256', '%s  %s\n' % (sha(OUT), OUT))
print(OUT)
print(sha(OUT))
