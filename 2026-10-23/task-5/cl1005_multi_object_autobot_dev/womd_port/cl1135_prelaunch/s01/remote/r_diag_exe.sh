D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s01; EV=$(ls -d $D/reh/formal_launch/2*); p=$(cat $EV/PID)
echo "pid $p"; readlink /proc/$p/exe; echo "readlink rc=$?"; ls -ld /proc/$p/exe /proc/$p/cmdline 2>&1; cat /proc/$p/comm; tr '\0' ' ' < /proc/$p/cmdline; echo
cat $EV/PROCESS.txt; tail -3 $EV/DURING.txt; tail -2 $D/reh/formal/root/run/EVENTS.jsonl | cut -c1-300
df -B1 --output=target,avail /mnt/evo /home; date
