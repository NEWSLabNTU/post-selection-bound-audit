#!/usr/bin/env bash
# CL574: WSL side of the query rehearsal.  Checks the frozen list, copies the frozen query, world and cases plus the fixtures (v3's three
# scripts from launch/out_r2, the 15 rebuild files from the CL534 rehearsal_02 fixtures) into a new /tmp folder, checks every copy, and runs
# each case once in its own namespace.  Writes only that /tmp folder and the new record folder; signals nothing outside its namespaces.
# usage: bash wsl_run_cl574.sh RECORD_NAME
set -u
set -C
E=/mnt/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl574
C=/mnt/d/Codex/2026-10-23/task-5/cl417_exposure_retraining
FX=$C/checks/20261123_cl534/records/rehearsal_02/fixtures/rebuild
stop() { echo "STOP: $*"; exit 3; }
case "$1" in ''|*/*|.*) stop "one plain record name";; esac
[ "$1" = rehearsal_03 ] || stop "r3 runs once, as rehearsal_03"
REC=$E/records/$1
mkdir "$REC" || stop "$REC exists"
( cd "$E" && sha256sum -c --strict --quiet records/query_frozen_r3/frozen.sha256 ) || stop "a frozen file differs"
S=$(mktemp -d /tmp/cl574_rehearsal.XXXXXX) || stop "mktemp"
cp "$E/query/query_cl574_241_r2.sh" "$E/rehearsal/world_cl574_r3.py" "$E/rehearsal/cases_cl574.json" "$S/" || stop "copy"
mkdir "$S/v3" "$S/v3/my" "$S/v3/b2" "$S/v3/b3" || stop "mkdir v3"
cp "$C/launch/out_r2/241/00000000_04_00.0/cl417-my-s20261007-v1/start_241.sh" "$S/v3/my/" || stop "copy v3 my"
cp "$C/launch/out_r2/241/00000000_04_00.0/cl417-my-smokeb2-s20261007-v1/start_241.sh" "$S/v3/b2/" || stop "copy v3 b2"
cp "$C/launch/out_r2/241/00000000_04_00.0/cl417-my-smokeb3-s20261007-v1/start_241.sh" "$S/v3/b3/" || stop "copy v3 b3"
cp -r "$FX" "$S/rebuild" || stop "copy rebuild"
# the copies against the frozen list (query, world, cases) and against the query's own SHA lines (v3, rebuild)
pins=$(grep -E ' [ *](query/query_cl574_241_r2[.]sh|rehearsal/world_cl574_r3[.]py|rehearsal/cases_cl574[.]json)$' "$E/records/query_frozen_r3/frozen.sha256" | sed -E 's# [ *](query|rehearsal)/#  #')
[ "$(printf '%s\n' "$pins" | grep -c .)" = 3 ] || stop "three pins"
( cd "$S" && printf '%s\n' "$pins" | sha256sum -c --strict --quiet - ) || stop "a copy is not the frozen file"
v3=$(sed -n "/<<'V3_SHA_EOF'/,/^V3_SHA_EOF\$/p" "$S/query_cl574_241_r2.sh" | grep -E '^[0-9a-f]{64}  ' | sed -E "s#  /home/thsxw/cl417_exposure/ctl/watch3/scripts/00000000_04_00.0/cl417-(my|my-smokeb2|my-smokeb3)-s20261007-v1/start_241.sh#  v3/\\1/start_241.sh#; s#v3/my-smokeb2/#v3/b2/#; s#v3/my-smokeb3/#v3/b3/#")
rb=$(sed -n "/<<'RB_SHA_EOF'/,/^RB_SHA_EOF\$/p" "$S/query_cl574_241_r2.sh" | grep -E '^[0-9a-f]{64}  ' | sed 's#  /home/thsxw/cl417_exposure/rebuild_cl526_01/#  rebuild/#')
[ "$(printf '%s\n' "$v3" | grep -c .)" = 3 ] && [ "$(printf '%s\n' "$rb" | grep -c .)" = 15 ] || stop "3 + 15 fixture lines"
( cd "$S" && printf '%s\n%s\n' "$v3" "$rb" | sha256sum -c --strict --quiet - ) || stop "a fixture copy is not the bytes the query expects"
[ "$(find "$S/rebuild" -type f | wc -l)" = 15 ] || stop "the rebuild copy holds other than 15 files"
echo "WSL work=$S python=$(python3 --version 2>&1) bash=$BASH_VERSION kernel=$(uname -r) started=$(date -Iseconds)"
echo "WSL copies checked: 3 frozen files, 3 v3 scripts, 15 rebuild files"
inner='mount -t tmpfs -o size="$2" tmpfs /home && mkdir -p /home/thsxw && mount -t tmpfs tmpfs /mnt && mkdir -p /mnt/harness && '
inner+='mount --bind "$0" /mnt/harness && mount -o remount,bind,ro /mnt/harness && '
inner+='mount -t tmpfs tmpfs /tmp && mount -t tmpfs tmpfs /var/tmp && mount -t tmpfs tmpfs /dev/shm && mount -t tmpfs tmpfs /run && '
inner+='mount -o remount,bind,ro / && cd / && exec /usr/bin/python3 -I -B /mnt/harness/world_cl574_r3.py "$1"'
n=0
while read -r name size; do
  n=$((n + 1))
  timeout 200 unshare -Urm --pid --fork --mount-proc sh -c "$inner" "$S" "$name" "$size" < /dev/null > "$REC/$name.obs.txt" 2> "$REC/$name.sandbox_stderr.txt"
  echo "case $n $name size=$size rc=$?"
done < <(python3 -I -B "$S/world_cl574_r3.py" --list)
( cd "$S" && printf '%s\n' "$pins" | sha256sum -c --strict --quiet - ) || { echo "STOP: a copied file changed"; exit 9; }
echo "WSL finished=$(date -Iseconds) cases=$n"
