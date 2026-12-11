#!/usr/bin/env bash
printf '%s\n' 'BLOCKED: retired executed probe; future remote access requires an explicitly approved, bounded replacement.' >&2
exit 78

set -u

base="/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2_manifest/runs/20261021T205755+0800_44b62882/inputs"

for relative in \
  split_registration_v2/splits/train_development_full_db_extraction_allowlist.csv \
  split_registration_v2/splits/confirmation_recordings.csv \
  split_registration_v2/splits/sealed20_recordings.csv \
  split_registration_v2/splits/development_v2_full_recordings.csv \
  split_registration_v2/splits/train_pool_v2_recordings.csv \
  extraction_spec/EXPECTED_ALLOWLIST_SUMMARY_V1.csv; do
  printf 'CSV_BEGIN %s\n' "$relative"
  head -4 "$base/$relative"
  printf 'CSV_END %s\n' "$relative"
done

printf 'SPLIT_JSON_BEGIN\n'
python3 -m json.tool "$base/split_registration_v2/split_registration_v2.json"
printf 'SPLIT_JSON_END\n'
