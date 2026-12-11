export LC_ALL=C
date -Is
p=/var/tmp/thsxw_mtr_womd07_139_20261210/production/certificate
printf 'CERT_SHARD_FILE_COUNT '; find "$p/w" -maxdepth 1 -type f -name '*.npz' -printf '1\n' | wc -l
printf 'CERT_SHARD_LAST_MTIME '; find "$p/w" -maxdepth 1 -type f -name '*.npz' -printf '%T@\n' | sort -n | tail -1
test ! -f "$p/READBACK.json" || stat -c 'CERT_READBACK %s %y' "$p/READBACK.json"
date -Is
