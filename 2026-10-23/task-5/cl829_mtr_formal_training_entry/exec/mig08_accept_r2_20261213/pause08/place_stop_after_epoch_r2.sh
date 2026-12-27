nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
# Ask the seed-08 training to end by itself after the epoch it is in, once its checkpoint is saved and copied.  ONLY after the owner's yes.
# supersedes place_stop_after_epoch.sh (refused by the SSH wrapper for one word, never ran).  No signal.  To take it back before the epoch ends: rename the file away.
set -eu
K=/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008
date -Is
tr '\0' ' ' < /proc/2694963/cmdline | grep -c 'cl829-mtr-nuplan-s20261008/MTR_NUPLAN_S20261008_CANDIDATE.json'
test ! -e $K/controlled_stop.json
test ! -e $K/stop_request.tmp
tail -n 1 /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0001/runs/*/timing_rank0.jsonl
printf '%s' '{"branch_id": "beed49eb172ed4230", "request_id": "lab-needs-gpu0-20261213", "run_id": "eed49eb172ed4230971a61e701593bb8", "run_identity": "cl829-mtr-nuplan-s20261008-a0001", "schema": "cl99-stop-request-v1"}' > $K/stop_request.tmp
echo "0b8b23570463afc1134166606989b711ba0b3f21aa9790703b0c5495ee1ab2b1  $K/stop_request.tmp" | sha256sum -c -
mv -n $K/stop_request.tmp $K/controlled_stop.json
ls -la $K/controlled_stop.json
date -Is
echo STOP_REQUEST_PLACED
