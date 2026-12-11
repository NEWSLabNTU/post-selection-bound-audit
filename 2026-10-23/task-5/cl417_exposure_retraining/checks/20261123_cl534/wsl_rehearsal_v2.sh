#!/usr/bin/env bash
# WSL side of harness v2: copies the frozen scripts and fixtures off /mnt (which each case hides) into a new /tmp folder, checks them by SHA,
# and runs the driver once.  The driver writes each case's observation straight into the new record folder.
# Supersedes ../20261122_cl526/wsl_rehearsal.sh.
# usage: bash wsl_rehearsal_v2.sh CHECK_DIR RECORD_DIR
set -u
set -C
S=$(mktemp -d /tmp/cl417_rehearsal_v2.XXXXXX) || { echo "STOP: mktemp"; exit 3; }
cp -r "$2/fixtures" "$S/fixtures" || { echo "STOP: copy fixtures"; exit 3; }
cp "$1/sandbox_case_v2.py" "$1/rehearse_package_v2.py" "$S/" || { echo "STOP: copy scripts"; exit 3; }
( cd "$S/fixtures" && sha256sum -c --quiet FIXTURES.sha256 ) || { echo "STOP: copied fixtures differ"; exit 3; }
before=$(cd "$S" && sha256sum sandbox_case_v2.py rehearse_package_v2.py)
echo "WSL work=$S python=$(python3 --version 2>&1) bash=$BASH_VERSION kernel=$(uname -r) started=$(date -Iseconds)"
echo "$before" | sed 's/^/WSL copy /'
python3 -I -B "$S/rehearse_package_v2.py" "$S/fixtures" "$2/observations"
c=$?
after=$(cd "$S" && sha256sum sandbox_case_v2.py rehearse_package_v2.py)
[ "$before" = "$after" ] || { echo "STOP: a copied script changed"; exit 9; }
( cd "$S/fixtures" && sha256sum -c --quiet FIXTURES.sha256 ) || { echo "STOP: a copied fixture changed"; exit 9; }
echo "WSL finished=$(date -Iseconds) rc=$c"
exit "$c"
