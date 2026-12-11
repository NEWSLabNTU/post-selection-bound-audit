#!/usr/bin/env bash
# WSL side of the step-4 rehearsal: copies the fixtures off /mnt (which each case hides) into a new /tmp folder, then runs the driver.
# usage: bash wsl_rehearsal.sh CHECK_DIR FIXTURE_DIR
set -u
S=$(mktemp -d /tmp/cl417_rehearsal.XXXXXX) || { echo "STOP: mktemp"; exit 3; }
cp -r "$2" "$S/fixtures" || { echo "STOP: copy fixtures"; exit 3; }
cp "$1/sandbox_case.py" "$1/rehearse_package.py" "$S/" || { echo "STOP: copy scripts"; exit 3; }
echo "WSL work=$S python=$(python3 --version 2>&1) bash=$BASH_VERSION kernel=$(uname -r) started=$(date -Iseconds)"
python3 -I -B "$S/rehearse_package.py" "$S/fixtures"
c=$?
echo "WSL finished=$(date -Iseconds) rc=$c"
exit "$c"
