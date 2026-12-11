#!/bin/bash
# Local WSL smoke of r23_241_find.sh on a synthetic tree (no real data): one hit of the right size, one of a wrong size,
# one symlink hit, one unreadable directory, one recording-shaped synthetic name to be masked.
set -u
S=/tmp/cl968_s08_smoke_r23; rm -rf "$S"; mkdir -p "$S/T/h5" "$S/T/scenes" "$S/T/inputs" "$S/T/run" "$S/home/a" "$S/mnt/evo/x" "$S/mnt/lab/y" "$S/mnt/locked"
echo JOB_DONE > "$S/T/run/job_end.txt"; : > "$S/T/scenes/f.pkl"
truncate -s 38161149300 "$S/home/a/nuplan-v1.1_train_boston.zip"
truncate -s 10 "$S/mnt/lab/y/nuplan-v1.1_val.zip"
mkdir -p "$S/mnt/evo/x/2000.01.01.00.00.00_veh-0_00001"; truncate -s 5 "$S/mnt/evo/x/2000.01.01.00.00.00_veh-0_00001/nuplan-v1.1_test.zip"
ln -s ../lab/y/nuplan-v1.1_val.zip "$S/mnt/evo/nuplan-v1.1_val.zip"
: > "$S/mnt/locked/nuplan-v1.1_train_vegas_1.zip"; chmod 000 "$S/mnt/locked"
CL968_T=$S/T CL968_MNT=$S/mnt CL968_HOME=$S/home bash "$1"
echo "smoke rc $?"
chmod 755 "$S/mnt/locked"; rm -rf "$S"
