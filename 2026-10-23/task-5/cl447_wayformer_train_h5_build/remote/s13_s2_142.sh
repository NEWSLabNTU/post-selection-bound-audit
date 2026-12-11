# CL447 supplement 13A: re-listing after the verified relay; read-only
nvidia-smi
R=/tmp3/thsxw_wf/cl447_b142
date -Iseconds
stat -c '%F %U inode=%i %n' $R
du -sB1 $R; du -sh $R; du -B1 --max-depth=1 $R
cat $R/NOT_FOR_TRAINING.txt
echo "LISTING $(find $R -xdev -printf '%y\t%s\t%b\t%TY-%Tm-%TdT%TH:%TM\t%p\n' | LC_ALL=C sort -t "$(printf '\t')" -k5 | gzip -n | base64 -w0)"
echo "=== processes using it"
for p in /proc/[0-9]*; do [ "$(stat -c %U $p 2>/dev/null)" = thsxw ] || continue; { readlink $p/cwd $p/exe; ls -l $p/fd; cat $p/maps; } 2>/dev/null | grep -q "cl447_b142" && echo "uses: $p"; done; echo scan_done
echo "=== CL471 training processes (args only)"
ps -u "$(id -u)" -o pid,etime,args | grep -i "cl471\|wf_entry\|train" | grep -v grep | cut -c1-200
