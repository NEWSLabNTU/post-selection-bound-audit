nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime; free -m | sed -n 2,3p; nproc
S="2099191 2099192 2099193"
for p in $S; do echo "$p state $(awk '{print $3}' /proc/$p/stat) wchan $(cat /proc/$p/wchan)"; done
look() {
  for p in $S; do awk '{print $14+$15}' /proc/$p/stat; done > /dev/shm/cl1341_a
  awk '$3 ~ /^(sd[a-z]|nvme[0-9]n[0-9])$/{print $3,$6,$10,$13}' /proc/diskstats > /dev/shm/cl1341_c
  for p in $(ps -u thsxw -o pid=); do [ -r /proc/$p/io ] && echo "$p $(awk '/^read_bytes/{r=$2}/^write_bytes/{w=$2}END{print r,w}' /proc/$p/io)"; done 2>/dev/null > /dev/shm/cl1341_b
  sleep 10
  for p in $S; do awk '{print $14+$15}' /proc/$p/stat; done | paste -d' ' /dev/shm/cl1341_a - | awk '{s=s" "($2-$1)/10} END{print "S5 processor %" s}'
  awk '$3 ~ /^(sd[a-z]|nvme[0-9]n[0-9])$/{print $3,$6,$10,$13}' /proc/diskstats | paste -d' ' /dev/shm/cl1341_c - | awk '{print $1,"read MB/s",($6-$2)*512/1e7,"write MB/s",($7-$3)*512/1e7,"busy %",($8-$4)/100}'
  while read p r w; do [ -r /proc/$p/io ] && awk -v p=$p -v r=$r -v w=$w '/^read_bytes/{R=$2}/^write_bytes/{W=$2}END{if(R-r+W-w>5e6)print p,"reads MB/s",(R-r)/1e7,"writes MB/s",(W-w)/1e7}' /proc/$p/io; done < /dev/shm/cl1341_b 2>/dev/null
}
look
ps -eo user,pid,pcpu,ni,etimes,comm --sort=-pcpu | head -24
