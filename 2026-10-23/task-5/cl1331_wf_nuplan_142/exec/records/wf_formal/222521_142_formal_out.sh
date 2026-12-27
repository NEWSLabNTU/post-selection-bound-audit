nvidia-smi -L >/dev/null
b=$(ls -d /home/thsxw/labdrive_home/CL1331_WF_formal01_* | head -1); a=$(ls $b/from241/* | grep -c ok$); sleep 20; c=$(ls $b/from241/* | grep -c ok$); echo "frames $a -> $c in 20 s"
R=/tmp3/thsxw_wf/wf1206; ls $R; ls $R/cache 2>/dev/null | wc -l; tmux ls; tail -n 3 $R/service/ex/chain.*.log