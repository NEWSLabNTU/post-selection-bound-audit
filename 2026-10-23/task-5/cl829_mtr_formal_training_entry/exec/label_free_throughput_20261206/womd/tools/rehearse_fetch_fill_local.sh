set -u
# Local stand-in rehearsal (tooling, PC only) of s3_fetch_r1.sh + materialize_tree.py and fill_measure.py.
# usage: bash rehearse_fetch_fill_local.sh SCRATCH_DIR   (SCRATCH_DIR must not exist)
T=$(cd "$(dirname "$0")" && pwd)
S="$1"
[ -e "$S" ] && { echo "STOP: $S exists"; exit 1; }
mkdir -p "$S/root/inputs_r1/w" "$S/root/logs" "$S/root/dry_format_r1" "$S/root/dry_synth_r1/formal"
cd "$S/root"
echo '{"version": "stand-in"}' > inputs_r1/INPUT.json
echo '{"windows": []}' > inputs_r1/SELECTION.json
printf '{"w": 1}\n{"w": 2}\n' > inputs_r1/POPULATION.jsonl
echo '{"exit": 0}' > inputs_r1/BUILD_RECEIPT.json
head -c 4096 /dev/urandom > inputs_r1/w/shard.npz
printf 'BUILD_START x\nBUILD_EXIT 0 x\n' > logs/build_r1.log
printf 'DRY_START x\nDRY_END x\n' > logs/dry_r1.log
echo 'echo build' > run_build_r1.sh
echo 'echo dry' > run_dry_r1.sh
echo '{"rows": {}}' > verify_format_r1.json
echo '{"pass": true}' > dry_format_r1/FORMAT_CHECK.json
echo '{"segments": []}' > dry_synth_r1/THROUGHPUT.json
printf '{"b": 1}\n' > dry_synth_r1/formal/LEDGER.jsonl
head -c 4096 /dev/urandom > dry_synth_r1/formal/out_0.npz
# verify_synth_r1.json deliberately absent: the fetch must print MISSING and go on
sed -e "s#^R=/home/thsxw/mtr_formal_241/throughput06_20261206#R=$S/root#" -e 's#^nvidia-smi #: nvidia-smi #' \
  "$T/s3_fetch_r1.sh" > "$S/s3_local.sh"
bash "$S/s3_local.sh" > "$S/s3_stdout.txt" 2>&1
echo "S3_LOCAL_RC $?"
grep -E '^(MISSING|FETCH_BYTES|STOP|S3_END)' "$S/s3_stdout.txt"
python -B "$T/materialize_tree.py" "$S/s3_stdout.txt" "$S/fetched"
echo "MATERIALIZE_RC $?"
python -B "$T/fill_measure.py" "$(printf 'a%.0s' $(seq 64))" "$(printf 'b%.0s' $(seq 64))" "$S/filled" > "$S/fill_stdout.txt"
echo "FILL_RC $?"
mkdir "$S/heredoc"
awk "/^cat > measure_inner_r1.sh <<'CL829_WOMD_INNER'\$/{p=1} p{print} /^CL829_WOMD_INNER\$/{p=0}" \
  "$S/filled/s9_measure_r1.sh" > "$S/heredoc/block.sh"
(cd "$S/heredoc" && bash block.sh)
BASH_INNER=$(sha256sum "$S/heredoc/measure_inner_r1.sh" | cut -d' ' -f1)
TOOL_INNER=$(grep '"inner_sha256"' "$S/filled/FILL_RECEIPT.json" | cut -d'"' -f4)
echo "INNER bash=$BASH_INNER tool=$TOOL_INNER"
[ "$BASH_INNER" = "$TOOL_INNER" ] && echo "INNER_MATCH yes" || echo "INNER_MATCH no"
grep -c "$TOOL_INNER" "$S/filled/s10_verify_real_r1.sh" | sed 's/^/S10_INNER_LINES /'
grep -n '__[A-Z_]*__' "$S/filled/s9_measure_r1.sh" "$S/filled/s10_verify_real_r1.sh" | sed 's/^/PLACEHOLDER_LINE /'
echo REHEARSAL_END
