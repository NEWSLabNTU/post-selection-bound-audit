set -u
# CL1017-07 read-only: how the 139 seed-07 runtime was unpacked, so 133 can mirror it. No writes anywhere.
# r2 replaces r1 (never sent): r1 wrote and removed a temp file in /dev/shm.
date -Iseconds
R=/var/tmp/thsxw_mtr_womd07_139_20261210
cd "$R" || exit 3
echo == tar head; tar tf environment.tar | head -8
echo == runtime top; ls runtime | head -20
ls runtime/bin | grep -E '^(python|python3|conda-unpack|activate)$'
head -1 runtime/bin/conda-unpack 2>/dev/null | cut -c1-120
echo == shared tree
find shared -maxdepth 2 | head -30
echo == shared manifest
( cd shared && find . -type f -print0 | sort -z | xargs -0 sha256sum ) | sha256sum | cut -d' ' -f1
( cd shared && find . -type f | wc -l )
( cd shared && find . -type f -print0 | sort -z | xargs -0 sha256sum ) | grep -E 'womd_throughput_gpu0|/entry.py|/editor.py|/mtr_adapter.py|trial_eval.py|intention_A'
echo == launcher
cat run_s07.sh
echo CL1017_07_139_LAYOUT_END
