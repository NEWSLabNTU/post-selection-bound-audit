date -Iseconds
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
F=$(find /home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008 /home/thsxw/cl131/formal_s20261007/code -name base_dataset.py 2>/dev/null | head -3); echo "$F"
for f in $F; do sha256sum $f; grep -n "center_gt_trajs\|def transform_trajs_to_center_coords\|rot_vel_by_heading\|center_objects\[:, 6\]\|heading_index" $f | head -24; done
