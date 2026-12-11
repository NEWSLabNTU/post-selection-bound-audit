set -u
# INCIDENT_WSL_HOME_01 repair, step 1 (read-only, run as thsxw, not root): list everything under the three stand-in roots
# with owner, mode, size, mtime and ctime, check for mount points under them, and list /etc/skel for step 3.
echo "WHO $(id)"
echo "WSL_DATE $(date '+%F %T.%N %z') EPOCH $(date +%s)"
for p in /home/thsxw /mnt/renegade /opt/standin; do
    echo "ROOT $p"
    stat -c 'STAT %F %U:%G %a %s mtime=%y ctime=%z %n' "$p" 2>&1
    if mountpoint -q "$p"; then echo "MOUNTPOINT yes $p"; else echo "MOUNTPOINT no $p"; fi
done
echo "MOUNTS_UNDER_BEGIN"
findmnt -rn -o TARGET | grep -E '^(/home/thsxw|/mnt/renegade|/opt/standin)(/|$)' || true
echo "MOUNTS_UNDER_END"
echo "LS_BEGIN"
ls -laR --time-style=full-iso /home/thsxw /mnt/renegade /opt/standin 2>&1
echo "LS_END"
echo "FIND_BEGIN"
find /home/thsxw /mnt/renegade /opt/standin -printf 'F\t%y\t%u:%g\t%m\t%s\t%T@\t%C@\t%p\t%l\n' 2>&1
echo "FIND_END"
echo "PASSWD $(getent passwd thsxw)"
echo "SKEL_BEGIN"
ls -la --time-style=full-iso /etc/skel 2>&1
echo "SKEL_END"
echo "STEP1_DONE"
