set -eu
cd /mnt/disk1/thsxw/unitraj_av2_v1/code/task_C_cross_stage_ledger_v1_0
sha256sum anchor_81_adapter.py
grep -nE 'import |sdc|ego|object_id|scenario_id|metadata|def |start_token' anchor_81_adapter.py
