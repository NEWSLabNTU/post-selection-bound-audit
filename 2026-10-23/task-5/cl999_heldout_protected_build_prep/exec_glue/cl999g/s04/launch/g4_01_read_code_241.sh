set -u
umask 077
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
# CL999G supplement 04 (c4ef3f2b), g4_01: read-only. Code root listing + the modules that shape the a1 package,
# and the rehearsal tree listing. Reads no data file, no label, no private root.
W=/home/thsxw/cl999_ho7b_decision
G=/home/thsxw/cl999_glue_rehearsal
echo "== code_r3 files"
cd "$W/code_r3" && find . -type f -name '*.py' | sort | xargs sha256sum
echo "== code_g1 tree"
find "$W/code_g1" -maxdepth 3 | sort | head -80
echo "== glue_rehearsal tree (depth 3, names only)"
find "$G" -maxdepth 3 -not -path '*/__pycache__*' | sort | head -200
for f in actions.py first_round_refs.py prejoin.py; do
  p=$(find "$W/code_r3" -name "$f" | head -1)
  echo "== FILE $p"; wc -l "$p"; cat "$p"
done
p=$(find "$W/code_r3" -name cl253_core.py | head -1)
echo "== FILE $p (donor_draw)"; grep -n "def donor_draw" -A 40 "$p"
