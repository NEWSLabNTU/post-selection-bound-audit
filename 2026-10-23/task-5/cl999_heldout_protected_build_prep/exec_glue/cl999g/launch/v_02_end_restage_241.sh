set -u
umask 077
# CL999G v_02 (DRAFT for supplement 02, not run in supplement 01): after the exit file exists, read the exit code and
# PUBLIC.json (four fields), digest the outputs, classify the trace (classify_restage_01.py).  Never opens v0_L.npz,
# evidence.json or the error file.
echo "241 clock: $(date '+%F %T %z')"
W=/home/thsxw/cl999_ho7b_decision
J=/home/thsxw/cl999_glue_rehearsal/join_build
P="$W/private_ho7b_v0L_a1"
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
if test ! -e "$W/run_v0L_a1.exit"; then echo "exit file absent: still running or never started"; pgrep -f restage_v0L.py -a | head -3; exit 0; fi
echo "exit code: $(cat "$W/run_v0L_a1.exit")"
echo "PUBLIC.json: $(cat "$P/PUBLIC.json")"
ls -la "$P" | awk 'NR>1{print $1, $5, $9}'
for f in v0L_manifest.json v0_L.npz evidence.json PUBLIC.json read.trace; do
    if test -e "$P/$f"; then sha256sum -- "$P/$f" | sed "s#$P/##"; else echo "absent $f"; fi
done
if test -e "$P/restage_error.txt"; then echo "error file present ($(wc -c < "$P/restage_error.txt") bytes, not opened)"; fi
test "$(sha256sum -- "$J/code_g1/classify_restage_01.py" | cut -d" " -f1)" = 854c8d90bac843c6e8269b7abfa45059ecfe7d02cc8ae7e6506a2a3670412828 || { echo "classifier digest MISMATCH"; exit 4; }
"$PY" -I -B "$J/code_g1/classify_restage_01.py" "$P/read.trace" "$W/code_r3" "$W/code_g1"
echo "classifier rc $?"
