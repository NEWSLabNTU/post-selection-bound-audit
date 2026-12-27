set -eu
date -Is
df -B1 --output=target,avail /home/thsxw /mnt/wd/thsxw /var/tmp/thsxw_mtr_womd07_139_20261210 /var/tmp/thsxw_mtr_womd08_139_20261212
for s in /var/tmp/thsxw_mtr_womd07_139_20261210 /var/tmp/thsxw_mtr_womd08_139_20261212;do
 if test -d "$s/production/formal";then
  df -B1 --output=target,avail "$s/production/formal"
  du -sb "$s/production/formal"
 fi
done
