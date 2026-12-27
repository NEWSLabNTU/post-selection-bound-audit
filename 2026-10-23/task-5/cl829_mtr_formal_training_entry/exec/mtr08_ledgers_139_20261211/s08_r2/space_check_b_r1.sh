# CL1017-17 / supplement CL1017-10: before certificate part B starts on 133, the root partition must keep room for the
# DenseTNT 07 ledger directory (29,016,860,839 B) plus the bytes reserved for part B (55,027,705,840 B = the seed-07
# formal ledger directory on 139, the whole certificate as the upper bound). usage: bash space_check_b_r1.sh DIR NEED_BYTES
# Prints B_SPACE_OK or B_SPACE_LOW with the available and needed bytes; exit 0 or 5. Reads only.
avail=$(df -B1 --output=avail "$1" | tail -n 1 | tr -d ' ')
if [ "$avail" -ge "$2" ]; then echo "B_SPACE_OK avail $avail need $2 $(date -Iseconds)"; exit 0; fi
echo "B_SPACE_LOW avail $avail need $2 $(date -Iseconds)"; exit 5
