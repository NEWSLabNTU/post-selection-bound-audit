nvidia-smi -L >/dev/null
q=$(pgrep -u thsxw -f 'walk_02/service/phase142.py s2026100' | tail -n 1)
ps -o pid,stat,etimes,time,rss,wchan:30 -p $q
for i in 1 2 3 4; do grep -E 'rchar|read_bytes|syscr' /proc/$q/io | tr '\n' ' '; for f in $(ls /proc/$q/fd); do l=$(readlink /proc/$q/fd/$f); case $l in /dev/*|pipe*|socket*|anon*) ;; *) echo "fd $f $l";; esac; done | tail -n 3; sleep 4; done
df -h /home/thsxw /tmp3 | cat
findmnt -no SOURCE,FSTYPE -T /home/thsxw/cl464/venv310; findmnt -no SOURCE,FSTYPE -T /home/thsxw/wf_train
uptime; cat /proc/pressure/io
iostat -dx 1 2 2>/dev/null | tail -n 14 | cut -c1-150