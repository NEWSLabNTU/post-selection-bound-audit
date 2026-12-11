#!/bin/bash
# CL v0.98 WK: the Linux-side mutation check, detached, its output in test_results/mutation_wsl_final.log
cd "$(dirname "$0")/.." || exit 90
exec bash tests/run_wsl.sh mutation_check_wk.py test_results/mutation_wsl_final.json > test_results/mutation_wsl_final.log 2>&1
