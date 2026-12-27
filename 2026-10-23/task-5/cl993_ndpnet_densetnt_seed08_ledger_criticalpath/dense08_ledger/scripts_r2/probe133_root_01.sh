nvidia-smi --query-gpu=index,name,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1017-09 step 0, read-only on 133: disks, mount points, /var/tmp rules, the candidate folder, entry_s08 digests.
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
NEW=/var/tmp/thsxw_dense08_root_20261211
echo "NOW $(date -Is)"
df -B1 / /var/tmp /home /mnt/p5plus
for p in / /var/tmp /home /mnt/p5plus; do echo "MOUNT $p $(findmnt -no TARGET,SOURCE,FSTYPE -T $p)"; done
stat -c 'VARTMP %a %U:%G' /var/tmp
if [ -e "$NEW" ]; then echo "NEW_EXISTS $NEW"; else echo "NEW_ABSENT $NEW"; fi
echo "--- tmpfiles rules naming /var/tmp"
grep -Hn 'var/tmp' /usr/lib/tmpfiles.d/*.conf /etc/tmpfiles.d/*.conf 2>/dev/null
systemctl is-enabled systemd-tmpfiles-clean.timer 2>&1 | sed 's/^/TMPFILES_TIMER /'
echo "--- entry_s08 and the 07 ledger directory size"
sha256sum "$W/entry_s08/predict_ledger_133.py" "$W/entry_s08/run_ledger_133.sh"
ls -la "$W/entry_s08"
du -sb "$W/ledger_densetnt_20261007"
ls -ld "$W/checkpoints/densetnt" "$W/checkpoints/densetnt/"* "$W/runtime"
test -e "$W/ledger_densetnt_20261008" && echo "OLD_OUTPUT_EXISTS" || echo "OLD_OUTPUT_ABSENT"
test -e "$W/runtime/full_densetnt_20261008" && echo "OLD_RUNTIME_EXISTS" || echo "OLD_RUNTIME_ABSENT"
"$W/venv/bin/python" -V
echo "END $(date -Is)"
