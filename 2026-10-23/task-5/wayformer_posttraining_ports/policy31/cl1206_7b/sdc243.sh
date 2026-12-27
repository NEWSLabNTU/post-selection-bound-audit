set -eu
cd /mnt/disk1/thsxw/unitraj_av2_v1/code/task_C_cross_stage_ledger_v1_0
sha256sum anchor_backward_velocity_adapter.py
sed -n '68,120p' anchor_81_adapter.py
grep -nE 'scenarionet|sdc|SDC|EGO|object_id|scenario_id|metadata|^def |SD.ID' anchor_backward_velocity_adapter.py
