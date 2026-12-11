#!/bin/bash
# CL v0.99 formal: run a script in the private tmpfs of tpack_t7r1/tests/wsl_private_tmpfs.sh.  usage: run_wsl.sh <script under tests> <out-json> [args ...]
cd "$(dirname "$0")/.." || exit 90
script="$1"; shift
exec bash ../tpack_t7r1/tests/wsl_private_tmpfs.sh python3 -B -I "tests/$script" "$@"
