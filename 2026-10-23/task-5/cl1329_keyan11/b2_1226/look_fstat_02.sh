# F_statistics opening, step 1b (research 11, 2026-12-26): the two journal folders hold event files only (#12647).
# Find where the NDPNet and DenseTNT first reads keep the per-arm, per-outer-fold choices.  Read-only.  Prints names,
# sizes and times of entries under the restricted / early_seal / records folders (depth 4, names only, no content),
# and code lines (code text only, capped) in the two first-read program trees that name choices, inner_U, chosen,
# early_seal or a sealed-record writer.  Opens no record.  Writes nothing; touches no process.
set -u
echo "STEP host $(hostname) $(date '+%F %T %z')"
N=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
D=/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1
for R in $N/restricted/early_seal $N/t1/records $D/restricted $D/T1.private $D/returned; do
  echo "== LIST $R"
  find "$R" -maxdepth 4 -printf '%y %s %TY-%Tm-%Td_%TH:%TM %p\n' 2>/dev/null | sort -k4 | head -80
done
for T in "$N/code $N/t1" "$D/code"; do
  echo "== CODE $T"
  grep -rn -E "choices|inner_U|'chosen'|early_seal|def seal|seal\(" $T --include=*.py 2>/dev/null | head -50 | cut -c1-230
done
echo "DATE $(date '+%F %T %z')"
