#!/bin/bash
# Diagnostic for the C86 NO MATCH in the second gate of DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.md:
# prints every line holding MISMATCH, NO MATCH or a failed claim in the three gate receipts involved. Reads only.
cd "$(dirname "$0")/../.."
for f in CLAIMS_DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.txt CLAIMS_DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211_2.txt contract_r3/CLAIMS_DRAFT_CONTRACT_R3_20261211.txt; do
  echo "=== $f sha256 $(sha256sum "$f" | cut -d' ' -f1)"
  echo "lines containing MISMATCH: $(grep -c 'MISMATCH' "$f")"
  grep -n 'MISMATCH' "$f" | cut -c1-200
  echo "lines ending in | NO MATCH: $(grep -c '| NO MATCH$' "$f")"
  grep -n '| NO MATCH$' "$f" | cut -c1-200
  echo "claim failed lines: $(grep -c '^claim C[0-9]* failed$' "$f")"
  grep -n '^claim C[0-9]* failed$\| ERROR ' "$f" | cut -c1-200
  grep -n '^flags:\|^RESULT' "$f"
done
