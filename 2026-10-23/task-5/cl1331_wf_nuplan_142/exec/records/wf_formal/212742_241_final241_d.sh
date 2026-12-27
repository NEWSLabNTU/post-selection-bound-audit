nvidia-smi -L >/dev/null
date '+NOW %F %T'
R=/home/thsxw/wf_nuplan_7b_241_a01
timeout 20 sha256sum $R/inventory.json $R/service/*.py
timeout 50 du -s -B1 /home/thsxw/wf_nuplan_7b_walk_01 /home/thsxw/wf_nuplan_7b_walk_02
ps -p 2459773 -o pid,stat,etimes --no-headers; echo END
