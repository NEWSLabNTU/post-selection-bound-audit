set -eu
date -Is
tmux list-panes -a -F '#S #{pane_pid} #{pane_dead} #{pane_current_command}'
cd /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
sha256sum switch_n2_06/{switch_n2_06.sh,again243_n1_02.sh,config_N2_06.json}
head -3 switch_n2_06.log
pid=$(awk '/ SWITCH_START /{print $6;exit}' switch_n2_06.log)
ps -p "$pid" -o pid,ppid,etime,args | cut -c1-180
printf 'N1_DONE '; ls done | grep -c 'N1_20261006'
tail -n 2 job_N1.log | cut -c1-180
date -Is
