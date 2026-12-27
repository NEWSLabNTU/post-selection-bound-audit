# Read-only: the seed-06 certificate join log on 241, and whether the job is still running.
D=/home/thsxw/mtr_formal_241/throughput06_20261206/s06_join_20261212
echo "NOW $(date -Iseconds)"
tail -n 25 "$D/job.log" | cut -c1-400
echo "== process"; pgrep -af 'join_s06_cert|s06_join_20261212' | grep -v pgrep | cut -c1-200
echo "== output"; ls -l --time-style=full-iso "$D" | cut -c1-200
O=/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_joined_20261212/certificate
ls -l --time-style=full-iso "$O" | cut -c1-200; ls "$O/w" 2>/dev/null | wc -l; du -sb "$O" | cut -f1
echo READ_JOIN_END
