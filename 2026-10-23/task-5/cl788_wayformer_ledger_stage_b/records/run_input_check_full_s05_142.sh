#!/usr/bin/env bash
set -eu
nvidia-smi -L
umask 077
R='/tmp3/thsxw_wf/cl788/full01_20261130_s05'
cd "$R"
exec /home/thsxw/cl464/venv310/bin/python -B "$R/bundle/run_full_s05.py" input_check a6fff1c97bc58f37283d301a371b8d922f73e3456b803f881b66121bb6ba45ec --build-sha fc79c54a1eea157e50e8e06c99300587b7ca81697ff474714f5db49f463e8d9c
