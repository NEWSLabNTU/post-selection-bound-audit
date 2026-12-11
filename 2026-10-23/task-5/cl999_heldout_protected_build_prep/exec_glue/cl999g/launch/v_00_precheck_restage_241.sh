set -u
umask 077
# CL999G v_00 (DRAFT for supplement 02, not run in supplement 01): read-only pre-launch check of the v0/L recomputation
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
W=/home/thsxw/cl999_ho7b_decision
J=/home/thsxw/cl999_glue_rehearsal/join_build
bad=0
say() { echo "$1"; case "$1" in *MISMATCH*|*FAIL*) bad=1;; esac; }
d=$(sha256sum -- "$W/code_r3/apply_heldout_r3.py" | cut -d" " -f1); if test "$d" = 93d83f37ad4eb96c58b7aec0b5d19d07d4bb752409f227bf207153aba1f76824; then say "driver $d MATCH"; else say "driver $d MISMATCH"; fi
c=$(cd "$W/code_r3" && find . -type f | wc -l); if test "$c" -eq 35; then say "code root files $c MATCH"; else say "code root files $c MISMATCH"; fi
d=$(sha256sum -- "$J/code_g1/restage_v0L.py" | cut -d" " -f1); if test "$d" = be26f604e17482c304ce66d26bdad451fd5258665fd5a95e64cade555e4529ac; then say "restage_v0L.py $d MATCH"; else say "restage_v0L.py $d MISMATCH"; fi
d=$(sha256sum -- "$J/code_g1/classify_restage_01.py" | cut -d" " -f1); if test "$d" = 854c8d90bac843c6e8269b7abfa45059ecfe7d02cc8ae7e6506a2a3670412828; then say "classify_restage_01.py $d MATCH"; else say "classify_restage_01.py $d MISMATCH"; fi
d=$(sha256sum -- "$W/inputs/config_ho7b_real.json" | cut -d" " -f1); if test "$d" = 8f09ae6d8e7f386e3eb74b7938bbb006e60d2f6b9bde5800674a49bcfa7c83e6; then say "config $d MATCH"; else say "config $d MISMATCH"; fi
d=$(sha256sum -- "$W/private_ho7b_a1/seal_manifest.json" | cut -d" " -f1); if test "$d" = 5267164302ee196511b09c69ce518ea09d17cf0547f135a8940fc6854b737daf; then say "a1 seal manifest $d MATCH"; else say "a1 seal manifest $d MISMATCH"; fi
if test ! -e "$W/code_g1"; then say "W/code_g1 absent: PASS"; else say "W/code_g1 exists: FAIL"; fi
if test ! -e "$W/private_ho7b_v0L_a1"; then say "private root v0L_a1 absent: PASS"; else say "private root v0L_a1 exists: FAIL"; fi
if test ! -e "$W/run_v0L_a1.exit"; then say "exit file absent: PASS"; else say "exit file exists: FAIL"; fi
if test -f "$W/inputs/denied_probe_cl999a.txt"; then say "denied probe present: PASS"; else say "denied probe: FAIL"; fi
if command -v strace >/dev/null; then say "strace present: PASS"; else say "strace: FAIL"; fi
if pgrep -f "apply_heldout_r3.py\|restage_v0L.py" >/dev/null; then say "another apply or restage process: FAIL"; else say "no apply or restage process running: PASS"; fi
if test $bad -eq 0; then echo "PRECHECK PASS"; else echo "PRECHECK FAIL"; fi
