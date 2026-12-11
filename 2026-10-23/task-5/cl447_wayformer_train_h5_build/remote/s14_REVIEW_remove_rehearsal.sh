# CL447 supplement 14 close-out: remove exactly one directory of this task.  FOR REVIEW: not sent and not run.
# Needs (1) the reviewer's audit of this file's SHA, (2) the user's confirmation in chat, (3) a transport the reviewer
# approves: ssh_log.py allows removals only under two CL131 paths and refuses this file as it stands.
# Every guard stops before anything is removed.  No wildcard, no variable in the removing line.
set -u -C
nvidia-smi
Q=/mnt/evo/thsxw/cl447_s14_rehearsal
T=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer
echo "START $(date -Iseconds)"
[ "$(cat $T/real/run/state)" = PASS ] || { echo "STOP acceptance"; exit 3; }
[ "$(readlink -f $Q)" = "$Q" ] && [ -d $Q ] && [ ! -L $Q ] || { echo "STOP path"; exit 3; }
[ "$(stat -c '%U %i %d' $Q)" = "thsxw 69234479 66308" ] || { echo "STOP identity"; exit 3; }
[ "$(find $Q -xdev ! -user thsxw | wc -l)" = 0 ] || { echo "STOP another owner"; exit 3; }
[ "$(find $Q -xdev -type l | wc -l)" = 0 ] || { echo "STOP symlink"; exit 3; }
[ "$(grep -c cl447_s14_rehearsal /proc/self/mountinfo)" = 0 ] || { echo "STOP mount"; exit 3; }
L=$(find $Q -xdev -printf '%y\t%s\t%b\t%TY-%Tm-%TdT%TH:%TM\t%p\n' | LC_ALL=C sort -t "$(printf '\t')" -k5 | gzip -n | base64 -w0)
[ "$(echo $L | base64 -d | gzip -d | sha256sum | cut -c1-64)" = "bbe68ad936858d70f99191839cd6b67747274fdb8dfb6891dde983b9872d373a" ] || { echo "STOP listing changed"; exit 3; }
for p in /proc/[0-9]*; do
  [ "$(stat -c %U $p 2>/dev/null)" = thsxw ] || continue
  { readlink $p/cwd $p/exe; ls -l $p/fd; cat $p/maps; } 2>/dev/null | grep -q "cl447_s14_rehearsal" && { echo "STOP in use $p"; exit 3; }
done
echo "=== BEFORE"
echo "LISTING $L"
du -sB1 $Q
find $Q -xdev -name 0.h5 -print0 | xargs -0 nice -n 19 ionice -c2 -n7 sha256sum
df -B1 /mnt/evo | tail -1
echo "REMOVE $(date -Iseconds)"
rm -rf --one-file-system /mnt/evo/thsxw/cl447_s14_rehearsal
echo "removal_status=$?"
echo "=== AFTER $(date -Iseconds)"
if [ -e $Q ] || [ -L $Q ]; then echo STILL_PRESENT; else echo ABSENT; fi
ls -ld /mnt/evo/thsxw/cl447_* 2>&1
df -B1 /mnt/evo | tail -1
