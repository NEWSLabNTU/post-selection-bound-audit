# CL447 supplement 12 item 5, confirmed by the user in chat 2026-11-22 ("Yes, delete it"):
# remove exactly one directory of this task; every guard stops the script before anything is removed
nvidia-smi
R=/tmp3/thsxw_wf/cl447_b142
echo "START $(date -Iseconds)"
[ "$(readlink -f $R)" = "$R" ] || { echo "STOP realpath"; exit 3; }
[ -d $R ] && [ ! -L $R ] || { echo "STOP not a plain directory"; exit 3; }
[ "$(stat -c '%U %i %d' $R)" = "thsxw 147849236 2080" ] || { echo "STOP identity"; exit 3; }
[ "$(grep -c cl447_b142 /proc/self/mountinfo)" = "0" ] || { echo "STOP mounts"; exit 3; }
L=$(find $R -xdev -printf '%y\t%s\t%b\t%TY-%Tm-%TdT%TH:%TM\t%p\n' | LC_ALL=C sort -t "$(printf '\t')" -k5 | gzip -n | base64 -w0)
[ "$(echo $L | base64 -d | gzip -d | sha256sum | cut -c1-64)" = "7a044d362c33cdf9c3d9aa44480a2f878479a72d62ea6ba8178d5100bae0c394" ] || { echo "STOP listing changed"; exit 3; }
for p in /proc/[0-9]*; do [ "$(stat -c %U $p 2>/dev/null)" = thsxw ] || continue; { readlink $p/cwd $p/exe; ls -l $p/fd; } 2>/dev/null | grep -q "cl447_b142" && { echo "STOP in use $p"; exit 3; }; done
echo "=== BEFORE"
echo "LISTING $L"
du -sB1 $R; du -sh $R; du -B1 --max-depth=1 $R
echo "--- parent"; ls -la /tmp3/thsxw_wf; df -B1 /tmp3 | tail -1
echo "REMOVE $(date -Iseconds)"
timeout 240 rm -rf --one-file-system /tmp3/thsxw_wf/cl447_b142
echo "removal_rc=$?"
echo "=== AFTER $(date -Iseconds)"
if [ -e $R ] || [ -L $R ]; then echo "STILL_PRESENT"; else echo "ABSENT"; fi
ls -ld $R 2>&1
du -sB1 $R 2>&1
echo "--- parent"; ls -la /tmp3/thsxw_wf; df -B1 /tmp3 | tail -1
