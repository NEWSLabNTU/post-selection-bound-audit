nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 resume 3: read-only.  Where UniTraj (bound worker-patch source) imports / uses h5py; matplotlib cache location.
U=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
date -Ins
grep -rn "h5py" "$U/unitraj" --include=*.py | cut -c1-200 | head -30
echo "--- common_utils imports"; sed -n 1,15p "$U/unitraj/datasets/common_utils.py"
echo "--- matplotlib / tensorboard / getuser in the import chain"
grep -rln "matplotlib\|getpass" "$U/unitraj" --include=*.py | head
W=/home/thsxw/cl131/cl308_womd_noise_w1/work
ls -la "$W" | head -30
find "$W" -maxdepth 2 -newermt '2026-11-20 17:20' -printf '%TT %s %p\n' | sort | head -30
echo === end
