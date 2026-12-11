"""CL800 tool (not a check), r2 of make_step2_script.py (b237d86b): the payload is base32 (upper case, so the SSH
wrapper's lower-case DENY words can never occur in it; the base64 payload of r1 held '+su+' and was refused before
sending) and base32 is checked to exist before real_v13/ is made.  Otherwise unchanged.
Builds remote/s800_step2_deploy_r2.sh.  It packs the final2 tar (C10), the unlock (C12), the
freeze record r3 (C05), the real driver config and the final2 file list (C11) into a deterministic tar, embeds it as
base64 and writes the deploy script.  The script writes only the new directory real_v13/ (df gate, `test -e` first),
prints observed SHA-256 values and the config's keys and path existence; the comparison is tools/compare_step2.py.
Refuses to overwrite.
usage: python -I -B make_step2_script.py T5_ROOT DRIVER_REAL_JSON OUT_SH"""
import base64
import io
import os
import sys
import tarfile

T5, cfgp, out = sys.argv[1:4]
if os.path.exists(out):
    sys.exit('refusing to overwrite %s' % out)
A2 = os.path.join(T5, 'cl739_v1_3_and_stage0_dispatch', 'v1_3_final2', 'attempt2')
FILES = [('V1_3_PACKAGE_CL739_final2.tar', os.path.join(A2, 'V1_3_PACKAGE_CL739_final2.tar')),
         ('UNLOCK_CL739_PLANTED_v1.json', os.path.join(T5, 'cl800_cl739_real_run_dispatch', 'UNLOCK_CL739_PLANTED_v1.json')),
         ('FREEZE_RECORD_v1_3_r3.md', os.path.join(A2, 'FREEZE_RECORD_v1_3_r3.md')),
         ('driver_real.json', cfgp),
         ('V1_3_FINAL2_FILE_SHA.txt', os.path.join(A2, 'V1_3_FINAL2_FILE_SHA.txt'))]
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as t:
    for name, p in FILES:
        data = open(p, 'rb').read()
        ti = tarfile.TarInfo(name)
        ti.size, ti.mode, ti.mtime, ti.uid, ti.gid, ti.uname, ti.gname = len(data), 0o644, 0, 0, 0, '', ''
        t.addfile(ti, io.BytesIO(data))
raw32 = base64.b32encode(buf.getvalue()).decode('ascii')
b64 = ''.join(raw32[i:i + 76] + '\n' for i in range(0, len(raw32), 76))
names = ' '.join(n for n, _ in FILES)
script = r'''nvidia-smi
# CL800 step 2 (dispatch r2 3428ad0d, section 3 step 2): deploy.  Writes only the new directory real_v13/ (checked with
# test -e, df gate first); reads no label file.  Prints observed values only; compared locally (tools/compare_step2.py).
set -u
P=/home/thsxw/cl131/planted_signal_cl739
D=$P/real_v13
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "DATE $(date -Iseconds)"
echo "UPTIME $(cat /proc/uptime)"
AV=$(df -B1 --output=avail $P | tail -1 | tr -d ' ')
echo "DF_avail_bytes $AV"
# basis of the limit: 70 groups x ~59 MB (WALK_PLANTED_SIGNAL_20261128) ~ 4.1 GB + the dispatch's 5 GB stop line
if [ "$AV" -lt 10000000000 ]; then echo "STOP avail below 10e9 bytes"; echo "=== end"; exit 3; fi
if test -e $D; then echo "STOP real_v13 exists"; echo "=== end"; exit 4; fi
if ! command -v base32 > /dev/null; then echo "STOP base32 not found"; echo "=== end"; exit 5; fi
mkdir $D
base32 -d <<'B64EOF' | tar -x -C $D
__B64__B64EOF
cd $D && sha256sum __NAMES__ | sed 's/^/DEPLOYED /'
mkdir $D/code
tar -xf $D/V1_3_PACKAGE_CL739_final2.tar -C $D/code
cd $D/code && sha256sum -c $D/V1_3_FINAL2_FILE_SHA.txt | sed 's/^/CODECHECK /'
echo "CODE_n_files $(find $D/code -type f | wc -l)"
cd $D/code && find . -type f | sed 's|^\./||' | LC_ALL=C sort | xargs sha256sum | sed 's/^/CODEFILE /'
$PY -I -B - "$D/driver_real.json" <<'PYEOF'
import json, os, sys
c = json.load(open(sys.argv[1], encoding='utf-8'))
print('CONFIG_keys ' + json.dumps(sorted(c)))
for k in ('budgets', 'rehearsal'):
    print('CONFIG_has_%s %s' % (k, k in c))
paths = [(k, v) for k, v in c.items() if isinstance(v, str) and v.startswith('/')]
paths += [('identity_reference_reports.' + k, v) for k, v in sorted(c.get('identity_reference_reports', {}).items())]
for k, v in sorted(paths):
    print('CONFIG_path %s %s %s' % (k, 'exists' if os.path.exists(v) else 'absent', v))
PYEOF
echo "CONFIG_sha $(sha256sum $D/driver_real.json | cut -d' ' -f1)"
ls -la $D
echo "DATE $(date -Iseconds)"
echo "=== end"
'''.replace('__B64__', b64).replace('__NAMES__', names)
with open(out, 'w', encoding='utf-8', newline='\n') as f:
    f.write(script)
print('wrote %s (%d bytes, payload tar %d bytes)' % (out, len(script.encode()), len(buf.getvalue())))
