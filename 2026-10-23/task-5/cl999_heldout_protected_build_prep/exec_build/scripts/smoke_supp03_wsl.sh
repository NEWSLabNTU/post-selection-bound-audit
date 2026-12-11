#!/bin/bash
# CL999B supplement 03 local smoke (own tooling; stand-in trees and the 3-row development list only; nothing sent).
# usage: wsl bash smoke_supp03_wsl.sh S      (S = an empty scratch directory)
#  1 pb_overlap20_v2.py on a stand-in "published" tree: listed id on level 1 and level 2, an id-shaped other on level 2,
#    a hidden (protected-word) path, a level-3 listed id, a link, a file; printed output must hold no recording id
#  2 the supplement-03 control lines of prod/pb243_job_v4.sh, cut verbatim, run with stand-ins
#  3 done_or_partial of pb241_job_v3.sh and pb243_job_v4.sh (cut verbatim): stop message names the stage
set -u
exec 2>&1
E=/mnt/d/Codex/2026-10-23/task-5/cl999_heldout_protected_build_prep/exec_build
P=$E/prod
S=$1
L=$E/rehearsal_inputs/list_dev3.csv
R1=$(sed -n 2p "$L" | cut -d, -f4); R2=$(sed -n 3p "$L" | cut -d, -f4)
echo "== 1 stand-in tree"
T=$S/pub; mkdir -p "$T/$R1" "$T/2000.01.01.00.00.00_veh-0/${R2}_00001_00002" "$T/2000.01.01.00.00.00_veh-0/plain" \
  "$T/x_sealed_x/$R2" "$T/deep/a/$R1" "$T/other"
ln -s "$T/$R1" "$T/lnk"; : > "$T/afile"; : > "$T/other/2001.01.01.00.00.00_veh-1"
# expected: level 1 dirs: R1, 2000..veh-0, x_sealed_x, deep, other = 5 (lnk and afile are not dirs)
#           level 2 dirs: R2_00001_00002, plain, R2 (under x_sealed_x), a (under deep) = 4  -> entries 9
#           shaped: R1, 2000..veh-0, R2_00001_00002 (token R2), R2 (hidden) = 4; whole name 3 (R1, 2000.., R2 hidden)
#           printable shaped 3; distinct ids 3 (R1, 2000.., R2); overlap 2 (R1, R2); hidden overlap 1 (R2)
python3 -I -B "$P/pb_overlap20_v2.py" "$L" "$T" | tee "$S/ov.out"
want1="OVERLAP20 entries 9; overlap 2; level 1 dirs 5; level 2 dirs 4; level 1 dirs not readable 0"
want2="OVERLAP20 shaped like a recording id 4 (whole name 3); printable 3; distinct recording ids among printable 3; overlap of those with the list 2; overlap of the not printable shaped entries with the list 1; list recordings 3"
[ "$(sed -n 1p "$S/ov.out")" = "$want1" ] && echo "line 1 as expected: yes" || echo "line 1 as expected: NO"
[ "$(sed -n 2p "$S/ov.out")" = "$want2" ] && echo "line 2 as expected: yes" || echo "line 2 as expected: NO"
echo "recording ids in the output: $(grep -c -e "$R1" -e "$R2" -e 2000.01.01 "$S/ov.out")"
python3 -I -B "$P/pb_overlap20_v2.py" "$L" "$S/missing"; echo "missing dir rc $? (want 2)"
python3 -I -B "$P/pb_overlap20_v2.py" "$L" "$T/lnk"; echo "link as DIR rc $? (want 2)"
echo "receipt243 regex on line 1: $(grep -cE '^OVERLAP20 entries ([0-9]+); overlap ([0-9]+);' "$S/ov.out") (want 1)"
echo "== 2 supplement-03 control lines of pb243_job_v4.sh, verbatim"
N=$S/neg; I=$S/inp; C=$S/ctl; J=$S/run; CP=python3; mkdir -p "$N" "$I" "$C" "$J"
cp "$L" "$I/list.csv"; cp "$P/pb_overlap20_v2.py" "$I/"
ctl() { local name=$1 want=$2; shift 2; "$@" > "$C/$name.out" 2>&1; local rc=$?
  if { [ "$want" = 0 ] && [ $rc = 0 ]; } || { [ "$want" = F ] && [ $rc != 0 ]; }; then v=PASS; else v=FAIL; fi
  echo "CONTROL $name: rc $rc, wanted $([ "$want" = 0 ] && echo 0 || echo nonzero), $v" >> "$J/controls.out"; }
: > "$J/controls.out"
sed -n '/^  \[ "$(head -1 "$I\/list.csv" | cut -d, -f4)" = recording_id \] && mkdir -p "$N\/ov20_one/p' "$P/pb243_job_v4.sh" > "$S/cut.sh"
sed -n '/^  # supplement 03: pb_overlap20_v2.py/,/^  ctl C11_overlap20_link_not_followed/p' "$P/pb243_job_v4.sh" >> "$S/cut.sh"
echo "lines cut: $(wc -l < "$S/cut.sh")"
. "$S/cut.sh"
cat "$J/controls.out"
echo "negative check of the controls: the same C7b line against the level-3-only tree must FAIL"
ctl C7b_against_deep 0 bash -c '"$1" -I -B "$2" "$3" "$4" | grep -q "^OVERLAP20 entries 3; overlap 1; level 1 dirs 2; level 2 dirs 1;"' _ "$CP" "$I/pb_overlap20_v2.py" "$I/list.csv" "$N/ov2_deep"
tail -1 "$J/controls.out"
echo "== 3 done_or_partial stop message"
for f in pb241_job_v3.sh pb243_job_v4.sh pb241_job_v2.sh; do
  D=$S/dp_$f; mkdir -p "$D/out_elig"; cd "$D"
  { echo 'stamp() { date "+%F %T"; }'; echo 'stopat() { echo "$1" > job_stopped_at.txt; exit 0; }'; grep -A1 '^done_or_partial()' "$P/$f"; } > fn.sh
  ( . ./fn.sh; touch elig.done; PB_FORCE_REDO=elig; done_or_partial elig "$D/out_elig"; echo "not stopped" > job_stopped_at.txt )
  echo "$f: $(cat job_stopped_at.txt)"
done
