nvidia-smi -L >/dev/null
date '+NOW %F %T'
D=/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive
A=$(cd /tmp3/thsxw_wf/wf1206_walk_02/cache && sha256sum *.npz | sort)
B=$(cd $D && ls /tmp3/thsxw_wf/wf1206_walk_02/cache | grep npz | xargs sha256sum | sort)
for r in 01 03; do ( cd /tmp3/thsxw_wf/wf1206_walk_$r/cache && sha256sum *.npz | sort ) | sha256sum | sed "s/^/CACHE walk_$r /"; done
echo "$A" | sha256sum | sed 's/^/CACHE walk_02 /'; echo "$B" | sha256sum | sed 's/^/CACHE cl788 /'; echo "$B" | wc -l
for r in 01 02; do for x in /tmp3/thsxw_wf/wf1206_walk_$r/failed_*; do echo "F $x $(ls -A $x | tr '\n' ' ' | cut -c1-260)"; done; done
for s in s20261006 s20261007 s20261008; do echo "SHARDS walk_02/$s $(ls /tmp3/thsxw_wf/wf1206_walk_02/$s | grep -c npz)"; done
