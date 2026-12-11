set -u
R=/mnt/disk1/thsxw/cl680_mtr_pilot/a/rec
echo "CLOCK $(date -Iseconds)"
sha256sum $R/measure.json $R/samples.jsonl $R/child_stdout.txt
echo BEGIN_MEASURE
cat $R/measure.json
echo
echo END_MEASURE
echo BEGIN_SAMPLES
cat $R/samples.jsonl
echo END_SAMPLES
