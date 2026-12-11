#!/bin/bash
# Revision b of rehearse_r5b_local.sh. Reason: run 01 built the stand-in trees one mkdir/dirname process per file
# under Git Bash (about 955 of ~5,100 files in 10 min); I stopped it (records/rehearse_r5b_local_01.txt is empty).
# Change: mk() builds each tree with batched xargs mkdir -p / touch. Cases and checks are unchanged.
# Local stand-in rehearsal of r5b_243_dev_root.sh (never on a server). Builds empty stand-in trees in a scratch dir
# and runs the generated script against them through CL968_P_OVERRIDE. Two cases:
#  case 1 (must determine a root): data/raw/nuplan holds all 1273 dev paths; extracted/nuplan-v1.1/trainval holds
#    all but one (1272 files, 145 recordings); data/extracted absent. data/cache of the first root also holds
#    gate_s_pilot_v0_1 (1 .db, must be skipped), one extra dir named other_split_x (2 .db, counted, name not printed),
#    and a nested sub/ with 1 .db inside train_boston (must not be counted).
#  case 2 (must stop): both candidate roots hold all 1273 paths.
# usage: bash rehearse_r5b_local.sh <r5b_243_dev_root.sh> <dev1273_member_paths.txt> <scratch dir (new)> <out file (new)>
set -u
S=$1; L=$2; W=$3; OUT=$4
[ -e "$W" ] && { echo "STOP: scratch exists"; exit 2; }
mkdir -p "$W"
[ -e "$OUT" ] && { echo "STOP: output exists"; exit 2; }
mk() {  # $1 root, $2 number of list lines to create (from the top); batched
  local t="$W/mk_list.tmp"
  head -n "$2" "$L" | cut -d" " -f2 | sed "s|^|$1/|" > "$t"
  xargs -d '\n' dirname < "$t" | sort -u | xargs -d '\n' mkdir -p
  xargs -d '\n' touch < "$t"
}
check() {  # $1 case output, $2 label, $3 fixed string that must appear
  if grep -qF -- "$3" "$1"; then echo "PASS $2"; else echo "FAIL $2 | missing: $3"; fi
}
{
# case 1
P1="$W/case1"
mk "$P1/data/raw/nuplan" 1273
mk "$P1/extracted/nuplan-v1.1/trainval" 1272
C="$P1/data/raw/nuplan/data/cache"
mkdir -p "$C/gate_s_pilot_v0_1" "$C/other_split_x" "$C/train_boston/sub"
: > "$C/gate_s_pilot_v0_1/a.db"; : > "$C/other_split_x/a.db"; : > "$C/other_split_x/b.db"; : > "$C/train_boston/sub/n.db"
CL968_P_OVERRIDE="$P1" bash "$S" > "$W/case1.txt" 2>&1; echo "case 1 rc $?"
O="$W/case1.txt"
check "$O" selftest "SELFTEST PASS"
check "$O" list "lines 1273 (expected 1273), recording indices 146 (expected 146)"
check "$O" rootA "root data/raw/nuplan: files present 1273 of 1273 | recordings with all files present 146 of 146 | recordings with any file present 146 of 146 | negative control (synthetic missing path) found: 0"
check "$O" rootB "root extracted/nuplan-v1.1/trainval: files present 1272 of 1273 | recordings with all files present 145 of 146 | recordings with any file present 146 of 146"
check "$O" rootC "root data/extracted: not a directory"
check "$O" decide "determined root: data/raw/nuplan"
check "$O" shard_boston "shard train_boston: 119 .db"
check "$O" shard_vegas3 "shard train_vegas_3: 273 .db"
check "$O" other "other first-level dirs (names not printed): 2, their .db: 106"
check "$O" skip "gate_s_pilot_v0_1 present and skipped: 1"
check "$O" total "total .db (shards + other dirs, gate_s_pilot_v0_1 excluded): 1275"
check "$O" map "nuplan-maps-v1.0.json: absent"
if grep -qE 'other_split_x|data/cache/[a-z_0-9]+/' "$O"; then echo "FAIL no_names | a dir name or path was printed"; else echo "PASS no_names"; fi
# case 2
P2="$W/case2"
mk "$P2/data/raw/nuplan" 1273
mk "$P2/extracted/nuplan-v1.1/trainval" 1273
CL968_P_OVERRIDE="$P2" bash "$S" > "$W/case2.txt" 2>&1; echo "case 2 rc $?"
O="$W/case2.txt"
check "$O" two_roots "roots with 146 of 146 recordings: 2"
check "$O" stop "no single root holds all 146: stop after counts"
if grep -q 'determined root' "$O"; then echo "FAIL case2_no_decision"; else echo "PASS case2_no_decision"; fi
} > "$OUT"
cat "$OUT"
grep -c '^FAIL' "$OUT" | sed 's/^/failures: /' | tee -a "$OUT"
