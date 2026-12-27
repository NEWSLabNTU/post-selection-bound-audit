# CL1154 section 2, reading only, on 133: the two queue logs of this host.
S=/var/tmp/thsxw_mtr_womd_share_pkg_20261212; Z=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_noise_zero_20261214/pkg
grep -E ' SQ_(START|COMPUTED|NONE_LEFT|DONE|STOP) ?' $S/queue.log | sed 's/^/SQ /'; sed 's/^/ZQ /' $Z/queue.log; echo "READ_END $(date -Iseconds)"
echo == MOVE; cat /var/tmp/thsxw_mtr08_move_133_20261214/move.log; tmux ls; echo REP_END $(date -Iseconds)
