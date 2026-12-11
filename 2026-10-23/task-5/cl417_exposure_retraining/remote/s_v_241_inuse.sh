date -Iseconds
df -B1 /mnt/evo | tail -1
E=/mnt/evo/thsxw/womd_train
for d in $E/*; do echo "$(du -sxb "$d" | cut -f1) $(find "$d" -type f | wc -l) $(find "$d" -type f -printf '%T@\n' | sort -n | tail -1 | cut -d. -f1 | xargs -I{} date -d @{} '+%F %T') $d"; done
echo "=== open fds under womd_train (all thsxw processes)"
for p in $(pgrep -u thsxw); do for f in /proc/$p/fd/*; do t=$(readlink "$f" 2>/dev/null); case "$t" in $E*) echo "$p $t";; esac; done; done | sort | uniq -c | head
echo "=== bwrap binds mentioning womd_train"
for p in $(pgrep -u thsxw bwrap); do tr '\0' '\n' < /proc/$p/cmdline | grep -n womd_train; done | head
echo "=== CL dirs present"
ls -d /home/thsxw/cl131/cl4* /home/thsxw/cl131/cl3* /home/thsxw/cl131/cl286* /home/thsxw/*cl436* /home/thsxw/cl131/*436* 2>/dev/null
echo "=== path strings '/mnt/evo/thsxw/womd_train' in CL308/CL436/CL286/CL417 code, configs, ctl (not data)"
for d in /home/thsxw/cl131/cl308_womd_noise_w1/code /home/thsxw/cl131/cl308_womd_noise_w1/ctl /home/thsxw/cl131/cl286_noise_controls_execution /home/thsxw/cl131/cl286_noise_controls_data /home/thsxw/cl131/cl286_rehearsal241_01 /home/thsxw/cl417_exposure/ctl $(ls -d /home/thsxw/cl131/*436* /home/thsxw/*436* 2>/dev/null); do [ -d "$d" ] || continue; echo "-- $d: $(grep -rlE '/mnt/evo/thsxw/womd_train' "$d" --include='*.py' --include='*.sh' --include='*.json' --include='*.txt' --include='*.yaml' 2>/dev/null | wc -l) files"; grep -rhoE '/mnt/evo/thsxw/womd_train[A-Za-z0-9_./-]*' "$d" --include='*.py' --include='*.sh' --include='*.json' --include='*.txt' --include='*.yaml' 2>/dev/null | sort | uniq -c | head -5; done
echo "=== running thsxw python command lines (short)"
ps -u thsxw -o pid,etime,cmd | grep -E 'python' | grep -v grep | cut -c1-170 | head -20
