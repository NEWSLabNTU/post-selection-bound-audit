#!/usr/bin/env bash
# Re-run the existing thirteen cases against one candidate, inside disposable namespaces.
set -euo pipefail
candidate=$(realpath "$1")
out=$(realpath -m "$2")
tests=$(realpath cl417_exposure_retraining/checks/20261123_cl612/packages/localtest)
mkdir "$out"
stage=$(mktemp -d /tmp/cl417-regression.XXXXXXXX)
cp "$candidate" "$stage/watch_241_v5r2.py"
cp "$tests"/{world_watch5_cl612_r3.py,cases_watch5_cl612_r2.json,fake_job_cl612.py} "$stage/"
cmp "$candidate" "$stage/watch_241_v5r2.py"
python3 -I -B "$stage/world_watch5_cl612_r3.py" --list > "$out/cases.txt"
while IFS= read -r name; do
    timeout 180 unshare --user --map-root-user --mount --pid --fork --mount-proc --net \
        sh -eu -c '
            mount --make-rprivate /
            mount -t tmpfs tmpfs /home
            mkdir /home/thsxw
            mount -t tmpfs tmpfs /mnt
            mkdir /mnt/harness
            mount --bind "$1" /mnt/harness
            mount -o remount,bind,ro /mnt/harness
            mount -t tmpfs tmpfs /tmp
            cd /
            exec python3 -I -B /mnt/harness/world_watch5_cl612_r3.py "$2"
        ' sh "$stage" "$name" </dev/null >"$out/$name.obs.txt" 2>"$out/$name.stderr.txt"
done < "$out/cases.txt"
python3 -I -B "$tests/check_watch5_cl612_r2.py" "$out" > "$out/verdict.txt"
tail -1 "$out/verdict.txt"
