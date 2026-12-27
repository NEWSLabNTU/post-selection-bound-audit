nvidia-smi -L >/dev/null
CUDA_VISIBLE_DEVICES=MIG-1f985427-c4d5-5325-8248-9d6294931ce8 /home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/wf1206_walk_02/service/phase142.py try_hold 2000000000 2>&1 | tail -n 5
sleep 1; nvidia-smi --query-gpu=memory.used,memory.free --format=csv,noheader -i 0
