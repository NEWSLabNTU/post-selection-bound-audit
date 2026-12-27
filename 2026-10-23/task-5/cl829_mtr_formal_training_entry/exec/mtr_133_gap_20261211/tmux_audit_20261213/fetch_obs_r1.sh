# Read-only: what the recorder of this host has written.
P=/mnt/wd/thsxw; [ -d $P/thsxw_mtr_womd_observe_20261213 ] || P=/var/tmp; cd $P/thsxw_mtr_womd_observe_20261213; echo "FETCH $(date -Iseconds) $(hostname)"; tail -n 3 observe.log
echo "OBS_ALIVE $(pgrep -u "$(id -un)" -f '^bash observe_r1.sh' | wc -l)"; cat snapshots.log; echo FETCH_END
