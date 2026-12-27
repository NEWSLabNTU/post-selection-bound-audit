# Read-only on 241: the closing lines of the seed-06 formal ledger run and of the joined certificate, for the report.
B=/home/thsxw/mtr_formal_241/throughput06_20261206; echo "NOW $(date -Iseconds)"
echo "== formal ledger run"; grep -nE 'READBACK|LEDGER_DONE|formal .*(5858|EXIT|DONE)|_EXIT' "$B/production_s06_gpu0_20261209/production.log" | tail -n 8 | cut -c1-260
ls "$B/production_s06_gpu0_20261209/formal" | head -n 12; find "$B/production_s06_gpu0_20261209/formal/w" -name '*.npz' | wc -l
echo "== join job"; tail -n 14 "$B/s06_join_20261212/job.log" | cut -c1-300
echo "== merge"; head -c 900 "$B/production_s06_joined_20261212/certificate/MERGE.json"; echo
ls -l --time-style=full-iso "$B/production_s06_joined_20261212/certificate" | cut -c1-160
df -B1 --output=avail,target /home | tail -n 1; echo READ_MAINLINE_END
