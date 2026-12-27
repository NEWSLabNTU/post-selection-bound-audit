#!/usr/bin/env bash
set -eu
nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv,noheader,nounits
date -Is
b=/home/thsxw/cl788
r="$b/wayformer_nuplan_policy31_runtime_cl1015"
o="$b/wayformer_nuplan_policy31_formal_20261211_a01"
job="$b/wayformer_nuplan_policy31_fit_cl1019_a01"
verify() { h=$1; f=$2; got=$(sha256sum "$f"); got=${got%% *}; printf 'EXPECTED %s OBSERVED %s FILE %s\n' "$h" "$got" "$f"; test "$got" = "$h"; }
verify d6aaa008ed94494d199f7976a18825b2986e6590b538aac9b34567c21efa5568 "$o/labels/HEADER.json"
verify d576452a7cad5de61ebfc5860a0052b1716a1d1ff23ca68f2887d0f72aba1cd0 "$r/inputs/FORMAL_PROFILE_CANDIDATE.json"
verify cc34e4ca16b3ea9b755c0e984a3ebef39e549cbb876c2f433d938adf18ebef49 "$r/RUNTIME_SHA256.txt"
verify 5da520baad8d32fc4d3b20b3136717c6dfdd4472c28a615802740e0bc0aba5a1 "$r/policy31/cl1012_r1/wrap_fit_241_r2.sh"
for f in "$o/fits" "$job" "$r/inputs_fit" "$r/CL1019_WAIT.log" "$r/CL1019_WAIT.sh"; do
  if test -e "$f" || test -L "$f"; then printf 'UNEXPECTED_EXISTING %s\n' "$f"; exit 9; else printf 'ABSENT %s\n' "$f"; fi
done
df -B1 --output=avail /home
grep '^MemAvailable:' /proc/meminfo
echo CL1019_PREFLIGHT_PASS
