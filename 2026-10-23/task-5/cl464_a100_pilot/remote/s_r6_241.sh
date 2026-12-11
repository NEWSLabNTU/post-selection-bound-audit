nvidia-smi -L >/dev/null
E=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
U=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
cd /tmp && $E/bin/python -B -I -c 'import natten; print(natten.__file__)' 2>&1 | tail -1
ls $E/conda-meta | grep -iE 'natten|seaborn' ; ls $E/lib/python3.10/site-packages | grep -iE 'natten|seaborn'
sha256sum $U/unitraj/models/__init__.py $U/unitraj/models/fmae/layers/agent_embedding.py
grep -rn "natten" $U/unitraj --include=*.py | head
grep -rn "PYTHONPATH\|sys.path" /mnt/evo/thsxw/unitraj_av2_v1/code/task_CL89*/train_entry.py 2>/dev/null | head -5
ls /mnt/evo/thsxw/unitraj_av2_v1/code/ | grep -i 89 | head
