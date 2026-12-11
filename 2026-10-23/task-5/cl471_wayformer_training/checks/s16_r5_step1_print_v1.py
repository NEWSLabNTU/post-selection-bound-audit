"""CL543 R5 step 1: print the command line, parent and start time of pid 11576 from the saved raw listing, beside what this session recorded.
usage: python s16_r5_step1_print_v1.py LISTING_RECORD
Prints only.  It gives no go-ahead and ends nothing (step 2 waits: the stand-in rehearsal of the ending script differed).
Also counts command lines of the listing that look like they carry a credential, without printing them."""
import datetime
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent.parent
t = (H / sys.argv[1]).read_text(encoding='utf-8', errors='replace').replace('\r', '')
rec = (H / 'records/s08_watcher_winpid.txt').read_text(encoding='utf-8')
hz = int(re.search(r'CLK_TCK=(\d+)', t).group(1))
btime = int(re.search(r'^BTIME (\d+)', t, re.M).group(1))
tz = datetime.timezone(datetime.timedelta(hours=8))
rows = re.findall(r'^PROC msys=(\d+) winpid=(\d*) parent=(\d*) start_ticks=(\d*) cmd=\[(.*)\]$', t, re.M)
by = {r[0]: r for r in rows}
found = [r for r in rows if r[1] == '11576']
print('LISTING %s processes=%d with_winpid_11576=%d' % (re.search(r'^NOW (\S+)', t, re.M).group(1), len(rows), len(found)))
for r in found:
    start = datetime.datetime.fromtimestamp(btime + int(r[3]) / hz, tz).isoformat(timespec='seconds')
    print('command_line [%s]' % r[4])
    print('msys_pid %s winpid %s' % (r[0], r[1]))
    print('parent %s (%s)' % (r[2], ('in the listing: [%s]' % by[r[2]][4]) if r[2] in by else 'not in the listing'))
    print('start %s' % start)
    for c in rows:
        if c[2] == r[0]:
            print('child msys=%s winpid=%s start=%s [%s]' % (c[0], c[1], datetime.datetime.fromtimestamp(btime + int(c[3]) / hz, tz).isoformat(timespec='seconds'), c[4]))
for key in ('STARTED', 'ARGS', 'MSYS_PID', 'WINPID'):
    print('recorded_at_launch %s %s' % (key, re.search(r'^%s (.+?)\s*$' % key, rec, re.M).group(1)))
print('not printed here: working directory')
secretish = re.compile(r'password|passwd|bearer|api[_-]?key|secret|token=|\bsk-[A-Za-z0-9]', re.I)
print('credential_like_command_lines %d (none is printed)' % sum(1 for r in rows if secretish.search(r[4])))
print('STEP1_PRINTED')
