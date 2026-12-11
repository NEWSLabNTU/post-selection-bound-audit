#!/usr/bin/env bash
# CL536 candidate, not run: s11_ns_run_v1.sh unchanged, with one output stream.  Reason: checks/s14_harness_v3.reason.txt.
exec 2>&1
exec bash "$(dirname "$0")/s11_ns_run_v1.sh" "$@"
