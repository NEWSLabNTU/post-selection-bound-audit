nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
L=/home/thsxw/cl1341_transfer_code/LIMIT
S="2099191 2099192 2099193"
look() {
  for p in $S; do awk '{print $14+$15}' /proc/$p/stat; done > /dev/shm/cl1341_a
  awk '$3=="sdb"{print $6,$13}' /proc/diskstats > /dev/shm/cl1341_c; sleep 12
  for p in $S; do awk '{print $14+$15}' /proc/$p/stat; done | paste -d' ' /dev/shm/cl1341_a - | awk '{s=s" "($2-$1)/12} END{printf "%s", s}'
  awk '$3=="sdb"{print $6,$13}' /proc/diskstats | paste -d' ' /dev/shm/cl1341_c - | awk '{printf "  sdb MB/s %.0f busy %.0f", ($3-$1)*512/1.2e7,($4-$2)/120}'
  echo "  rustc $(ps -eo comm --no-headers | grep -c rustc)"
}
echo "$(date +%T) limit $(cat $L): S5 processor % $(look)"
echo 2 > $L; sleep 8
echo "$(date +%T) limit $(cat $L): S5 processor % $(look)"
echo 40 > $L; sleep 5
echo "$(date +%T) limit $(cat $L): S5 processor % $(look)"
tail -n 1 /home/thsxw/cl1341_transfer_code/receive_r3.log | cut -c1-500
