set -eu
R=/home/thsxw/cl999_ho7b_decision
D="$R/label_join_7b_release_20261209"
date -Iseconds
cd "$R"
for p in private_ho7b_a1/seal_manifest.json private_ho7b_a1/PUBLIC.json private_ho7b_a1/read.trace private_ho7b_v0L_a1/v0L_manifest.json private_ho7b_v0L_a1/v0_L.npz cache/WINDOWS.jsonl; do
  sha256sum "$p"
done
for sid in 20261006 20261007 20261008; do
  sha256sum "inputs/handoffs/s$sid.bin" "ledger_s$sid/HEADER.json" "ledger_s$sid/LEDGER.jsonl"
done
for p in "$D" "$D/private_once" "$D/APPROVAL_RECORD_7B_SIGNED.md"; do
  if [ -e "$p" ]; then printf 'PRESENT %s\n' "$p"; else printf 'ABSENT %s\n' "$p"; fi
done
if [ -f "$D/APPROVAL_RECORD_7B_SIGNED.md" ]; then sha256sum "$D/APPROVAL_RECORD_7B_SIGNED.md"; fi
test -x /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo BINDING_READBACK_DONE
