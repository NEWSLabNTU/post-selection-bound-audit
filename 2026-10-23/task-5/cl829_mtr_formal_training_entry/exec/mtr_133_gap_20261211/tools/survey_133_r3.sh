set -u
# CL1017-07 read-only: internal layout of the NAS seed-07 input tar and of the NAS environment tar. No writes.
date -Iseconds
N=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
echo == files.txt head; head -5 "$N/s07_139_full_inputs_20261210/files.txt"; wc -l < "$N/s07_139_full_inputs_20261210/files.txt"
echo == inputs.tar head; timeout 60 tar tf "$N/s07_139_full_inputs_20261210/inputs.tar" 2>/dev/null | head -6
echo == env tar head; timeout 60 tar tf "$N/s06_133_replay_20261210/environment.tar" 2>/dev/null | head -3
echo == env export log; cat "$N/s06_133_replay_20261210/env_export.log"
echo CL1017_07_SURVEY3_END
