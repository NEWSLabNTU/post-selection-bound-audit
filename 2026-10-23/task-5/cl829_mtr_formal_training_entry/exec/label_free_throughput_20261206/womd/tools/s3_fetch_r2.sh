set -u
# r2/r3: reads inputs_r2 and logs/build_r2.log (builder r2 576cde34); inputs_r1 receipt and log are listed too.
# CL829 WOMD label-free throughput prep, step 3: read-only copy-out of the build and dry-check records for the report.
# Index, receipt, timing and verify files only (no input or output shards; their digests are inside INPUT.json and the
# LEDGER files). No writes on the server. Run after DRY_END is in logs/dry_r1.log.
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits
date -Iseconds
R=/home/thsxw/mtr_formal_241/throughput06_20261206
cd "$R" || { echo "STOP: task root absent"; exit 0; }
grep -q '^DRY_END ' logs/dry_r1.log || { echo "STOP: dry checks not finished"; tail -5 logs/dry_r1.log; exit 0; }
echo '== listing (size path), whole task root'
find . -type f -printf '%s %p\n' | sort -k2
LIST=""
for f in inputs_r2/INPUT.json inputs_r2/SELECTION.json inputs_r2/POPULATION.jsonl inputs_r2/BUILD_RECEIPT.json \
         logs/build_r2.log logs/dry_r1.log run_build_r2.sh run_dry_r1.sh verify_format_r1.json verify_synth_r1.json \
         inputs_r1/BUILD_RECEIPT.json inputs_r1/SELECTION.json logs/build_r1.log run_build_r1.sh; do
  if [ -f "$f" ]; then LIST="$LIST $f"; else echo "MISSING $f"; fi
done
for d in dry_format_r1 dry_synth_r1; do
  if [ -d "$d" ]; then
    LIST="$LIST $(find "$d" -type f \( -name '*.json' -o -name '*.jsonl' \) | sort | tr '\n' ' ')"
  else
    echo "MISSING $d"
  fi
done
TOTAL=$(du -cb $LIST | tail -1 | cut -f1)
echo "FETCH_BYTES $TOTAL"
if [ "$TOTAL" -gt 67108864 ]; then echo "STOP: selected files above 64 MiB, not sent"; exit 0; fi
echo '== sha256 of fetched files'
sha256sum $LIST
echo '== tar base64 begin'
tar --sort=name --mtime='2026-12-06 00:00:00' --owner=0 --group=0 --numeric-owner -cf - $LIST | xz -9 | base64 -w 0
echo
echo '== tar base64 end'
echo S3_END
