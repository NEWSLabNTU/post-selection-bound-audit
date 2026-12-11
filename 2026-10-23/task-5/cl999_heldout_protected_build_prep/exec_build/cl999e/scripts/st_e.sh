#!/bin/bash
# CL999E job status on 243 (read-only): markers, the stage .out files, whether the job is alive. Output passes the
# name filter (production root shown as <ROOT>; recording ids, vehicle days and 16-digit timestamps masked;
# protected-word lines dropped; the word split shown as SPL).
set -u
export LC_ALL=C
P=/mnt/disk1/thsxw/unitraj_av2_v1
R=$P/cl999_heldout_build
J=$P/cl999_ho7b_exposure/run
fm() { awk -v r="$R" '{ gsub(r, "<ROOT>"); gsub(/split/, "SPL"); l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++;
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<DAY>")) m++;
  if (gsub(/\|[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]\|/, "|<TS>|")) m++; print; fflush() }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked ids or timestamps on " m+0 " lines]" }'; }
{ echo "== clock $(date '+%F %T %z')"
  echo "== markers"; cat "$J/markers.txt" 2>/dev/null
  for f in decrypt.out neg_appr.out neg_attrs.out dev_ctl.out ctl_cmp.out ho7b.out assemble.out encrypt.out end.out job_stopped_at.txt job_end.txt job.nohup; do
    [ -s "$J/$f" ] && { echo "-- $f"; tail -n 40 "$J/$f"; }; done
  echo "== job alive: $(pgrep -u "$(id -u)" -f "$J/job.sh" >/dev/null && echo yes || echo no)"; } 2>&1 | fm
