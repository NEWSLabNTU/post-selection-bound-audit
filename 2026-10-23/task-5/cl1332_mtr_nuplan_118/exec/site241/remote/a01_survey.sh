nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
date -Is; hostname; uptime; free -g | head -3
df -h --output=target,size,avail,pcent /home/thsxw /mnt/evo /tmp /dev/shm 2>&1
mount | grep -i "labdrive" | cut -c1-200
L=/home/thsxw/labdrive_home/mtr_formal/nuplan
timeout 20 ls -l $L/ledgers_4090_20261212 2>&1 | head -20
for k in formal_s06 certificate_s06 formal_s07 certificate_s07; do timeout 20 ls $L/ledgers_4090_20261212/prod_$k 2>&1 | head -12 | tr '\n' ' '; echo; done
echo "== my scoring folder"; ls -l /home/thsxw/cl829_mtr_scoring | head -60
echo "== who uses which core now (thsxw processes over 5 % CPU)"
ps -u thsxw -o pid,psr,pcpu,rss,etime,args --sort=-pcpu | awk 'NR==1 || $3>5' | cut -c1-190 | head -40
echo "== affinity of those"
for p in $(ps -u thsxw -o pid,pcpu --no-headers | awk '$2>5{print $1}' | head -40); do taskset -pc $p 2>/dev/null; done | sed 's/.*pid //' | sort -k5 | head -40
echo "== load per core (1 s)"; mpstat -P ALL 1 1 2>/dev/null | grep Average | awk '{print $2, 100-$NF}' | tr '\n' ';'
echo; echo "== other users over 20 % CPU"; ps -eo user,psr,pcpu,comm --sort=-pcpu | awk '$1!="thsxw" && $3>20' | head
echo SURVEY_END
