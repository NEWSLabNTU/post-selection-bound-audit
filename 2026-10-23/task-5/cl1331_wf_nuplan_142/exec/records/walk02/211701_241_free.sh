nvidia-smi -L >/dev/null
df -B1 --output=avail,target /tmp3 /home 2>/dev/null | cat
ls -la /tmp3/thsxw_wf/wf1206 2>/dev/null; ls /home/thsxw/wf_nuplan_7b_241_a01 2>/dev/null; tmux ls
