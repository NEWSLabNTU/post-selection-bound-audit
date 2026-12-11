#!/bin/bash
# Local stand-in rehearsal of r7_243_zips.sh under WSL Ubuntu 22.04 on the PC (never on a server).
# Builds stand-in zips (empty members) in a new WSL /tmp dir with python3 zipfile and runs the script through
# CL968_P_OVERRIDE. Sorted names and expected indices:
#  1 broken.zip (not a zip: read error), 2 notes.txt (skipped), 3 nuplan-v1.1_maps.zip (100 dev file names under
#  another prefix: 0 hits, diagnostic 100), 4 nuplan-v1.1_train_a.zip (list lines 1-600 + 1 non-.db),
#  5 nuplan-v1.1_train_b.zip (lines 601-1273 + 5 other .db), 6 nuplan_split_x.zip (lines 1-3; its name line must be
#  dropped by fm, its counts still printed); plus one hidden file (not listed, not read).
#  case 1 must give 1273 of 1273 and 146 of 146; case 2 (no train_b) must not.
# usage: bash rehearse_r7_wsl.sh <r7_243_zips.sh> <dev1273 list> <scratch dir (new, WSL path)> <out file (new)>
set -u
S=$1; L=$2; W=$3; OUT=$4
[ -e "$W" ] && { echo "STOP: scratch exists"; exit 2; }
[ -e "$OUT" ] && { echo "STOP: output exists"; exit 2; }
mkzips() {  # $1 project root stand-in, $2 = with_b (1/0)
  local Z="$1/data/raw/nuplan/zips"; mkdir -p "$Z"
  printf 'not a zip\n' > "$Z/broken.zip"; printf 'x\n' > "$Z/notes.txt"; printf 'x\n' > "$Z/.hidden.zip"
  python3 -I -B - "$L" "$Z" "$2" <<'PYEOF'
import sys, zipfile
lst, z, with_b = sys.argv[1], sys.argv[2], sys.argv[3] == '1'
paths = [l.split(' ', 1)[1] for l in open(lst).read().splitlines() if l.strip()]
def mk(name, members):
    with zipfile.ZipFile(z + '/' + name, 'w') as zf:
        for m in members:
            zf.writestr(m, b'')
mk('nuplan-v1.1_maps.zip', ['other/' + p.rsplit('/', 1)[1] for p in paths[:100]])
mk('nuplan-v1.1_train_a.zip', paths[:600] + ['data/cache/x/README'])
if with_b:
    mk('nuplan-v1.1_train_b.zip', paths[600:] + ['data/cache/train_other/zz_%d.db' % i for i in range(5)])
mk('nuplan_split_x.zip', paths[:3])
PYEOF
}
check() { if grep -qF -- "$3" "$1"; then echo "PASS $2"; else echo "FAIL $2 | missing: $3"; fi; }
mkdir -p "$W"
{
P1="$W/case1"; mkzips "$P1" 1
CL968_P_OVERRIDE="$P1" bash "$S" > "$W/case1.txt" 2>&1; echo "case 1 rc $?"
O="$W/case1.txt"
check "$O" selftest "SELFTEST PASS"
check "$O" list "lines 1273 (expected 1273), recording indices 146 (expected 146)"
check "$O" dir "zips dir: exists yes, -r yes, -x yes"
check "$O" listing "regular files: 6, other entries (dirs, broken links, ...; names not printed): 0, hidden entries (not listed, not read): 1"
check "$O" name_a "name nuplan-v1.1_train_a.zip"
check "$O" name_dropped "dropped 1 protected-word lines"
check "$O" f1 "file 1: read error BadZipFile"
check "$O" f2 "file 2: not a .zip, skipped"
check "$O" f3 "file 3: entries 100, .db entries 100, dev path hits 0, recordings hit 0, diagnostic: .db with a dev file name under another path 100"
check "$O" f4 "file 4: entries 601, .db entries 600, dev path hits 600,"
check "$O" f5 "file 5: entries 678, .db entries 678, dev path hits 673,"
check "$O" f6 "file 6: entries 3, .db entries 3, dev path hits 3,"
check "$O" zips_read "zips read: 5 of 6 files"
check "$O" total "total dev path hits over all zips: 1276; distinct dev paths hit: 1273 of 1273"
check "$O" recs "recordings with all files in the zips: 146 of 146; recordings with any file in the zips: 146 of 146"
check "$O" verdict "verdict: zips hold all 1273 dev paths and all 146 recordings"
check "$O" pyrc "[python rc 0]"
if grep -qE 'nuplan_split_x|data/cache/[a-z_0-9]+/|other/' "$O"; then echo "FAIL no_names"; else echo "PASS no_names"; fi
P2="$W/case2"; mkzips "$P2" 0
CL968_P_OVERRIDE="$P2" bash "$S" > "$W/case2.txt" 2>&1; echo "case 2 rc $?"
O="$W/case2.txt"
check "$O" c2_total "distinct dev paths hit: 600 of 1273"
check "$O" c2_verdict "verdict: zips do not hold the full dev set"
} > "$OUT"
cat "$OUT"
grep -c '^FAIL' "$OUT" | sed 's/^/failures: /' | tee -a "$OUT"
