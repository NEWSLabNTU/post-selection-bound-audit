nvidia-smi -L >/dev/null
umask 077
if mkdir /tmp3/thsxw_wf/wf1206_walk_03/w5trace/forward 2>/dev/null; then
tmux new-session -d -s walk03_traced "umask 077; CUDA_VISIBLE_DEVICES= /usr/bin/strace --seccomp-bpf -f -ff -y -s 4096 -e signal=none -e trace=?open,?openat,?openat2,?creat,?open_by_handle_at,?execve,?execveat,?io_uring_setup -o /tmp3/thsxw_wf/wf1206_walk_03/w5trace/forward/t  /home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/wf1206_walk_03/service/phase142.py chain 2>&1 | tee /tmp3/thsxw_wf/wf1206_walk_03/service/ex/chain.traced.log"
tmux new-session -d -s walk03_stop "until grep -q '^HOLD' /tmp3/thsxw_wf/wf1206_walk_03/service/ex/chain.traced.log; do sleep 5; done; touch /tmp3/thsxw_wf/wf1206_walk_03/service/ex/chain.cancel; date"
fi
sleep 8; tmux ls; cat /tmp3/thsxw_wf/wf1206_walk_03/service/ex/chain.traced.log; echo STARTED
