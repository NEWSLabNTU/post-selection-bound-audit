nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /mnt/evo/thsxw/cl1346_pre06_b01
io() { awk '/^rchar/{print $2}' /proc/601878/io; }
a=$(io); sleep 20; b=$(io); echo "$(date +%T) pace $(cat pace), one pass reads $(( (b-a)/20000000 )) MB/s"
echo 40 > pace
sleep 5; a=$(io); sleep 30; b=$(io); echo "$(date +%T) pace $(cat pace), one pass reads $(( (b-a)/30000000 )) MB/s"
uptime
