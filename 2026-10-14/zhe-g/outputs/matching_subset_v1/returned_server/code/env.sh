#!/bin/bash
date -u
nvidia-smi
df -h /root/autodl-tmp
free -m
cat /sys/fs/cgroup/memory.max /sys/fs/cgroup/cpu.max 2>/dev/null || true
/root/autodl-tmp/envs/confirmation/bin/python -c 'import sys,numpy; print(sys.version); print("NumPy",numpy.__version__)'
