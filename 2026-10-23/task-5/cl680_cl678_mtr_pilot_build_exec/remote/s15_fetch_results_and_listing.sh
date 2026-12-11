nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -u
R=/mnt/disk1/thsxw/cl680_mtr_pilot
echo "CLOCK $(date -Iseconds)"
echo '== sha of result files'
sha256sum $R/a/checks_r2/* $R/a/p5/* $R/a/out/build_receipt.json $R/a/out/file_list.pkl
for f in a/checks_r2/timeline.txt a/checks_r2/p1_stdout.txt a/checks_r2/p5_stdout.txt a/checks_r2/p5_stderr.txt a/checks_r2/chain.sh a/p5/p5_result.json a/p5/p5_per_scene.csv a/out/build_receipt.json; do
  echo "BEGIN_FILE $f"; cat "$R/$f"; echo "END_FILE $f"
done
echo '== all files under task dir (bytes path)'
find "$R" -type f -printf '%s %P\n' | sort -k2
echo '== totals'
du -sb "$R"; find "$R" -type f | wc -l; df -B1 --output=avail /mnt/disk1 | tail -1
echo "CLOCK_END $(date -Iseconds)"
