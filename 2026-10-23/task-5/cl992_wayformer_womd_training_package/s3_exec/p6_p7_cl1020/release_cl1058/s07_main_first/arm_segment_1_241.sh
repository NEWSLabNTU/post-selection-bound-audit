# run by the start step: segment 1 of seed 07; the waiter first, its allocator setting read back, the release file last
set -u
for x in /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s07 /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s07.json /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/RELEASE/RELEASE_P7_S07.json /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/RELEASE/RELEASE_P7_S07.json.sha256 /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets/s07_reference_xy30 /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets/s07_full_actions; do if [ -e $x ]; then echo "STOP exists: $x"; exit 2; fi; done
( cd /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/code_s06 && echo "1af7b7669f3597777890b5bd064bab827f2ce8945329aac75c22e673ae9ff076  CODE_MANIFEST.sha256" | sha256sum -c && sha256sum -c --quiet CODE_MANIFEST.sha256 ) || { echo "STOP code differs"; exit 2; }
cp -n /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/s07_main_first_2_start_package/WAITER_CONFIG_S07.json /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s07.json
if tmux has-session -t '=wfp7_s07_reference' 2>/dev/null; then echo "STOP tmux session exists"; exit 2; fi
tmux new-session -d -s wfp7_s07_reference "exec env TMPDIR=/tmp PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=4 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True nice -n 5 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -s /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/code_s06/waiter.py /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s07.json 98cc050af10136c6e3e634a7a2fa5ea114e1c425658cac0f4ada6f273e170124"
sleep 8
P=$(/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -c "import json; print(json.loads(open('/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s07/events.jsonl').readline())['pid'])")
tr '\0' '\n' < /proc/$P/environ | grep -x 'PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True' || { echo "STOP the allocator setting did not reach the waiter; no release is placed"; exit 3; }
cp -n /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/s07_main_first_2_start_package/RELEASE_P7_S07.json /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/s07_main_first_2_start_package/RELEASE_P7_S07.json.sha256 /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/RELEASE/
( cd /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/RELEASE && sha256sum -c RELEASE_P7_S07.json.sha256 ) || exit 2
cat /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s07/events.jsonl
date '+%F %T %z'
