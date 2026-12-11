# CL447 read 2 (read-only): list E dir, recovery inputs, CL65/CL62 runtime, UniTraj dataset files. Names/sizes only.
P=/mnt/disk1/thsxw/unitraj_av2_v1
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
for d in "$P/code/task_D_batch6_recovery_v0_5" "$P/runtime/task_CL65_h5_batch0006_r2" "$P/runtime/task_CL62_h5_batch0006" "$P/runtime/task_CL75_h5_serial" ; do
  echo "=== $d"; find "$d" -maxdepth 4 -printf '%y %s %p\n' 2>&1 | grep -v -i -E 'confirm|seal|truth|womd|waymo' | head -120
done
U=$P/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj
echo "=== unitraj datasets/configs"; ls -la $U/datasets $U/configs $U/configs/method
