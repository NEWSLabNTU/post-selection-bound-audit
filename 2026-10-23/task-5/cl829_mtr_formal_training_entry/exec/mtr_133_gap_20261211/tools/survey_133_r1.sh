set -u
# CL1017-07 read-only survey of 133 for the MTR WOMD gap work. No writes, no launches, no signals.
# Does not open any file of the seed-06 certificate run; lists our own processes by command line only.
date -Iseconds
echo == gpus
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader
echo == compute apps
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader | while IFS=, read -r g p m; do
  u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o=own || o=other; echo "$g,$p,$m,$o"; done
echo == own python processes
ps -u thsxw -o pid=,etime=,args= | grep -E 'python' | grep -v grep | cut -c1-220
echo == df
df -B1 --output=target,avail,size /mnt/p5plus /var/tmp /home/thsxw 2>&1
timeout 20 df -B1 --output=target,avail,size /home/thsxw/labdrive_home 2>&1
mountpoint -q /home/thsxw/labdrive_home && echo NAS_MOUNTED || echo NAS_NOT_MOUNTED
echo == nas line root
timeout 30 ls -la --time-style=+%m-%d_%H:%M /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/ 2>&1 | head -40
for s in 20261007 20261008; do echo "== nas $s"; timeout 30 ls -la --time-style=+%m-%d_%H:%M /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/$s/ 2>&1 | grep -E 'epoch=0(3[8-9]|40)|total' ; done
echo == p5plus own top level
ls -la --time-style=+%m-%d_%H:%M /mnt/p5plus/thsxw/ 2>&1 | head -30
echo == tcp
for h in 10.4.42.139 10.4.42.241; do timeout 5 bash -c "</dev/tcp/$h/22" 2>/dev/null && echo "TCP22_OK $h" || echo "TCP22_FAIL $h"; done
echo == python
command -v python3; python3 -V 2>&1
echo CL1017_07_SURVEY_END
