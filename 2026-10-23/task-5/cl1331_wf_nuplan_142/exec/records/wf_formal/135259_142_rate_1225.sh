nvidia-smi -L >/dev/null
c(){ n=0; for d in /home/thsxw/labdrive_home/CL1331_WF_formal01_*; do n=$((n+$(find $d -name '*.ok' | wc -l))); done; echo "$(date +%T) $n"; }
c; sleep 30; c
tail -n 3 $(ls -t /tmp3/thsxw_wf/wf1206_walk_02/service/ex/chain.*.log | head -1)
du -s --apparent-size -BM /tmp3/thsxw_wf/wf1206_walk_02/s20261007 2>/dev/null
ls /tmp3/thsxw_wf/wf1206_walk_02/ | grep 20261007
