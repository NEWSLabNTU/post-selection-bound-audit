#!/bin/bash
# CL999B supplement 03 local smoke, part 3 again (smoke_supp03_wsl.sh part 3 cut only two lines of the function, but in
# pb243_job_v4.sh it spans three; and 243 has no PB_FORCE_REDO, so there the stop is shown with no .done marker).
# done_or_partial cut verbatim (from the line 'done_or_partial()' to its closing 'return 0; }'); stop message must
# name the stage. usage: wsl bash smoke_supp03_part3_r2_wsl.sh S
set -u
exec 2>&1
P=/mnt/d/Codex/2026-10-23/task-5/cl999_heldout_protected_build_prep/exec_build/prod
S=$1
for f in pb241_job_v3.sh pb243_job_v4.sh pb241_job_v2.sh pb243_job_v3.sh; do
  D=$S/dp3_$f; mkdir -p "$D/out_elig"; cd "$D"
  { echo 'stamp() { date "+%F %T"; }'; echo 'stopat() { echo "$1" > job_stopped_at.txt; exit 0; }'
    sed -n '/^done_or_partial()/,/return 0; }$/p' "$P/$f"; } > fn.sh
  echo "$f: function lines cut $(( $(wc -l < fn.sh) - 2 ))"
  ( . ./fn.sh
    case $f in pb241*) touch elig.done; PB_FORCE_REDO=elig;; esac
    done_or_partial elig "$D/out_elig"; echo "not stopped" > job_stopped_at.txt )
  echo "$f: $(sed "s#$D/##g" job_stopped_at.txt)"
done
