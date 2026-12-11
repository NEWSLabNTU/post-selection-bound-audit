set -u
# Local stand-in rehearsal (tooling, PC only) of fill_measure_r2.py: fill with dummy digests, write the inner script with
# bash from the filled s9 here-document, and compare its digest with the tool's.
# usage: bash rehearse_fill_r2_local.sh SCRATCH_DIR   (SCRATCH_DIR must not exist)
T=$(cd "$(dirname "$0")" && pwd)
S="$1"
[ -e "$S" ] && { echo "STOP: $S exists"; exit 1; }
mkdir -p "$S/heredoc"
python -B "$T/fill_measure_r2.py" "$(printf 'c%.0s' $(seq 64))" "$(printf 'd%.0s' $(seq 64))" "$S/filled" > "$S/fill_stdout.txt"
echo "FILL_RC $?"
awk "/^cat > measure_inner_r1.sh <<'CL829_WOMD_INNER'\$/{p=1} p{print} /^CL829_WOMD_INNER\$/{p=0}" \
  "$S/filled/s9_measure_r1.sh" > "$S/heredoc/block.sh"
(cd "$S/heredoc" && bash block.sh)
BASH_INNER=$(sha256sum "$S/heredoc/measure_inner_r1.sh" | cut -d' ' -f1)
TOOL_INNER=$(grep '"inner_sha256"' "$S/filled/FILL_RECEIPT.json" | cut -d'"' -f4)
echo "INNER bash=$BASH_INNER tool=$TOOL_INNER"
[ "$BASH_INNER" = "$TOOL_INNER" ] && echo "INNER_MATCH yes" || echo "INNER_MATCH no"
grep -c "inputs_r2" "$S/filled/s9_measure_r1.sh" | sed 's/^/S9_INPUTS_R2_LINES /'
grep -c "inputs_r1" "$S/filled/s9_measure_r1.sh" | sed 's/^/S9_INPUTS_R1_LINES /'
grep -c "$TOOL_INNER" "$S/filled/s10_verify_real_r1.sh" | sed 's/^/S10_INNER_LINES /'
grep -n '__[A-Z_]*__' "$S/filled/s9_measure_r1.sh" "$S/filled/s10_verify_real_r1.sh" | grep -v ':[0-9]*:#' | sed 's/^/PLACEHOLDER_LINE_OUTSIDE_COMMENT /'
echo REHEARSAL_END
