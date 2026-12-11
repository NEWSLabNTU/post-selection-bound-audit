#!/usr/bin/env bash
# Stand-in rehearsal of step3_p4_x2_142.sh on the PC (own tooling).  usage: bash rehearse_p4_x2.sh OUT_DIR SRC_TREE
# SRC_TREE: a converted stand-in with shard folders 00000 00001 00002 (the relay rehearsal's src).
# Cases: P4X2-pass (3 shards PASS, X2 PASS, rc 0); P4X2-rerun (all skipped as PASS, X2 receipt kept, rc 0);
# P4X2-trunc (one file one byte short: that shard FAIL, exit 8, no X2); P4X2-extra (a manifest line of an unlisted shard:
# exit 8, no X2); P4X2-hold (a fake cpu-shard: exit 9, no receipts folder); P4X2-badsha (manifest digest differs: exit 5).
set -u
OUT=$1; SRC=$2
[ -e "$OUT" ] && { echo "refuse: $OUT exists"; exit 2; }
HERE=$(cd "$(dirname "$0")" && pwd)
mk() {  # mk CASE: a fresh W tree
  local w="$OUT/$1/W"
  mkdir -p "$w/code" "$w/manifests" "$w/logs" "$OUT/$1/proc"
  cp "$HERE/s3checks_r2.py" "$HERE/s3_throttle_r3.py" "$w/code/"
  printf '00000\n00001\n00002\n' > "$w/code/TRAIN_SHARDS_v1.txt"
  cp -r "$SRC" "$w/converted"
  python -I -B "$HERE/s3checks_r2.py" mkmanifest --root "$w/converted" --out "$w/manifests/converted_v2.sha256" > /dev/null
}
run() {  # run CASE [MSHA]
  local w="$OUT/$1/W" m
  m=${2:-$(sha256sum "$w/manifests/converted_v2.sha256" | cut -c1-64)}
  S3_W="$w" S3_PY=python S3_PROC="$OUT/$1/proc" S3_NICE= S3_DFPATH="$OUT" S3_MSHA="$m" S3_NSHARDS=3 \
    bash --noprofile --norc -s < "$HERE/step3_p4_x2_142.sh" > "$OUT/$1.out" 2>&1
  echo "rc=$?"
}
mk pass; echo "== P4X2-pass"; run pass; grep -E "^(P4 |P4_SUMMARY|RESULT|STOP|X2 rc)" "$OUT/pass.out"
echo "== P4X2-rerun"; cp "$OUT/pass.out" "$OUT/pass_first.out"; run pass; grep -E "^(P4 |P4_SUMMARY|X2 receipt|RESULT|STOP)" "$OUT/pass.out"
mk trunc; f="$OUT/trunc/W/converted/00001/g.pkl"; head -c $(( $(stat -c %s "$f") - 1 )) "$f" > "$f.t" && mv "$f.t" "$f"
echo "== P4X2-trunc"; run trunc; grep -E "^(P4 |P4_SUMMARY|STOP|== X2)" "$OUT/trunc.out"; echo "X2 receipt: $(ls "$OUT/trunc/W/receipts/X2.txt" 2>&1 | tail -1)"
mk extra; printf '%064d  00003/x.pkl\n' 0 >> "$OUT/extra/W/manifests/converted_v2.sha256"
echo "== P4X2-extra"; run extra; grep -E "^(P4_SUMMARY|STOP|== X2)" "$OUT/extra.out"
mk hold; mkdir -p "$OUT/hold/proc/4242"; printf 'python3\0/x/run_cl807_s08.py\0cpu-shard\0' > "$OUT/hold/proc/4242/cmdline"
echo "== P4X2-hold"; run hold; grep -E "^(GATE_HOLD|STOP)" "$OUT/hold.out"; echo "receipts folder: $(ls -d "$OUT/hold/W/receipts" 2>&1 | tail -1)"
mk badsha; echo "== P4X2-badsha"; run badsha 0000000000000000000000000000000000000000000000000000000000000000; grep -E "^(STOP|MANIFEST)" "$OUT/badsha.out" | cut -c1-160
