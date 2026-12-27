# F_statistics opening, step 2 readback 2 (research 11, 2026-12-26): from the key-name run's own run.txt in
# /home/thsxw/cl1329_b2_01/fstatkeys01, every line that is not a KEY line (files, digests, selection-word paths, npz member
# names, NDPNet row-key census, word presence, DenseTNT file size and digest, open check), and the KEY lines of the
# NDPNet 20261006 seed.json at the first two levels.  No value is in run.txt.  Writes nothing.
set -u
S=/home/thsxw/cl1329_b2_01/fstatkeys01
echo "STEP host $(hostname) $(date '+%F %T %z')"
grep -v '^KEY ' "$S/run.txt" | grep -v -E '^(PROGRAM|SELFTEST|PROBE)' | cut -c1-600
echo "== NDPNet 20261006 seed.json top two levels"
grep -E '^KEY NDPNet\.20261006\.seed\.json(\.[^.]+){0,2} ' "$S/run.txt" | grep -v '\[\]' | cut -c1-200 | head -150
echo "DATE $(date '+%F %T %z')"
