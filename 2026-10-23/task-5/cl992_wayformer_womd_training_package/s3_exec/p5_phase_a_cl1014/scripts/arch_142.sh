# CL1014-03 P4 stop diagnostic, 142 read-only: CPU architecture. Writes nothing.
set -u
nvidia-smi --query-gpu=index,memory.used --format=csv
uname -m
lscpu | head -20
