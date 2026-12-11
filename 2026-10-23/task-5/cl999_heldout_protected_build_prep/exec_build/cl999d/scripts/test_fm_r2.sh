#!/bin/bash
# Local test of the r2 name filter in st_main_r2.sh: loads its fm() and runs it on synthetic lines (no real ids).
set -u
eval "$(sed -n '/^fm() {/,/}'"'"'; }$/p' "$(dirname "$0")/st_main_r2.sh")"
printf '%s\n' '<REC>|1234567890123456|ego actions=5' \
  '2000.01.01.00.00.00_veh-9|1234567890123456|ego actions=7' \
  'digest 0123456789012345678abcdef and free_bytes 2146800365568' \
  'SPL is ho7b: yes' 'split is ho7b: yes' | fm
