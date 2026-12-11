set -u
umask 077
# CL999G supplement 04/05, g4_09: read-only. Locate directories named by a 64-hex config digest that rehearse_g4.py's
# wrapper cases (B3b, B4, Cp) created through a shifted argument (private root = config digest, relative to the
# chain's working directory).  Lists names and sizes, prints failure.json reasons (synthetic run, exit 2).
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
echo "== chain cwd (bash pid 459627 ended; login cwd)"; pwd
echo "== 64-hex names in the login cwd and in join_build"
ls -la --time-style=+%F_%T . | grep -E ' [0-9a-f]{64}$' || echo "none in $(pwd)"
ls -la --time-style=+%F_%T /home/thsxw/cl999_glue_rehearsal/join_build | grep -E ' [0-9a-f]{64}$' || echo "none in join_build"
echo "== config digests of the wrapper cases (standins.json)"
grep -o '"B3b": {[^}]*}\|"B4": {[^}]*}\|"Cp": {[^}]*}' /home/thsxw/cl999_glue_rehearsal/join_build/g4/standins.json
for d in $(ls -d [0-9a-f]* 2>/dev/null | grep -E '^[0-9a-f]{64}$'); do
  echo "== $d"; ls -la --time-style=+%F_%T "$d"; echo "-- failure reason"; grep -o '"reason":"[^"]*"' "$d/failure.json"
  echo "-- PUBLIC"; cat "$d/PUBLIC.json"; echo
done
echo "== end $(date '+%F %T %z')"
