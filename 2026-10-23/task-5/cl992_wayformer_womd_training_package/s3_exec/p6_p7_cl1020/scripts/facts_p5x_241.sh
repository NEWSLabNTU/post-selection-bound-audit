nvidia-smi
date '+%F %T %z'
df -B1 /mnt/evo /home
E=/mnt/evo/thsxw/unitraj_av2_v1
F=$(CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 $E/env/miniforge3/envs/unitraj_cu128/bin/python -B -s -c 'import importlib.util as u; s=u.find_spec("scenarionet"); print(s.origin or list(s.submodule_search_locations)[0])')
echo "SPEC $F"
grep -n "def read_scenario" -A 40 "$(dirname "$F")/common_utils.py"
ls -l /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014/code
tail -n 1 /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s06/events.jsonl
tail -n 2 /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s06_r2/decisions.jsonl
date '+%F %T %z'
