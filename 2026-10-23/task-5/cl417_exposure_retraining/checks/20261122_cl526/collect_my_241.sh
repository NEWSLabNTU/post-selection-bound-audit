# CL514 section 6.4: the M_Y files now on 241, facts for the byte check.  Compares nothing, writes nothing.
# Scope: this task's own directories (/home/thsxw/cl417_exposure, /mnt/evo/thsxw/cl417_exposure/h5_trainorder named files).
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader || { echo "QUERY_ERROR nvidia-smi"; exit 20; }
export LC_ALL=C
H=/home/thsxw/cl417_exposure
E=/mnt/evo/thsxw/cl417_exposure/h5_trainorder
echo "QUERY_START|$(date -Iseconds)"
one() { echo "FILE|$(nice -n 19 sha256sum < "$1" | cut -c1-64)|$(stat -c %s "$1")|${1#$H/}"; }
for d in my my_r2; do
  find "$H/$d" -type f | while IFS= read -r f; do one "$f"; done
  find "$H/$d" -type l | while IFS= read -r l; do echo "LINK|$(readlink "$l")|$([ -e "$l" ] && echo resolves || echo dangling)|${l#$H/}"; done
  find "$H/$d" ! -type f ! -type l ! -type d -printf "OTHER|%y|$d/%P\n"
done
for d in "$H"/smoke/my*; do
  [ -d "$d/code" ] || continue
  echo "SMOKE|${d#$H/}"
  find "$d/code" -type f | while IFS= read -r f; do one "$f"; done
done
find "$H/ctl" -type f -path '*cl417-my-*' -name start_241.sh | while IFS= read -r f; do one "$f"; done
for f in ctl/watch/watch_241.py ctl/watch/SCRIPT_SHA256.json ctl/watch2/watch_241_v2.py ctl/watch3/watch_241_v3.py ctl/watch3/SCRIPT_SHA256.json ctl/SEAL_my_inputs.sha256; do one "$H/$f"; done
echo "SEAL|$(base64 -w0 "$H/ctl/SEAL_my_inputs.sha256")"
for f in "$E"/*/0.h5; do echo "H5|$(stat -c '%s|%Y|%a' "$f")|${f#$E/}"; done
for f in "$E"/*/file_list.pkl; do echo "FORMAL_LIST|$(sha256sum < "$f" | cut -c1-64)|${f#$E/}"; done
R=$H/rebuild_cl526_01
for f in "$R"/bin/* "$R"/src/* "$R"/inputs/my.json "$R"/runs/my/nocuda/*; do one "$f"; done
for p in my_r2/code my_r2/runtime my_r2/prestart smoke/my_r2_b2 smoke/my_r2_b3 ctl/watch4; do
  if [ -e "$H/$p" ]; then echo "PATH|$p|present"; else echo "PATH|$p|absent"; fi
done
echo "WATCHERS|$(pgrep -u thsxw -f 'watch_241' | wc -l)"
echo "QUERY_END|$(date -Iseconds)"
