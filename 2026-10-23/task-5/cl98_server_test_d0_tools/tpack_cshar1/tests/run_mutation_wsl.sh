#!/bin/bash
# CL v0.98 CSHA: the mutation check in the private tmpfs.  usage: run_mutation_wsl.sh <out-json> [name part ...]
cd "$(dirname "$0")/.." || exit 90
out="$1"; shift
exec bash ../tpack_t7r1/tests/wsl_private_tmpfs.sh python3 -B -I tests/mutation_check_csha.py "$out" "$@"
