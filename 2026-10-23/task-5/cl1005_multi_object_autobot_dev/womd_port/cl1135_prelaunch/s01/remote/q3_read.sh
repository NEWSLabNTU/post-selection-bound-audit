U=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
cd $U/unitraj/datasets
sha256sum common_utils.py base_dataset.py autobot_dataset.py
echo "== random"; grep -n "random\|shuffle\|seed\|randn\|perm" common_utils.py base_dataset.py
echo "== callers"; grep -n "find_true_segments\|def \|^import\|^from" common_utils.py base_dataset.py
echo "== common 150-260"; sed -n '150,260p' common_utils.py | cat -n | sed 's/^/ /'
echo "== base full"; cat -n base_dataset.py | sed -n '1,760p'
