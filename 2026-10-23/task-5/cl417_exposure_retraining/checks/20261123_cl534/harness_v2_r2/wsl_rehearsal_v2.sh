#!/usr/bin/env bash
# WSL side of harness v2: copies the frozen scripts and fixtures off /mnt (which each case hides) into a new /tmp folder, checks every copy
# against the freeze or the fixture list, and runs the driver once.  Only records/rehearsal_02 is accepted.
# Supersedes ../../20261122_cl526/wsl_rehearsal.sh.
# usage: bash wsl_rehearsal_v2.sh HARNESS_DIR RECORD_DIR
set -u
set -C
[ "$2" = "$(dirname "$1")/records/rehearsal_02" ] || { echo "STOP: only records/rehearsal_02"; exit 3; }
[ -f "$2/frozen.sha256" ] && [ ! -e "$2/observations" ] || { echo "STOP: not frozen, or already run"; exit 3; }
( cd "$1" && sha256sum -c --strict --quiet "$2/frozen.sha256" ) || { echo "STOP: a script differs from the frozen one"; exit 3; }
S=$(mktemp -d /tmp/cl417_rehearsal_v2.XXXXXX) || { echo "STOP: mktemp"; exit 3; }
cp -r "$2/fixtures" "$S/fixtures" || { echo "STOP: copy fixtures"; exit 3; }
cp "$1/sandbox_case_v2.py" "$1/rehearse_package_v2.py" "$S/" || { echo "STOP: copy scripts"; exit 3; }
pins=$(grep -E ' [ *](sandbox_case_v2|rehearse_package_v2)[.]py$' "$2/frozen.sha256")
[ "$(printf '%s\n' "$pins" | grep -c .)" = 2 ] || { echo "STOP: two pins"; exit 3; }
( cd "$S" && printf '%s\n' "$pins" | sha256sum -c --strict --quiet - ) || { echo "STOP: a copy is not the frozen script"; exit 3; }
( cd "$S/fixtures" && sha256sum -c --strict --quiet FIXTURES.sha256 ) || { echo "STOP: copied fixtures differ"; exit 3; }
echo "WSL work=$S python=$(python3 --version 2>&1) bash=$BASH_VERSION kernel=$(uname -r) started=$(date -Iseconds)"
printf '%s\n' "$pins" | sed 's/^/WSL copy as frozen /'
python3 -I -B "$S/rehearse_package_v2.py" "$S/fixtures" "$2/observations"
c=$?
( cd "$S" && printf '%s\n' "$pins" | sha256sum -c --strict --quiet - ) || { echo "STOP: a copied script changed"; exit 9; }
( cd "$S/fixtures" && sha256sum -c --strict --quiet FIXTURES.sha256 ) || { echo "STOP: a copied fixture changed"; exit 9; }
echo "WSL finished=$(date -Iseconds) rc=$c"
exit "$c"
