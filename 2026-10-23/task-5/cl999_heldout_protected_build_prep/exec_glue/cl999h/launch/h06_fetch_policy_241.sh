set -u
umask 077
# CL999H supplement 02: print registered/policy.json of the R2 private root as hex for the PC (read only; nothing
# written on 241). Expected digest and size are the registered/policy.json row of DIGESTS_SCAN_CL999H_241.tsv (#6759).
# Checked before any byte is printed: regular file, digest, size, deciding scan classes 0 (same rules as h05).
# Block form as h05: =====BEGIN <name> <sha256> <bytes>===== / hex lines of 128 / =====END <name> <hextext sha256>=====
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
/usr/bin/python3 -I -B - /home/thsxw/cl999_ho7b_decision/label_join_7b_release_20261209_coverage_r2/private_once <<'PY'
import hashlib, os, re, stat, sys

ROOT = sys.argv[1]
REL, WANT, SIZE = 'registered/policy.json', '3dcf5451993a9368853fde1ae4437377ae2f272544b11b909133a2b2af66eec1', 148422
DECIDING = [re.compile(p) for p in (rb'(?<![0-9.])[0-9]{16}(?![0-9])',
                                    rb'[0-9]{4}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}_veh-[0-9]+',
                                    rb'[0-9]{4}\.[0-9]{2}\.[0-9]{2}_veh-[0-9]+', rb'veh-[0-9]', rb'\|[0-9]{16}\|')]
path = os.path.join(ROOT, REL)
if not stat.S_ISREG(os.lstat(path).st_mode):
    print('STOP: not a regular file'); sys.exit(3)
data = open(path, 'rb').read()
sha = hashlib.sha256(data).hexdigest()
hits = sum(len(rx.findall(data)) for rx in DECIDING)
print('CHECK P %s bytes %d digest %s deciding %d' % (REL, len(data), 'MATCH' if sha == WANT and len(data) == SIZE else 'MISMATCH', hits))
if sha != WANT or len(data) != SIZE or hits:
    print('STOP: check failed'); sys.exit(3)
h = data.hex()
lines = [h[i:i + 128] for i in range(0, len(h), 128)]
print('=====BEGIN %s %s %d=====' % (REL, sha, len(data)))
print('\n'.join(lines))
print('=====END %s %s=====' % (REL, hashlib.sha256('\n'.join(lines).encode('ascii')).hexdigest()))
print('PRINTED 1')
PY
echo "python rc $?"
echo "== end $(date '+%F %T %z')"
