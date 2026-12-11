set -u
# CL992-S3 phase B, P10: copy-out of the P10 job's records and receipts into this wrapper's stdout, for the delivery.
# Read-only; writes nothing.  Each file is framed by '=== <path> sha256=<hex> ... BEGIN' and '=== <path> END'.  The
# identity manifest (one row per sample) is not printed: its digest, size and line count are.  No here-documents;
# nothing goes to the null device.
export LC_ALL=C
W=/tmp3/thsxw_wf/womd_v1
J=$W/logs/jobs/p10_r1
echo "CLOCK $(date '+%F %T %z') epoch $(date +%s.%N)"
show() {
  [ -f "$1" ] || { echo "=== $1 ABSENT"; return; }
  echo "=== $1 sha256=$(sha256sum "$1" | cut -c1-64) bytes=$(stat -c %s "$1") mtime=$(stat -c %y "$1") BEGIN"
  cat "$1"; echo; echo "=== $1 END"
}
for f in launch.json start.json exit.json pid.txt stdout.txt driver.out gate_log.txt code_sha256.txt resource_log.txt s3_read_all_r3.sh; do show "$J/$f"; done
for f in child_reader.json P10_check.txt; do show "$W/logs/p10_child/$f"; done
for f in p10_receipt.json written_counts.json lzf_roots.txt p10_reader_stop.txt; do show "$W/logs/p10/$f"; done
M=$W/logs/p10/p10_sample_identity_manifest.jsonl
[ -f "$M" ] && echo "MANIFEST $M sha256=$(sha256sum "$M" | cut -c1-64) bytes=$(stat -c %s "$M") lines=$(wc -l < "$M")" || echo "MANIFEST ABSENT"
echo "== p10 tree"; ls -la $W/logs/p10 $W/logs/p10_child
echo "== gate_scans.jsonl (last 2)"; tail -n 2 $W/logs/gate_scans.jsonl | cut -c1-600
echo "CLOCK_END $(date '+%F %T %z')"
