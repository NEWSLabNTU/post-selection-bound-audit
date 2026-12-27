set -- /var/tmp/thsxw_mtr_womd07_139_20261210/production/formal /var/tmp/thsxw_mtr_womd07_139_20261210/production.log /var/tmp/thsxw_mtr_womd08_139_20261212/production/formal "$(ls /var/tmp/thsxw_mtr_womd08_139_20261212/production.log /var/tmp/thsxw_mtr_womd08_139_20261212/trig/s08.log 2>/dev/null | head -n 1)"
# Read-only, for the table GATE CL1067 section 3 asks for: path, digests, read-back record and its log line of one or more formal
# seed ledgers. Arguments: pairs FOLDER LOG. Opens HEADER.json, LEDGER.jsonl, READBACK.json, RUN_IDENTITY.json and the run log only: label-free
# files of our own runs; no shard content, no label, nothing written.
echo "LEDGERS_START $(date -Iseconds) $(hostname)"
while [ $# -ge 2 ]; do F=$1; L=$2; shift 2; echo "== $F"
  for f in HEADER.json LEDGER.jsonl READBACK.json RUN_IDENTITY.json; do echo "FILE $f $(stat -c '%s %y' "$F/$f" | cut -c1-30) $(sha256sum < "$F/$f" | cut -d' ' -f1)"; done
  echo "LEDGER_LINES $(wc -l < "$F/LEDGER.jsonl") SHARDS $(find "$F/w" -name '*.npz' | wc -l) SHARD_DIGESTS_IN_LEDGER $(grep -cE '"[a-z_]*sha256": ?"[0-9a-f]{64}"' "$F/LEDGER.jsonl")"
  echo "LEDGER_KEYS $(head -n 1 "$F/LEDGER.jsonl" | grep -oE '"[a-z_A-Z0-9]+":' | tr -d '":' | tr '\n' ' ')"; echo "READBACK $(tr -d '\n' < "$F/READBACK.json" | cut -c1-900)"
  echo "HEADER $(tr -d '\n' < "$F/HEADER.json" | tr -s ' ' | sed -E 's#"window_order": ?\[[^]]*\]#"window_order": "cut"#' | cut -c1-4000)"; echo "LOG $L"; grep -nE 'READBACK_PASS formal|LEDGER_STAGE_START formal|LEDGER_SAVED formal' "$L"; done; echo "LEDGERS_END $(date -Iseconds)"
