#!/bin/bash
# Environment record (no changes made).
date -u
hostname
nvidia-smi
nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv
df -h /root/autodl-tmp
df -B1 /root/autodl-tmp
free -m
/root/autodl-tmp/envs/confirmation/bin/python -c 'import sys,numpy,scipy,torch; print(sys.executable); print(sys.version); print("numpy",numpy.__version__,"scipy",scipy.__version__,"torch",torch.__version__)'
