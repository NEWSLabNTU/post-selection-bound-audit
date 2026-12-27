nvidia-smi -L >/dev/null
tmux ls 2>/dev/null | grep -c walk02_chain; ls /tmp3/thsxw_wf/wf1206_walk_02/s20261007* /tmp3/thsxw_wf/wf1206_walk_02/authority/s20261007* 2>/dev/null | wc -l; ls -t /tmp3/thsxw_wf/wf1206_walk_02/service/ex/chain.*.log | head -1 | xargs tail -n 4; echo LOOKED
