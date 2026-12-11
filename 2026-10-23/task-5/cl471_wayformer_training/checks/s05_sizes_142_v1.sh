# CL471 supplement 05: read-only sizes used to derive the watcher's disk thresholds.
nvidia-smi -L >/dev/null
echo "NOW $(date -Iseconds)"
for m in /home /tmp3; do echo "AVAIL $m $(df -B1 --output=avail $m | tail -1 | tr -d ' ')"; done
T=/tmp3/thsxw_wf
for f in $T/data/train-s02-batch-*/0.h5; do echo "RAW $(stat -c %s "$f") $f"; done
for d in $T/data/train-s02-batch-*/; do echo "RAWDIR $(du -sb "$d" | cut -f1) $d"; done
for d in $T/repack/lzf/train-s02-batch-*/; do echo "LZFDIR $(du -sb "$d" | cut -f1) $d"; done
echo "MANIFEST_G0001 $(stat -c %s /home/thsxw/wf_train/frozen/frozen_h_manifest_g0001.jsonl) $(wc -l < /home/thsxw/wf_train/frozen/frozen_h_manifest_g0001.jsonl)"
echo "OUR_HOME $(du -sB1 /home/thsxw/wf_train | cut -f1)"
