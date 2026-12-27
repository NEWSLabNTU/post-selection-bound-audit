nvidia-smi -L >/dev/null
date '+NOW %F %T'
ls -d /home/thsxw/labdrive_home/CL1331_WF_*
for r in wf1206_walk_01 wf1206_walk_02; do for f in /tmp3/thsxw_wf/$r/service/ex/chain.*.log; do echo "LOG $f"; grep -v 'WAIT CARD' $f; done; done
R=/tmp3/thsxw_wf/wf1206
sha256sum $R/inventory.json $R/service/*.py $R/code/forward142.py 2>/dev/null
timeout 40 du -s -B1 /tmp3/thsxw_wf/wf1206_walk_01 /tmp3/thsxw_wf/wf1206_walk_02
