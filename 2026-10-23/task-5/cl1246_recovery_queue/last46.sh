set -u
date -Is
if [ "$(hostname)" = newslab-server133 ];then
 S=/var/tmp/thsxw_mtr_womd_share_pkg_20261212
 Z=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_noise_zero_20261214/pkg
 W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
 N=$W/n0_ndp08_133
 tail -2 /var/tmp/thsxw_mtr08_move_133_20261214/move.log|cut -c1-195
else
 S=/mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212
 Z=/mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg
 W=/mnt/wd/thsxw
 N=$W/n0_ndp08_139
fi
for d in "$S" "$Z";do
 echo "$d"
 tail -4 "$d/queue.log" | cut -c1-175
 if test -e "$d/STOP_ALL";then echo STOP_ALL; fi
done
tmux list-panes -a -F '#{session_name} #{pane_dead} #{pane_current_command}'
df -B1 "$W" /home/thsxw/labdrive_home
if [ -e "$N" ];then echo NDP_PRESENT;else echo NDP_ABSENT;fi
ls -1 "$W"| grep -E '(ndp|native|env|dense|NDP)'|head -26
date -Is
