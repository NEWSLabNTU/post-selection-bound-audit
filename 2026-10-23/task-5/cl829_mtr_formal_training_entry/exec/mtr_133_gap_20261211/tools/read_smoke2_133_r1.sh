set -u
# CL1017-10 read-only: the CPU smoke log of driver r2 / space gate / segment verify / NAS copy on 133. No writes.
D=/var/tmp/thsxw_mtr_womd07_133_20261211
date -Iseconds
grep -vE 'UserWarning|IntTensor|warnings.warn' "$D/smoke2/smoke2.log" | cut -c1-900
echo CL1017_10_SMOKE2_READ_END
