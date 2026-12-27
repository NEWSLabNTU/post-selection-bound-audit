nvidia-smi -L >/dev/null
echo ALIVE $(tmux ls 2>/dev/null | grep -c walk02_chain); echo USED $(ls -d /tmp3/thsxw_wf/wf1206_walk_02/s2026100[78]* /tmp3/thsxw_wf/wf1206_walk_02/authority/s2026100[78]* 2>/dev/null | wc -l); echo LOOKED
