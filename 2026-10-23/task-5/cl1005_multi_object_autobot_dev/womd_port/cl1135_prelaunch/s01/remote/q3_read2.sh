U=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
cd $U/unitraj/datasets
echo "== common 1-32, 435-457"; cat -n common_utils.py | sed -n '1,32p;435,457p'
echo "== base 1-38, 88-100, 520-536, 948-1036"; cat -n base_dataset.py | sed -n '28,38p;86,100p;239,240p;518,536p;948,1036p'
echo "== sample_from_distribution callers"; grep -n "sample_from_distribution\|get_data_list\|trajectory_filter\|postprocess" *.py
echo "== autobot_dataset"; cat -n autobot_dataset.py
echo "== stage0 configuration"; cat -n /home/thsxw/cl131/cl196_womd_stage0/window_candidates_stage0_v2.py | sed -n '21,125p'
echo "== yaml"; cat $U/unitraj/configs/method/autobot.yaml; cat $U/unitraj/configs/config.yaml
