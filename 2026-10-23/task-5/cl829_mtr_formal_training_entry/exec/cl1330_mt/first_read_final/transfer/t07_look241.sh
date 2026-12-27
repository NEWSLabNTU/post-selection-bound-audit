nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Is; cat /home/thsxw/cl1341_transfer_code/receive.log | tail -12 | cut -c1-700; tmux -L cl1341recv list-panes -t recv -F '#{pane_pid} #{pane_dead}'
H=/home/thsxw/cl1341_mtr_ledgers_from139_20261223; for n in $H/0*; do echo "$n $(ls $n/w $n/ledger/w 2>/dev/null | grep -c npz)"; done; ls $H/admin
mount | grep labdrive_home; timeout 9 ls /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/cl1341_ledgers_139_to_241_20261223/markers
echo "count:"; cat /home/thsxw/cl1341_cv_rules_count/count.txt; ls /home/thsxw/cl1341_cv_rules_count
ps -u thsxw -o pid=,etimes=,cputimes=,args= | grep -a -E 'p01/code/entry5|cl1330_ndp|T1-REHEARSAL-r01/t1/|receive241|cv_rules' | grep -v grep | cut -c1-90; uptime; date -Is
