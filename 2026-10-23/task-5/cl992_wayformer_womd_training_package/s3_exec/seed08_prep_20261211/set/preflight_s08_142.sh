#!/usr/bin/env bash
# Seed-08 preparation, read-only preflight on 142 (2026-12-11): writes nothing, starts nothing.
set -u
export LC_ALL=C
w=/tmp3/thsxw_wf/womd_v1
date -Is
nvidia-smi -L
nvidia-smi -i 1 --query-gpu=uuid,pci.bus_id,mig.mode.current --format=csv,noheader
printf 'GPU1_PIDS %s\n' "$(nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv,noheader,nounits | tr '\n' ' ')"
df -B1 --output=avail "$w" | tail -1 | sed 's/^/AVAILABLE_BYTES /'
cd /home/thsxw/wf_train/entry && sha256sum entry_launcher.py train_entry.py entry_config.py entry_ledger.py
for p in "$w/configs/womd-s20261008-v1-readcheck.json" "$w/train/womd-s20261008-v1-readcheck" \
         "$w/configs/application_womd-s20261008-v1.json" "$w/configs/womd-s20261008-v1-application-corrected.json" \
         "$w/train/womd-s20261008-v1" "$w/launch/formal-s08-v1" \
         /tmp3/thsxw_wf/formal_v3_2/control/formal-s20261008-v1.stop_request.json; do
  if [ -e "$p" ] || [ -L "$p" ]; then echo "EXISTS $p"; else echo "ABSENT $p"; fi
done
sha256sum "$w/receipts/root_record/SEGMENT_INDICES_v1.json" "$w/receipts/root_record/ROOT_RECORD_WOMD_LZF_v2.json" "$w/logs/p10/p10_sample_identity_manifest.jsonl"
compgen -G "$w/train/womd-s20261006-v1/runs/*/run_end_record.json" || echo "S06_RUN_END_RECORD_ABSENT"
tail -n 1 "$w/train/womd-s20261006-v1/RUN_LINEAGE.jsonl" | cut -c1-400
date -Is
