# CL447 read-only: systemd-oomd status and records
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
ps -eo pid,args | grep "[s]ystemd-oomd"
oomctl 2>&1 | head -40
journalctl -u systemd-oomd --since "2026-11-21 00:00" --no-pager 2>&1 | tail -25 | cut -c1-260
cat /etc/systemd/oomd.conf 2>/dev/null | grep -v "^#" | grep .
