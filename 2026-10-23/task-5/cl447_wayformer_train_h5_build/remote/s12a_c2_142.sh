# CL447 supplement 12 item 5: state of the one directory to be removed; read-only
nvidia-smi -L
R=/tmp3/thsxw_wf/cl447_b142
date -Iseconds
stat -c 'target: %F %U inode=%i dev=%d %n' $R
echo "realpath=$(readlink -f $R)"
echo "listing_sha=$(find $R -xdev -printf '%y\t%s\t%b\t%TY-%Tm-%TdT%TH:%TM\t%p\n' | LC_ALL=C sort -t "$(printf '\t')" -k5 | sha256sum | cut -c1-64)"
echo "du=$(du -sB1 $R | cut -f1)"
echo "not_ours=$(find $R -xdev ! -user thsxw | wc -l) symlinks=$(find $R -xdev -type l | wc -l) mounts=$(grep -c cl447_b142 /proc/self/mountinfo)"
echo "=== users of it"
for p in /proc/[0-9]*; do [ "$(stat -c %U $p 2>/dev/null)" = thsxw ] || continue; { readlink $p/cwd $p/exe; ls -l $p/fd; cat $p/maps; } 2>/dev/null | grep -q "cl447_b142" && echo "uses: $p"; done; echo scan_done
echo "=== outside references"
find /tmp3/thsxw_wf /home/thsxw/cl464 /home/thsxw/wf_train -xdev -path $R -prune -o -type l -lname '*cl447_b142*' -print 2>/dev/null; echo links_done
timeout 60 grep -rIl --include='*.py' --include='*.sh' --include='*.json' --include='*.yaml' cl447_b142 /tmp3/thsxw_wf/cl471 /home/thsxw/wf_train/tools 2>/dev/null; echo "text scan rc=$?"
