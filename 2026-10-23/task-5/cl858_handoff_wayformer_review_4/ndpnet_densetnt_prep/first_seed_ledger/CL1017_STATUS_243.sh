set -eu
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
date -Is
S=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
L="$S/production.log"
if test -f "$L"; then
    grep '^NDP_LEDGER_PROGRESS ' "$L" | tail -1
    if test -f "$S/exit.txt"; then
        cat "$S/exit.txt"
        tail -15 "$L"
        if test -f "$S/ledger_ndpnet_20261008/receipt.json"; then
            sha256sum "$S/ledger_ndpnet_20261008/receipt.json"
        fi
    fi
else
    echo NO_PRODUCTION_LOG
fi
