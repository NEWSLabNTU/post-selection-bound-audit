nvidia-smi -L >/dev/null
R=/tmp3/thsxw_wf/wf1206_walk_02
stat -c '%.19y %s %n' $R/s20261006.access.json $R/s20261006.controls.json $R/s20261006/HEADER.json $R/s20261006/COMPLETE.json $R/s20261006.done.json $R/s20261007.access.json | sed "s#$R/##"
ls -tr --time-style=+%T -l $R/s20261006/*.npz | sed -n '1p;$p' | cut -c30-120
tail -n 5 $R/service/ex/chain.*.log; uptime