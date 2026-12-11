#!/bin/bash
# CL968 round 11 launcher rehearsal in WSL (stand-ins only). usage: bash rehearse_r11_wsl.sh <s05 rehearsal tag> <tag>
# Uses the synthetic tree of /tmp/cl968_s05_reh_<s05 tag> (built by rehearse_s05_wsl_r2.sh).
#  A synthetic launcher (real 5 scripts + synthetic members/rows): payload, digests, detached launch, job to the end
#  B the real r11_243_launch.sh (real members/rows): all 7 digests ok on decode, launch; the job stops at extract,
#    because the stand-in zips lack the real members (expected; checks only the payload and launch path)
#  C rerun of A in the same root: STOP (root exists), exit 4
#  D A with one expected digest altered: STOP before launch, exit 5, no job.pid
set -u
X=/mnt/d/Codex/2026-10-23/task-5/cl968_heldout7b_cl965_supp01/exec_h5pre/scripts
S5=/tmp/cl968_s05_reh_${1:?s05 tag}
B=/tmp/cl968_r11_reh_${2:?tag}
[ -d "$S5/p" ] || { echo "STOP: $S5/p missing"; exit 2; }
[ -e "$B" ] && { echo "STOP: $B exists"; exit 2; }
mkdir -p "$B/syn" "$B/A" "$B/Bp" "$B/Dp"
cp "$S5/members.txt" "$B/syn/s05_members.txt"; cp "$S5/rows.json" "$B/syn/s05_rows.json"
python3 -I -B "$X/make_r11_script.py" "$X/r11_243_launch.sh.in" "$B/r11_synthetic.sh" "$X/s05_extract.py" "$X/s05_p1_check.py" \
  "$X/s05_drive.py" "$X/s05_compare.py" "$X/s05_job_r2.sh" "$B/syn/s05_members.txt" "$B/syn/s05_rows.json"
export CL968_DF_OVERRIDE=/tmp CL968_CP=/usr/bin/python3 CL968_ENVP=/usr CL968_T=$S5/p/code CL968_M=$S5/p/maps/nuplan-maps-v1.0 \
  CL968_D=$S5/p/dev CL968_Z=$S5/p/zips CL968_SNP=$S5/p/repos/ScenarioNet
waitjob() { for i in $(seq 1 60); do [ -f "$1/cl968_rehearsal/run/job_end.txt" ] && break; sleep 2; done
  for f in extract.rc p1.rc convert.rc compare.rc job_stopped_at.txt; do [ -f "$1/cl968_rehearsal/run/$f" ] && echo "$f: $(cat "$1/cl968_rehearsal/run/$f")"; done
  grep -h 'VERDICT\|STOP\|main comparison' "$1/cl968_rehearsal/run/"*.out "$1/cl968_rehearsal/run/convert.stdout" 2>/dev/null; }
echo "== case A: synthetic launcher"
CL968_P_OVERRIDE=$B/A CL968_P=$B/A CL968_ROWS_SHA=$(sha256sum "$B/syn/s05_rows.json" | cut -c1-64) bash "$B/r11_synthetic.sh"; echo "r11 rc=$?"
waitjob "$B/A"
echo "== case B: real r11_243_launch.sh against stand-in zips"
CL968_P_OVERRIDE=$B/Bp CL968_P=$B/Bp bash "$X/r11_243_launch.sh" | grep -v '^ok \|^BAD ' ; echo "r11 rc=${PIPESTATUS[0]}"
grep -c '^ok ' <(CL968_P_OVERRIDE=$B/Bp2 CL968_P=$B/Bp2 bash "$X/r11_243_launch.sh" 2>&1) | sed 's/^/case B second root: digest lines ok = /'
waitjob "$B/Bp"
echo "== case C: rerun in the same root"
CL968_P_OVERRIDE=$B/A CL968_P=$B/A bash "$B/r11_synthetic.sh" | tail -2; echo "r11 rc=${PIPESTATUS[0]}"
echo "== case D: one expected digest altered"
awk 'BEGIN{d=0} /^SUMS$/{s=0} s && /s05_drive.py$/ && !d {sub(/^./, ($0 ~ /^0/ ? "1" : "0")); d=1} /<<.SUMS.$/{s=1} {print}' "$B/r11_synthetic.sh" > "$B/r11_tampered.sh"
echo "lines changed: $(diff "$B/r11_synthetic.sh" "$B/r11_tampered.sh" | grep -c '^>')"
CL968_P_OVERRIDE=$B/Dp CL968_P=$B/Dp bash "$B/r11_tampered.sh" | tail -3; echo "r11 rc=${PIPESTATUS[0]}"
echo "job.pid present in D: $([ -e "$B/Dp/cl968_rehearsal/run/job.pid" ] && echo yes || echo no)"
echo "== end"
