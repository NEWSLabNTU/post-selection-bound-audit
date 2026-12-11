# CL447 supplement 14, close-out: the rehearsal directory listed and its 0.h5 hashed BEFORE any removal; read-only
set -u
nvidia-smi
Q=/mnt/evo/thsxw/cl447_s14_rehearsal
T=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer
echo "START $(date -Iseconds)"
echo "acceptance_state=$(cat $T/real/run/state 2>/dev/null)"
stat -c 'target: %F %U inode=%i dev=%d %n' $Q
echo "realpath=$(readlink -f $Q)"
du -sB1 $Q
du -B1 --max-depth=2 $Q
echo "not_ours=$(find $Q -xdev ! -user thsxw | wc -l) symlinks=$(find $Q -xdev -type l | wc -l) multilinked=$(find $Q -xdev -type f -links +1 | wc -l) mounts=$(grep -c cl447_s14_rehearsal /proc/self/mountinfo)"
L=$(find $Q -xdev -printf '%y\t%s\t%b\t%TY-%Tm-%TdT%TH:%TM\t%p\n' | LC_ALL=C sort -t "$(printf '\t')" -k5 | gzip -n | base64 -w0)
echo "listing_sha=$(echo $L | base64 -d | gzip -d | sha256sum | cut -c1-64)"
echo "=== users of it (our account)"
for p in /proc/[0-9]*; do [ "$(stat -c %U $p 2>/dev/null)" = thsxw ] || continue; { readlink $p/cwd $p/exe; ls -l $p/fd; cat $p/maps; } 2>/dev/null | grep -q "cl447_s14_rehearsal" && echo "uses: $p"; done
echo scan_done
echo "=== real build configs naming it"
grep -l cl447_s14_rehearsal $T/real/*.json $T/selfcheck/*.json
echo "grep rc=$? (1 = none)"
echo "=== every 0.h5 in it"
find $Q -xdev -name 0.h5 -print0 | xargs -0 nice -n 19 ionice -c2 -n7 sha256sum
echo "=== parent (names of this task only)"
ls -ld /mnt/evo/thsxw/cl447_*
df -B1 /mnt/evo | tail -1
echo "END $(date -Iseconds)"
echo "LISTING $L"
