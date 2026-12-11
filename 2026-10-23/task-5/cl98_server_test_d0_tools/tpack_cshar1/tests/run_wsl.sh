#!/bin/bash
# CL v0.98 CSHA: run the fixture tests in the private tmpfs of tpack_t7r1/tests/wsl_private_tmpfs.sh.  usage: run_wsl.sh <out-json> [group ...]
cd "$(dirname "$0")/.." || exit 90
out="$1"; shift
exec bash ../tpack_t7r1/tests/wsl_private_tmpfs.sh python3 -B -I tests/test_remote_csha.py "$out" "$@"
