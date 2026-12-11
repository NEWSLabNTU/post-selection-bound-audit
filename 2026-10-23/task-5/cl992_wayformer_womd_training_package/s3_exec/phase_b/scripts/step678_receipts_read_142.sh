set -u
# CL992-S3 phase B: copy-out of the steps 6-8 receipts (jobs step678_r1 and step678_r2) into this wrapper's stdout, for
# the delivery; then the P13 counts.  Each file is framed by '=== <path> sha256=<hex> ... BEGIN' and '=== <path> END'.
# The cache files (0.h5) are not hashed here: DONE.json, DONE_LZF.json, P7 and P9 carry their digests.
# Writes only inside womd_v1/receipts/step8 and only files that are absent: p13_per_root.json, p13_reported.json and the
# P13 receipt, each written as <name>.part.<pid> then renamed (owner 2026-12-07: delete nothing).
#   p13_per_root.json: per raw root, records = the "P9 INFO records=" line of logs/lzf/<s>.p9.txt (counted from the H5
#     by s3checks_r2.py p9), raw_scenes = DONE.json converted, kept_scenes = converted - preprocess_skipped.
#   p13_reported.json: total_records = sum of DONE.json samples (the writer's own count, a second source), raw and
#     kept scenes summed from DONE.json, steps_per_epoch = ceil(total / 128), updates_150 = steps x 150.
#   P13: s3checks_r4a.py p13 --per-root --reported (phase A row P13, unchanged subcommand).
# No here-documents.  Nothing goes to the null device.
export LC_ALL=C
W=${S678_W:-/tmp3/thsxw_wf/womd_v1}
PY=${S678_PY:-/home/thsxw/cl464/venv310/bin/python}
C=$W/code
R8=$W/receipts/step8
SHARDS=$(grep -v '^#' $C/TRAIN_SHARDS_v1.txt | tr -d '\r')
echo "CLOCK $(date '+%F %T %z') epoch $(date +%s.%N)"
show() {
  [ -f "$1" ] || { echo "=== $1 ABSENT"; return; }
  echo "=== $1 sha256=$(sha256sum "$1" | cut -c1-64) bytes=$(stat -c %s "$1") mtime=$(stat -c %y "$1") BEGIN"
  cat "$1"; echo; echo "=== $1 END"
}
showcut() {  # long JSONL rows, each cut to $2 characters
  [ -f "$1" ] || { echo "=== $1 ABSENT"; return; }
  echo "=== $1 sha256=$(sha256sum "$1" | cut -c1-64) bytes=$(stat -c %s "$1") lines=$(wc -l < "$1") mtime=$(stat -c %y "$1") BEGIN (rows cut to $2 chars)"
  cut -c1-"$2" "$1"; echo "=== $1 END"
}
echo "######## 1 jobs"
for J in $W/logs/jobs/step678_r1 $W/logs/jobs/step678_r2; do
  for f in launch.json start.json pid.txt exit.json stdout.txt gate_log.txt code_sha256.txt; do show "$J/$f"; done
  showcut "$J/resource_log.txt" 400
  [ -f "$J/repack.out" ] && showcut "$J/repack.out" 400
  [ -f "$J/controller.out" ] && echo "=== $J/controller.out lines=$(wc -l < $J/controller.out) sha256=$(sha256sum $J/controller.out | cut -c1-64)"
done
echo "######## 2 step 6 controller"
FC=$W/logs/full_controller
for f in exit.json exit_step678_r1_paused_at_zero.json determinism_00008.json p7_full_vs_a.txt p7_full_vs_b.txt; do show "$FC/$f"; done
showcut $FC/status.jsonl 600
showcut $FC/throttle.jsonl 3000
for f in start_checks.jsonl reading_errors.jsonl gate.jsonl; do [ -f "$FC/$f" ] && showcut "$FC/$f" 600; done
echo "######## 3 receipts"
for f in $W/receipts/step6/P12_full.txt $W/receipts/step6/done_roots.jsonl $W/receipts/step7/P8_inputs.txt $W/receipts/step7/P8.txt \
         $W/receipts/step8/p9_per_root.txt $W/receipts/step8/P12_lzf.txt $W/receipts/step8/X1.txt; do show "$f"; done
for f in $W/receipts/step6/X1_before.txt $W/receipts/step8/X1_after.txt; do
  [ -f "$f" ] && echo "=== $f sha256=$(sha256sum $f | cut -c1-64) lines=$(wc -l < $f)" || echo "=== $f ABSENT"
