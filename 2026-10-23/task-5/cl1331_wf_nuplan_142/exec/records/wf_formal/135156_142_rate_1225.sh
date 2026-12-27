nvidia-smi -L >/dev/null
c(){ n=0; for d in /home/thsxw/labdrive_home/CL1331_WF_formal01_*; do n=$((n+$(find $d -name '*.ok' | wc -l))); done; echo "$(date +%T) $n"; }
c; sleep 20; c; tmux ls
