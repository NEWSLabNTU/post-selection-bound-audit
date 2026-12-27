nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
# CL1167 section 2 on 243, read only: my leftover processes, and whether the environment imports.
date -Is; cat /proc/loadavg; ps -u thsxw -o pid,ppid,etime,stat,cmd | grep -v "sshfs\|pipewire\|xdg\|dbus\|snapd" | cut -c1-200 | tail -15
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader
A=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203; ls -d $A/venv/lib/python3.10/site-packages/{torch,torch_cluster,torch_geometric,numpy}-*.dist-info
tail -5 $A/runtime/ndp06_env_setup.* 2>/dev/null | cut -c1-200; ls $A/runtime
iostat -dx 1 2 2>/dev/null | tail -8
