# CL447 read 3 (read-only): tar small code/config files to stdout as base64. No data files, nothing dev-named.
P=/mnt/disk1/thsxw/unitraj_av2_v1
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader 1>&2
cd /
U=mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj
Q=mnt/disk1/thsxw/unitraj_av2_v1
L="$Q/code/task_CL83_h5_serial_v4_1/*.py $Q/code/task_D_batch6_recovery_v0_5/E/*.py
$Q/code/task_CL65_h5_batch0006_r2/stage1_driver.py $Q/code/task_CL62_h5_batch0006/stage1_driver.py
$Q/runtime/task_CL65_h5_batch0006_r2/stage1r2_config.json $Q/runtime/task_CL65_h5_batch0006_r2/plan_write.json $Q/runtime/task_CL65_h5_batch0006_r2/plan_verify.json
$Q/runtime/task_CL62_h5_batch0006/stage1_config.json $Q/runtime/task_CL62_h5_batch0006/plan_write.json
$Q/runtime/task_CL75_h5_serial/serial_config_c2_v4_1.json $Q/runtime/task_CL75_h5_serial/serial_config_c2r_v4_1.json $Q/runtime/task_CL75_h5_serial/serial_config_c2r_v4_1_accept_0001.json
$Q/code/task_D_batch6_recovery_v0_5/inputs/by_sha/*/wayformer_expected.json $Q/code/task_D_batch6_recovery_v0_5/inputs/by_sha/*/autobot_expected.json
$Q/code/task_D_batch6_recovery_v0_5/inputs/by_sha/*/sample.json $Q/code/task_D_batch6_recovery_v0_5/inputs/by_sha/*/gate_report.json
$Q/code/task_D_batch6_recovery_v0_5/inputs/by_sha/*/autobot_read_config.json $Q/code/task_D_batch6_recovery_v0_5/inputs/INDEX_RECOVERY_SOURCE.json
$U/datasets/base_dataset.py $U/datasets/autobot_dataset.py $U/datasets/wayformer_dataset.py $U/datasets/common_utils.py $U/datasets/types.py $U/datasets/__init__.py
$U/configs/config.yaml $U/configs/method/autobot.yaml $U/configs/method/wayformer.yaml"
ls -d $L 2>&1 1>/dev/null | head 1>&2
tar --sort=name -czf - $(ls -d $L 2>/dev/null | grep -v -i -E 'dev_|confirm|seal|truth|womd|waymo') | base64 -w0
echo
