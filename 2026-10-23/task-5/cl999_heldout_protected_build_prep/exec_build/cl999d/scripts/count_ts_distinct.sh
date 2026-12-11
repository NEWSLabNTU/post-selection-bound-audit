#!/bin/bash
# CL999D on the PC (from T5): number of distinct window-id-form anchor timestamps ("|" + 16 digits + "|") across the
# given files, and lines carrying one. Values are not printed.
set -u
echo "files $#; lines $(cat "$@" | grep -cE '\|[0-9]{16}\|'); distinct timestamps $(cat "$@" | grep -oE '\|[0-9]{16}\|' | sort -u | wc -l)"
