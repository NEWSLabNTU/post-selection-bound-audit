#!/bin/bash
# Local stand-in rehearsal of r6_243_dev_root.sh, run under WSL Ubuntu 22.04 on the PC (never on a server), because
# Git Bash on this PC cannot create native symlinks. Builds empty stand-in trees in a new WSL /tmp dir and runs the
# generated script against them through CL968_P_OVERRIDE. Two cases:
#  case 1 (must determine root "."): the project root's data/cache holds the 10 dev shards as symlinks to a store
#    dir (all 1273 files), plus gate_s_pilot_v0_1 (real dir, 1 .db, excluded/skipped) and other_split_x (real dir,
#    2 .db, counted, name not printed); data/raw/nuplan holds 1272 files (145 recordings); extracted/... and
#    data/extracted absent.
#  case 2 (must stop): data/raw/nuplan also holds all 1273.
# usage: bash rehearse_r6_wsl.sh <r6_243_dev_root.sh> <dev1273 list> <scratch dir (new, WSL path)> <out file (new)>
set -u
S=$1; L=$2; W=$3; OUT=$4
[ -e "$W" ] && { echo "STOP: scratch exists"; exit 2; }
[ -e "$OUT" ] && { echo "STOP: output exists"; exit 2; }
mkdir -p "$W"
mk() {  # $1 root, $2 number of list lines to create (from the top); batched
  local t="$W/mk_list.tmp"
  head -n "$2" "$L" | cut -d' ' -f2 | sed "s|^|$1/|" > "$t"
  xargs -d '\n' dirname < "$t" | sort -u | xargs -d '\n' mkdir -p
  xargs -d '\n' touch < "$t"
}
check() {  # $1 case output, $2 label, $3 fixed string that must appear
  if grep -qF -- "$3" "$1"; then echo "PASS $2"; else echo "FAIL $2 | missing: $3"; fi
}
PFX="/$(echo "$W" | cut -d/ -f2)/$(echo "$W" | cut -d/ -f3)"
build1() {  # $1 = project root stand-in
  mk "$W/store_$2" 1273
  mkdir -p "$1/data/cache"
  for s in "$W/store_$2"/data/cache/*; do ln -s "$s" "$1/data/cache/${s##*/}"; done
  mkdir -p "$1/data/cache/gate_s_pilot_v0_1" "$1/data/cache/other_split_x"
  : > "$1/data/cache/gate_s_pilot_v0_1/a.db"; : > "$1/data/cache/other_split_x/a.db"; : > "$1/data/cache/other_split_x/b.db"
}
{
P1="$W/case1"; build1 "$P1" 1
mk "$P1/data/raw/nuplan" 1272
CL968_P_OVERRIDE="$P1" bash "$S" > "$W/case1.txt" 2>&1; echo "case 1 rc $?"
O="$W/case1.txt"
check "$O" selftest "SELFTEST PASS"
check "$O" list "lines 1273 (expected 1273), recording indices 146 (expected 146)"
check "$O" read_proj "root .: exists yes, dir yes, -r yes, -x yes | data/cache: exists yes, dir yes, symlink no, -r yes, -x yes"
check "$O" read_absent "root data/extracted: exists no, dir no"
check "$O" entries_proj "root . data/cache first-level entries: symlinks 10, plain dirs 1, other 0, gate_s_pilot_v0_1 present (excluded): 1"
check "$O" target_proj "root . symlink target first two levels: $PFX x10"
check "$O" entries_raw "root data/raw/nuplan data/cache first-level entries: symlinks 0, plain dirs 10, other 0, gate_s_pilot_v0_1 present (excluded): 0"
check "$O" root_proj "root .: files present 1273 of 1273, recordings with all files present 146 of 146, recordings with any file present 146 of 146, negative control (synthetic missing path) found: 0"
check "$O" root_raw "root data/raw/nuplan: files present 1272 of 1273, recordings with all files present 145 of 146"
check "$O" root_absent "root extracted/nuplan-v1.1/trainval: not a directory"
check "$O" decide "determined root: ."
check "$O" shard_test "shard test: 104 .db"
check "$O" shard_boston "shard train_boston: 119 .db"
check "$O" other "other first-level dirs (names not printed): 1, their .db: 2"
check "$O" skip "gate_s_pilot_v0_1 present and skipped: 1"
check "$O" total "total .db (shards + other dirs, gate_s_pilot_v0_1 excluded): 1275"
check "$O" map "nuplan-maps-v1.0.json: absent"
if grep -qE 'other_split_x|data/cache/[a-z_0-9]+/' "$O"; then echo "FAIL no_names | a dir name or path was printed"; else echo "PASS no_names"; fi
P2="$W/case2"; build1 "$P2" 2
mk "$P2/data/raw/nuplan" 1273
CL968_P_OVERRIDE="$P2" bash "$S" > "$W/case2.txt" 2>&1; echo "case 2 rc $?"
O="$W/case2.txt"
check "$O" two_roots "roots with 146 of 146 recordings: 2"
check "$O" stop "no single root holds all 146: stop after counts"
check "$O" case2_read "root . data/cache first-level entries: symlinks 10, plain dirs 1"
if grep -q 'determined root' "$O"; then echo "FAIL case2_no_decision"; else echo "PASS case2_no_decision"; fi
} > "$OUT"
cat "$OUT"
grep -c '^FAIL' "$OUT" | sed 's/^/failures: /' | tee -a "$OUT"