done
echo "######## 4 step 7 key files"
echo "wf_keys files=$(ls $W/p8/wf_keys/*.jsonl | wc -l) part_files=$(ls $W/p8/wf_keys | grep -c '\.part\.')"
for f in $W/p8/ref/full_sample_identity_manifest.jsonl $W/p8/ab_keys_all.jsonl $W/p8/wf_keys_all.jsonl; do
  echo "$f sha256=$(sha256sum $f | cut -c1-64) lines=$(wc -l < $f) bytes=$(stat -c %s $f) mtime=$(stat -c %y $f)"
done
cmp $W/p8/ab_keys_all.jsonl $W/p8/wf_keys_all.jsonl && echo "CMP ab_keys_all == wf_keys_all (byte-identical)"
stat -c 'inode %i links %h %n' $W/p8/ab_keys_all.jsonl $W/p8/wf_keys_all.jsonl
for s in 00008 00994; do echo "wf_keys $s: $(wc -l < $W/p8/wf_keys/$s.jsonl) lines, log [$(tail -n 1 $W/p8/wf_keys/$s.log.* | cut -c1-300)]"; done
echo "######## 5 step 8 per-root records"
showcut $W/logs/lzf/gate/throttle.jsonl 3000
for s in 00008; do for f in p9.txt verify.txt repack.log relist.log p9.json repack.json; do show $W/logs/lzf/$s.$f; done; done
echo "== P9 INFO records per root"
for s in $SHARDS; do echo "$s $(grep -h '^P9 INFO records=' $W/logs/lzf/$s.p9.txt | tail -n 1)"; done
echo "== lzf and raw sizes per root (0.h5 bytes)"
for s in $SHARDS; do echo "$s raw=$(stat -c %s $W/cache_raw/training-$s/0.h5) lzf=$(stat -c %s $W/cache_lzf/training-$s/0.h5)"; done
echo "######## 6 P13"
mkdir -p $R8
if [ ! -e $R8/p13_per_root.json ]; then
  first=1
  { printf '{'
    for s in $SHARDS; do
      D=$W/cache_raw/training-$s/DONE.json
      c=$(grep -o '"converted": [0-9]*' $D | grep -o '[0-9]*$')
      k=$(grep -o '"preprocess_skipped": [0-9]*' $D | grep -o '[0-9]*$')
      r=$(grep -h '^P9 INFO records=' $W/logs/lzf/$s.p9.txt | tail -n 1 | grep -o '[0-9]*$')
      [ "$first" = 1 ] || printf ', '
      first=0
      printf '"training-%s": {"records": %s, "raw_scenes": %s, "kept_scenes": %s}' "$s" "$r" "$c" "$((c - k))"
    done
    printf '}\n'; } > $R8/p13_per_root.json.part.$$ && mv $R8/p13_per_root.json.part.$$ $R8/p13_per_root.json
fi
if [ ! -e $R8/p13_reported.json ]; then
  tot=0; raw=0; kept=0
  for s in $SHARDS; do
    D=$W/cache_raw/training-$s/DONE.json
    n=$(grep -o '"samples": [0-9]*' $D | grep -o '[0-9]*$')
    c=$(grep -o '"converted": [0-9]*' $D | grep -o '[0-9]*$')
    k=$(grep -o '"preprocess_skipped": [0-9]*' $D | grep -o '[0-9]*$')
    tot=$((tot + n)); raw=$((raw + c)); kept=$((kept + c - k))
  done
  steps=$(( (tot + 127) / 128 ))
  printf '{"total_records": %s, "raw_scenes": %s, "kept_scenes": %s, "steps_per_epoch": %s, "updates_150": %s}\n' "$tot" "$raw" "$kept" "$steps" "$((steps * 150))" \
    > $R8/p13_reported.json.part.$$ && mv $R8/p13_reported.json.part.$$ $R8/p13_reported.json
fi
if [ ! -e $R8/P13.txt ]; then
  $PY -I -B $C/s3checks_r4a.py p13 --per-root $R8/p13_per_root.json --reported $R8/p13_reported.json > $R8/P13.txt.part.$$ 2>&1
  echo "p13 rc=$?"
  mv $R8/P13.txt.part.$$ $R8/P13.txt
fi
for f in $R8/p13_per_root.json $R8/p13_reported.json $R8/P13.txt; do show "$f"; done
echo "######## 7 state"
echo "raw_DONE=$(ls $W/cache_raw/*/DONE.json | wc -l) lzf_DONE=$(ls $W/cache_lzf/*/DONE_LZF.json | wc -l) lzf_roots=$(ls -d $W/cache_lzf/training-* | wc -l)"
echo "own processes:"; pgrep -af 's3_controller_wf_r4a|step678_job|s3_write_wf|repack_h5|extract-keys|verify_repack' | cut -c1-200
df -B1 /tmp3; grep -E 'MemTotal|MemAvailable' /proc/meminfo; cat /proc/loadavg
echo "CLOCK_END $(date '+%F %T %z')"
