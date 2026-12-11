# CL447 supplement 12: read-only survey of our test directory before the deletion is put to the user
nvidia-smi
R=/tmp3/thsxw_wf/cl447_b142
date -Iseconds; id
echo "=== path"; stat -c '%F %U %a inode=%i dev=%d %n' /tmp3 /tmp3/thsxw_wf $R; readlink -f $R
echo "=== parent"; ls -la /tmp3/thsxw_wf; du -sh /tmp3/thsxw_wf/* 2>/dev/null
echo "=== du"; du -sB1 $R; du -sh $R; du -B1 --max-depth=1 $R; df -B1 /tmp3 | tail -1
echo "=== kinds"; find $R -xdev -printf '%y %u\n' | sort | uniq -c
echo "=== links inside"; find $R -xdev -type l -printf '%p -> %l\n' | head -40
echo "=== multiply linked"; find $R -xdev -type f -links +1 | head -20
echo "=== mounts beneath"; grep -c "cl447_b142" /proc/self/mountinfo
echo "=== processes using it"
for p in /proc/[0-9]*; do [ "$(stat -c %U $p 2>/dev/null)" = thsxw ] || continue; { readlink $p/cwd $p/exe; ls -l $p/fd; cat $p/maps; } 2>/dev/null | grep -q "cl447_b142" && echo "uses: $p $(tr '\0' ' ' < $p/cmdline | cut -c1-160)"; done; echo scan_done
echo "=== links from outside"; find /tmp3/thsxw_wf /home/thsxw/cl464 -xdev -path $R -prune -o -type l -lname '*cl447_b142*' -print 2>/dev/null; echo scan_done
echo "=== small text files outside naming it"; timeout 90 grep -rIl --exclude-dir=cl447_b142 --exclude-dir=venv310 --exclude='*.h5' --exclude='*.zst' --exclude='*.pkl' --exclude='*.jsonl' --exclude='*.ckpt' cl447_b142 /home/thsxw/cl464 2>/dev/null; echo "scan rc=$?"
echo "=== non-scene sizes"; du -sh $R/tools $R/runs $R/mnt_disk1/thsxw/cl447_wayformer_h5/* $R/mnt_disk1/thsxw/cl447_wayformer_h5/h5/*/*
