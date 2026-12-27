nvidia-smi -L >/dev/null
echo "TMUX $(tmux ls 2>/dev/null | grep -c wf_formal_chain)"
cat /tmp3/thsxw_wf/wf1206/service/ex/chain.*.log | sed 's/^/LOG /'
echo "FREE $(nvidia-smi -i 0 --query-gpu=memory.free --format=csv,noheader,nounits)"
echo "PIDS $(pgrep -u thsxw -f '/tmp3/thsxw_wf/wf1206/service/phase142.py s2026' | tr '\n' ' ')"
echo SEEN
