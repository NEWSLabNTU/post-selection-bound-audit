# run by the start step: the released hand-over program waits for segment 1 of seed 08, then arms segment 2
set -u
for x in /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/handover_s08_main /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s08_main /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s08_main.json /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/RELEASE/RELEASE_P7_S08_MAIN.json; do if [ -e $x ]; then echo "STOP exists: $x"; exit 2; fi; done
if tmux has-session -t '=wfp7_s08_handover' 2>/dev/null; then echo "STOP tmux session exists"; exit 2; fi
tmux new-session -d -s wfp7_s08_handover "exec env TMPDIR=/tmp PYTHONDONTWRITEBYTECODE=1 nice -n 10 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -s /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/s08_main_first_2_start_package/handover.py /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/s08_main_first_2_start_package/HANDOVER_CONFIG_S08.json 50d1f302697bfcd93b675f7e53ef39a9c3d81c1eab85875879940b665b320c6f"
sleep 3
cat /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/handover_s08_main/events.jsonl
date '+%F %T %z'
