nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -u
C=/mnt/disk1/thsxw/cl680_mtr_pilot/cl711
echo "CLOCK $(date -Iseconds)"
sha256sum $C/smoke/* $C/rec_smoke/*
ls -la --time-style=full-iso $C/smoke $C/rec_smoke
for f in smoke/cl711_result.json smoke/cl711_per_scene.csv smoke/cl711_native_log.txt rec_smoke/samples.jsonl rec_smoke/child_stdout.txt; do
  echo "BEGIN_FILE $f"; cat "$C/$f"; echo "END_FILE $f"
done
echo "CLOCK_END $(date -Iseconds)"
