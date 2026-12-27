nvidia-smi -L >/dev/null
ls /tmp3/thsxw_wf/wf1206/authority/s2026* /tmp3/thsxw_wf/wf1206/s2026* /tmp3/thsxw_wf/wf1206/service/ex/s2026* 2>/dev/null | wc -l | sed 's/^/TRACE /'
echo "CHAIN $(tmux ls | grep -c wf_formal_chain)"
cat /tmp3/thsxw_wf/wf1206/service/ex/chain.*.log | tail -n 2
echo SEEN
