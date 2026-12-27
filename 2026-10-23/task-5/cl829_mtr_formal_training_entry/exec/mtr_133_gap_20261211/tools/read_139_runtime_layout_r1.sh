set -u
# CL1017-07 read-only: how the 139 seed-07 runtime was unpacked, so 133 can mirror it. No writes.
date -Iseconds
R=/var/tmp/thsxw_mtr_womd07_139_20261210
cd "$R" || exit 3
echo == tar head; tar tf environment.tar | head -8
echo == runtime top; ls runtime | head -20
ls runtime/bin | grep -E '^(python|python3|conda-unpack|activate)' 
head -1 runtime/bin/conda-unpack 2>/dev/null | cut -c1-120
echo == shared tree
find shared -maxdepth 2 | head -30
echo == shared manifest digest
( cd shared && find . -type f -print0 | sort -z | xargs -0 sha256sum ) > /dev/shm/cl1017_07_shared_manifest.$$ && sha256sum /dev/shm/cl1017_07_shared_manifest.$$ | cut -d' ' -f1 && wc -l < /dev/shm/cl1017_07_shared_manifest.$$ && cat /dev/shm/cl1017_07_shared_manifest.$$ | grep -E 'womd_throughput_gpu0|entry.py|editor.py|mtr_adapter.py|trial_eval.py|intention_A' ; rm -f /dev/shm/cl1017_07_shared_manifest.$$
echo == launcher
cat run_s07.sh
echo CL1017_07_139_LAYOUT_END
