date -Iseconds
N=/home/thsxw/cl131/cl254_trainbias
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
mkdir -p $N/strip && base64 -d > $N/strip/strip_small_cells.py <<'B64EOF'
__SCB64__
B64EOF
got=$(sha256sum $N/strip/strip_small_cells.py | cut -c1-64); [ "$got" = "__SCSHA__" ] || { echo "STOP: script SHA"; exit 4; }
sha256sum $N/real/out/SUMMARY_DEV.json
nice -n 19 $PY -B $N/strip/strip_small_cells.py $N/real/out/SUMMARY_DEV.json; echo "rc $?"
sha256sum $N/real/out/*; ls -la $N/real/out
grep -rl '"q10"' $N --include=*.json 2>/dev/null
