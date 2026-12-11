# CL447 read 4 (read-only): fetch two code files; list the C ledger code dir.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader 1>&2
Q=mnt/disk1/thsxw/unitraj_av2_v1
ls -la /$Q/code/task_C_cross_stage_ledger_v1_2 1>&2
cd / && tar --sort=name -czf - $Q/code/task_CL83_h5_serial_v4_1/dev_filter_confirm.py $Q/code/task_C_cross_stage_ledger_v1_2/cross_stage_ledger.py | base64 -w0; echo
