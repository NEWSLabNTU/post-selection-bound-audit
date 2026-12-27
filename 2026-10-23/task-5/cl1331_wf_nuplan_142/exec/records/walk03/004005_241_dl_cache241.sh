nvidia-smi -L >/dev/null
date '+NOW %F %T'
for r in 01 02 03; do ( cd /home/thsxw/wf_nuplan_7b_walk_$r/cache && sha256sum *.npz | sort ) | sha256sum | sed "s/^/CACHE walk_$r /"; done
for x in /home/thsxw/wf_nuplan_7b_walk_01/failed_*; do echo "F $x $(ls -A $x | tr '\n' ' ' | cut -c1-260)"; done
