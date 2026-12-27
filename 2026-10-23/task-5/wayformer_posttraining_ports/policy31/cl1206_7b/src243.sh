set -eu
cd /mnt/disk1/thsxw/unitraj_av2_v1/code/task_C_cross_stage_ledger_v1_0
printf '%s  production_entry.py\n' 550cc8e04d627ceba7c83a1890421a7f3253fcaa342da9d2057679868637bfae | sha256sum -c -
sha256sum production_entry.py
grep -nE '^from |^import |build_converted_anchor|sdc_id|scenario_id|^def convert_scenarios|scenarionet' production_entry.py
