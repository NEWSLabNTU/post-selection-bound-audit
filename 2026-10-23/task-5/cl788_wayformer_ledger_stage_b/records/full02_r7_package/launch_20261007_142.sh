#!/usr/bin/env bash
set -eu
nvidia-smi -L
umask 077
printf '%s  %s\n' '6815a2d805df3abd6d968bf29cfe462153d1fda2974ee7d213cdd011f6f7501d' '/tmp3/thsxw_wf/cl788/full02_20261130_r6/bundle_r7/run_full_ledger02_r7.py' | sha256sum --check
exec '/home/thsxw/cl464/venv310/bin/python' -B '/tmp3/thsxw_wf/cl788/full02_20261130_r6/bundle_r7/run_full_ledger02_r7.py' launch 20261007 a01 e06bd618f829d50321481935c821439cba9d9420ba8052c2a16530d25b4d8ab4 --workers 8
