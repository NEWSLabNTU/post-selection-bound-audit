"""CL999G supplement 02: build the three new 241 scripts (the bound v_00/v_01/v_02/d_01 are not changed).
  g2_01_receipts_241.sh   section 1: deploy receipt_code_digests_01.py to join_build/code_g2, run it on the two h5_b1
                          receipts (code-digest fields only).
  g2_02_v02_outer_241.sh  section 2 end: nvidia-smi + free first, then run the bound v_02 byte-for-byte (stored once in
                          join_build/launch_g2 and digest-checked before each run).
  g2_03_cache_inputs_241.sh section 3: locate the dev cache_v2 by the two bound digests (names + digests only), copy the
                          18:03 owner message to W/inputs and check its digest.
usage: python -I -B make_g2_scripts.py G_DIR OWNER_MESSAGE_1803
"""
import base64
import hashlib
import sys
from pathlib import Path

G = Path(sys.argv[1])
OWNER = Path(sys.argv[2])
HEAD = '''set -u
umask 077
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
W=/home/thsxw/cl999_ho7b_decision
J=/home/thsxw/cl999_glue_rehearsal/join_build
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
'''


def b64(data):
    return base64.encodebytes(data).decode('ascii')


def write(name, text):
    out = G / 'launch' / name
    with open(out, 'x', newline='\n', encoding='utf-8') as handle:
        handle.write(text)
    print('wrote', name, hashlib.sha256(out.read_bytes()).hexdigest())


ext = (G / 'code' / 'receipt_code_digests_01.py').read_bytes()
ext_sha = hashlib.sha256(ext).hexdigest()
write('g2_01_receipts_241.sh', HEAD + f'''# CL999G supplement 02, g2_01: section 1, code-digest fields of the dev h5_b1 build receipts only.
D="$J/code_g2"
R=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1
if test -e "$D"; then echo "code_g2 exists, stop"; exit 4; fi
mkdir -m 0700 "$D"
base64 -d > "$D/receipt_code_digests_01.py" <<'B64'
{b64(ext)}B64
test "$(sha256sum -- "$D/receipt_code_digests_01.py" | cut -d" " -f1)" = {ext_sha} || {{ echo "extractor MISMATCH, stop"; exit 4; }}
echo "extractor {ext_sha[:8]} MATCH"
for f in build_receipt.json writer_identity.json; do
    if test -f "$R/$f"; then echo "$f bytes $(stat -c %s -- "$R/$f")"; else echo "$f absent"; fi
done
"$PY" -I -B "$D/receipt_code_digests_01.py" "$R/build_receipt.json" "$R/writer_identity.json" </dev/null
echo "extractor rc $?"
echo "== end $(date '+%F %T %z')"
''')

v02 = (G / 'launch' / 'v_02_end_restage_241.sh').read_bytes()
v02_sha = hashlib.sha256(v02).hexdigest()
assert v02_sha == '0a0f3ccaad3d955f0b5d2358c6d27df1b93524675556f9cb04862d21de2521ae', v02_sha
write('g2_02_v02_outer_241.sh', HEAD + f'''# CL999G supplement 02, g2_02: run the bound v_02 (0a0f3cca) unchanged, after nvidia-smi and free above.
L="$J/launch_g2"
if test ! -e "$L/v_02_end_restage_241.sh"; then
    test -e "$L" || mkdir -m 0700 "$L"
    base64 -d > "$L/v_02_end_restage_241.sh" <<'B64'
{b64(v02)}B64
fi
test "$(sha256sum -- "$L/v_02_end_restage_241.sh" | cut -d" " -f1)" = {v02_sha} || {{ echo "v_02 MISMATCH, stop"; exit 4; }}
echo "bound v_02 {v02_sha[:8]} MATCH"
bash "$L/v_02_end_restage_241.sh" </dev/null
echo "v_02 rc $?"
''')

owner = OWNER.read_bytes()
owner_sha = hashlib.sha256(owner).hexdigest()
assert owner_sha == 'dffb3fe8560b894dd9c6ccd89d581bae7a0475cbe0f020da2c8d6fd0e8afac8c', owner_sha
write('g2_03_cache_inputs_241.sh', HEAD + f'''# CL999G supplement 02, g2_03: section 3.  (a) Locate the dev cache_v2 whose HEADER.json and WINDOWS.jsonl have the
# bound digests: directory names and file digests only, no file is opened for reading by anything but sha256sum.
# (b) Copy the 18:03 owner message verbatim to W/inputs and check its digest.
HEADER=b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002
WINDOWS=0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57
n=0; hit=""
for c in $( (find /home/thsxw/cl131 -maxdepth 2 -type d -name cache_v2; find /mnt/evo/thsxw/unitraj_av2_v1/data -maxdepth 2 -type d -name cache_v2) 2>/dev/null | sort); do
    case "$c" in *truth*|*sealed*|*confirmation*|*judgement*) echo "candidate skipped by name rule"; continue;; esac
    h=absent; w=absent
    test -f "$c/HEADER.json" && h=$(sha256sum -- "$c/HEADER.json" | cut -d" " -f1)
    test -f "$c/WINDOWS.jsonl" && w=$(sha256sum -- "$c/WINDOWS.jsonl" | cut -d" " -f1)
    if test "$h" = "$HEADER" && test "$w" = "$WINDOWS"; then echo "candidate $c HEADER MATCH WINDOWS MATCH"; n=$((n+1)); hit="$c"
    else echo "candidate $c HEADER ${{h:0:8}} WINDOWS ${{w:0:8}} no match"; fi
done
echo "matching cache_v2 directories: $n"
if test "$n" -eq 1; then echo "DEV_CACHE_DIR $hit UNIQUE"; else echo "DEV_CACHE_DIR not found or not unique, stop"; fi
T="$W/inputs/OWNER_MESSAGE_2026-12-08_1803.txt"
if test -e "$T"; then echo "registration copy exists, not overwritten"; else
    base64 -d > "$T" <<'B64'
{b64(owner)}B64
    chmod 0400 "$T"
fi
d=$(sha256sum -- "$T" | cut -d" " -f1)
if test "$d" = {owner_sha}; then echo "registration copy $d MATCH"; else echo "registration copy $d MISMATCH"; fi
stat -c '%A %s' -- "$T"
echo "== end $(date '+%F %T %z')"
''')
