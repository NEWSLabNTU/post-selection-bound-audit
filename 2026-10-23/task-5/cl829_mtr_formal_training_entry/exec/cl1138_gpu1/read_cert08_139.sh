# CL1124 M-3, reading only, on 139: the merged certificate of seed 08 (is it there, read back, with which digests), the trigger log, and the state of the noise queue and of the extra check.
P=/var/tmp/thsxw_mtr_womd08_139_20261212/production; C=$P/certificate
ls -l --time-style=+%m-%dT%H:%M:%S $C 2>&1 | grep -v '\.h5$' | head -n 12; echo "FILES $(find $C -type f 2>/dev/null | wc -l) BYTES $(du -sb $C 2>/dev/null | cut -f1)"
for f in HEADER.json LEDGER.jsonl READBACK.json RUN_IDENTITY.json SHA256SUMS.txt; do [ -f $C/$f ] && echo "SHA $f $(sha256sum < $C/$f | cut -d' ' -f1) $(stat -c %s $C/$f)"; done
for f in $(find /var/tmp/thsxw_mtr_womd08_139_20261212 -maxdepth 3 -name 's08.log' 2>/dev/null); do echo "LOG $f"; grep -E 'PASS|FAIL|MERGE|BAD|END' $f | tail -n 15 | cut -c1-300; done
for f in READBACK.json RUN_IDENTITY.json; do [ -f $C/$f ] && { echo "BEGIN $f"; base64 -w 0 $C/$f; echo; }; done
tail -n 3 /mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212/queue.log | cut -c1-260; tail -n 2 /mnt/wd/thsxw/thsxw_mtr_womd08_139_ordercert_20261214/extra_cert32_139_cl1154/extra.log | cut -c1-200
nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader; echo "READ_END $(date -Iseconds)"
