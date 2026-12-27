# Batch 2 item 4 part B (research 11, 2026-12-26), thirteenth read-only look, under the coordinator's order of 11:59
# (note c3340fe4..., question 2, condition 4 for Wayformer).  The key "cuts" = [19.0, 21.0] in the Wayformer first-read
# pre-label log is not named in the entry's .py files (look_v0_12, #12677).  This look prints the 06 run's command.json
# (1,134 B, the launch argv), and greps the .py files that argv names for "cuts" with two lines of context.
# No truth, label, stream, ledger or journal content.  Writes nothing; touches no process.
set -u
echo "STEP host $(hostname) $(date '+%F %T %z')"
C=/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-06-a01/command.json
echo "== command.json $(stat -c %s $C) $(sha256sum $C | cut -c1-64)"
cut -c1-1400 $C; echo
for f in $(grep -o -E '/[^" ]+\.py' $C | sort -u | head -6); do
  echo "== PY $f $(sha256sum $f 2>/dev/null | cut -c1-64)"
  grep -n -B2 -A2 -E "cuts" $f 2>/dev/null | head -40 | cut -c1-220
done
echo "DATE $(date '+%F %T %z')"
