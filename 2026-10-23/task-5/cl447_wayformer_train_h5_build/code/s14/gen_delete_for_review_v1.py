#!/usr/bin/env python3
"""CL447 supplement 14, close-out: WRITE (never send, never run) the removal scripts for the reviewer to audit.

Discipline v2 rule 11: a removal runs only a script whose SHA the reviewer has audited, after a rehearsal on a substitute.
The substitute proposed is this task's rehearsal directory; it needs its own authorisation, because the dispatch names
only the probe directory.  Identity values are read from the saved listings, none is typed.
argv: <probe listing record> <rehearsal listing record> <probe script out> <rehearsal script out>
"""
import re
import sys

BODY = '''# CL447 supplement 14 close-out: remove exactly one directory of this task.  FOR REVIEW: not sent and not run.
# Needs (1) the reviewer's audit of this file's SHA, (2) the user's confirmation in chat, (3) a transport the reviewer
# approves: ssh_log.py allows removals only under two CL131 paths and refuses this file as it stands.
# Every guard stops before anything is removed.  No wildcard, no variable in the removing line.
set -u -C
nvidia-smi
Q=@PATH@
T=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer
echo "START $(date -Iseconds)"
[ "$(cat $T/real/run/state)" = PASS ] || { echo "STOP acceptance"; exit 3; }
[ "$(readlink -f $Q)" = "$Q" ] && [ -d $Q ] && [ ! -L $Q ] || { echo "STOP path"; exit 3; }
[ "$(stat -c '%U %i %d' $Q)" = "thsxw @INODE@ @DEV@" ] || { echo "STOP identity"; exit 3; }
[ "$(find $Q -xdev ! -user thsxw | wc -l)" = 0 ] || { echo "STOP another owner"; exit 3; }
[ "$(find $Q -xdev -type l | wc -l)" = 0 ] || { echo "STOP symlink"; exit 3; }
[ "$(grep -c @NAME@ /proc/self/mountinfo)" = 0 ] || { echo "STOP mount"; exit 3; }
L=$(find $Q -xdev -printf '%y\\t%s\\t%b\\t%TY-%Tm-%TdT%TH:%TM\\t%p\\n' | LC_ALL=C sort -t "$(printf '\\t')" -k5 | gzip -n | base64 -w0)
[ "$(echo $L | base64 -d | gzip -d | sha256sum | cut -c1-64)" = "@LISTING@" ] || { echo "STOP listing changed"; exit 3; }
for p in /proc/[0-9]*; do
  [ "$(stat -c %U $p 2>/dev/null)" = thsxw ] || continue
  { readlink $p/cwd $p/exe; ls -l $p/fd; cat $p/maps; } 2>/dev/null | grep -q "@NAME@" && { echo "STOP in use $p"; exit 3; }
done
echo "=== BEFORE"
echo "LISTING $L"
du -sB1 $Q
find $Q -xdev -name 0.h5 -print0 | xargs -0 nice -n 19 ionice -c2 -n7 sha256sum
df -B1 /mnt/evo | tail -1
echo "REMOVE $(date -Iseconds)"
rm -rf --one-file-system @PATH@
echo "removal_status=$?"
echo "=== AFTER $(date -Iseconds)"
if [ -e $Q ] || [ -L $Q ]; then echo STILL_PRESENT; else echo ABSENT; fi
ls -ld /mnt/evo/thsxw/cl447_* 2>&1
df -B1 /mnt/evo | tail -1
'''


def make(record, out):
    t = open(record, encoding='utf-8', errors='replace').read()
    m = re.search(r'^target: directory thsxw inode=(\d+) dev=(\d+) (/mnt/evo/thsxw/(cl447_s1[34]\w*))\r?$', t, re.M)
    s = re.search(r'^listing_sha=([0-9a-f]{64})\r?$', t, re.M)
    if not m or not s or m.group(4) not in ('cl447_s13', 'cl447_s14_rehearsal'):
        sys.exit('listing record not as expected: ' + record)
    text = BODY
    for k, v in (('@PATH@', m.group(3)), ('@INODE@', m.group(1)), ('@DEV@', m.group(2)), ('@NAME@', m.group(4)),
                 ('@LISTING@', s.group(1))):
        text = text.replace(k, v)
    with open(out, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('WRITTEN_FOR_REVIEW', out, m.group(3))


make(sys.argv[1], sys.argv[3])
make(sys.argv[2], sys.argv[4])
