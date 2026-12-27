set -u
# Read-only on 133 (2026-12-12): can 133, which can write the NAS, read the seed-07 noise segments of 139 over ssh as
# this account, and how fast. Batch mode only (no password prompt), one connection, no known_hosts change. No writes.
echo "NOW $(date -Iseconds) $(hostname)"
ls -l ~/.ssh 2>/dev/null | awk '{print $1,$5,$9}'
timeout 25 ssh -o BatchMode=yes -o ConnectTimeout=10 -o UserKnownHostsFile=/dev/null -o StrictHostKeyChecking=no -o LogLevel=ERROR thsxw@10.4.42.139 \
  'hostname; du -sb /var/tmp/thsxw_mtr_womd07_139_noise_20261212/noise/seg_* | head' 2>&1 | cut -c1-200; echo "SSH_133_TO_139_RC ${PIPESTATUS[0]}"
for c in rsync python3 tar nc; do printf '%s %s\n' "$c" "$(command -v $c || echo none)"; done
ls -la /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_noise_0p1m_20261212/segments | cut -c1-140
df -B1 --output=target,avail /home/thsxw/labdrive_home 2>&1 | tail -n 1
echo PROBE_END
