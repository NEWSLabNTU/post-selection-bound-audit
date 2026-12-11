#!/usr/bin/env bash
set -eu
nvidia-smi -L
umask 077
printf '%s  %s\n' 'af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a' '/tmp3/thsxw_wf/cl788/full02_20261130_r6/bundle/run_full_ledger02.py' | sha256sum --check
exec '/home/thsxw/cl464/venv310/bin/python' -B '/tmp3/thsxw_wf/cl788/full02_20261130_r6/bundle/run_full_ledger02.py' start initial 20261007
