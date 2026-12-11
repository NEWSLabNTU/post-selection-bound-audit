#!/usr/bin/env bash
set -eu
nvidia-smi -L
umask 077
root='/tmp3/thsxw_wf/cl788/full02_20261130_r6'
script="$root/coordinate_full02.py"
printf '%s  %s\n' '237d592108b0317edeec2b768e895b8c46062726567ba118974888782650f518' "$script" | sha256sum --check
exec /home/thsxw/cl464/venv310/bin/python -B "$script" launch
