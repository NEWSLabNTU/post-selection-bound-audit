nvidia-smi -L >/dev/null
CUDA_VISIBLE_DEVICES=MIG-1f985427-c4d5-5325-8248-9d6294931ce8 CUBLAS_WORKSPACE_CONFIG=:4096:8 /home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/wf1206_walk_01/service/phase142.py observe 2>&1 | tail -n 8
