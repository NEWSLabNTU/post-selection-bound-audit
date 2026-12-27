nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# Read-only: is the NDPNet 08 main ledger on 243 moving. File names, sizes, times and the tail of text logs only; no database is opened.
S=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
echo "NOW $(date -Is)"
ls -la --time-style=full-iso "$S" | cut -c1-200
find "$S" -maxdepth 3 -type f -mmin -90 -printf '%TY-%Tm-%Td %TH:%TM:%.2TS %s %p\n' | sort | tail -20
for f in $(find "$S" -maxdepth 3 -type f \( -name '*.log' -o -name '*.txt' -o -name 'progress*' \) -size -20M -mmin -1440 | grep -vi label | head -6); do echo "== $f"; tail -n 4 "$f" | cut -c1-320; done
tr '\0' ' ' < /proc/1015678/cmdline | cut -c1-900; echo
for p in 1015678; do echo "open sqlite: $(ls -l /proc/$p/fd 2>/dev/null | grep -oE '/[^ ]*sqlite[^ ]*' | sort -u | tr '\n' ' ')"; done
echo END
