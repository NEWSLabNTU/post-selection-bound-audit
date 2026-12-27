nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
# Read-only: logs left by the release-form rehearsal on this host, and that the real recovery paths do not exist.
B=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/dense08_handoff_20261212; N=/var/tmp/thsxw_dense08_root_20261211
for f in $B/reh_recover_01/release_form/recover118_real.log $N/dryrun/recover_rehearsal_01/release_form/chain133_recover.log $N/dryrun/recover_rehearsal_01/release_form/LAUNCH_COUNT.txt; do
  test -e $f && { echo "== $f"; cut -c1-300 $f; }; done
ls -d $B/reh_recover_01/release_form_neg 2>/dev/null
for p in $B/recover_20261213 $N/server_waiter/chain133_recover.json $N/server_waiter/chain133_recover.log /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/dense08_handoff_r2_20261213; do
  test -e $p && echo "REAL PATH EXISTS $p" || echo "absent $p"; done
tmux ls 2>/dev/null | grep dense08; date -Is
