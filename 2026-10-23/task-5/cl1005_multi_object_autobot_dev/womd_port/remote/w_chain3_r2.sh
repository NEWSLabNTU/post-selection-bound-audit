set -u
W=/home/thsxw/cl131/cl1005_multiobj/womd; A=$W/chain_v3.sh; B=$W/chain_v3_r2.sh
date -Iseconds
[ "$(sha256sum $A | cut -c1-64)" = 9fa9cd2574c7da23e10d8fc154ca8876f15ede3749e72e80ff1048d69a476be4 ] || { echo "STOP: source digest"; exit 4; }
test -e $B && { echo "STOP: $B exists"; exit 3; }
sed -e '/^    L=.*grep -c lat_measure)$/d' \
    -e 's/^    \[ "\$F" -ge 8192 \] && { .* } && break$/    [ "$F" -ge 8192 ] \&\& break/' \
    -e 's/ latency_jobs=\$L//' \
    -e 's/# read-only wait:.*$/# read-only wait: only while < 8 GiB is free on the card (owner instruction 2026-12-12 17:37)/' $A > $B
bash -n $B && echo "syntax ok"
echo "== diff"; diff $A $B
echo "== hold"; grep -n "" $B | sed -n 5,16p
grep -c -e lat_measure -e latency $B
sha256sum $B
echo "== card"; nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader -i 0
ps -u thsxw -o pid,args | grep -e chain_v3 -e wmo_ | grep -v grep
echo "=== state end"
