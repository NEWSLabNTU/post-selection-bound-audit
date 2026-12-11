nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -u
C=/mnt/disk1/thsxw/cl680_mtr_pilot/cl711
echo "CLOCK $(date -Iseconds)"
sha256sum $C/out/* $C/rec_out/* $C/code/* $C/inputs/* $C/selftest/*
wc -l $C/out/cl711_native_log.txt
for f in out/cl711_result.json out/cl711_per_scene.csv rec_out/measure.json rec_out/samples.jsonl rec_out/child_stdout.txt selftest/selftest_stdout.txt; do
  echo "BEGIN_FILE $f"; cat "$C/$f"; echo "END_FILE $f"
done
echo '== all files under cl711 (bytes path)'
find "$C" -type f -printf '%s %P\n' | sort -k2
echo '== totals'
du -sb "$C"; find "$C" -type f | wc -l; df -B1 --output=avail /mnt/disk1 | tail -1
ps -u "$(id -un)" -o pid,args | grep -E 'cl711_map_counts|run_measured' | grep -v grep | wc -l
echo "CLOCK_END $(date -Iseconds)"
