nvidia-smi
echo '== LIST'
nvidia-smi -L
echo '== GPUS'
nvidia-smi --query-gpu=index,uuid,name,pci.bus_id,mig.mode.current,memory.used,memory.total,utilization.gpu --format=csv
echo '== APPS_ALL'
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
echo '== APPS_GPU0'
nvidia-smi -i 0 --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
echo '== APPS_GPU1'
nvidia-smi -i 1 --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
echo '== MOUNT'
findmnt -rn --mountpoint /home/thsxw/labdrive_home -o SOURCE,FSTYPE
echo '== DF'
df -B1 /tmp3
echo '== PATHS'
for p in /tmp3/thsxw_mtr_formal/mig08_acceptance_20261206 /home/thsxw/labdrive_home/mtr_formal/nuplan/mig08_acceptance_20261206 /home/thsxw/labdrive_home/mtr_formal/nuplan /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261007 /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008 /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261007-a0001 /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0001 /tmp3/thsxw_mtr_formal/frozen/nuplan/order_20261006.jsonl /tmp3/thsxw_mtr_formal/frozen/nuplan/order_20261007.jsonl /tmp3/thsxw_mtr_formal/frozen/nuplan/order_20261008.jsonl /tmp3/thsxw_mtr_formal/artifacts/nuplan_intention_points.pkl /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/bindings/membership_20261006.jsonl /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/bindings/membership_20261007.jsonl /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/bindings/membership_20261008.jsonl /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/bindings/frozen_roots.json /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a/entry/train_entry.py; do
 if test -e "$p"; then ls -ld "$p"; else echo "ABSENT $p"; fi
done
echo '== DONE'
