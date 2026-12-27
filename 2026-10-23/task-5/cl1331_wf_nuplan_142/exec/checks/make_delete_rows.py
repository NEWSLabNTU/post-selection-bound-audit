"""PC. Builds the per-row script for rows 1-27 from the delivered list. usage: make_delete_rows.py dry | real
dry has no delete command at all. Each row: mount, real path, folder type, file count and bytes must equal the list, then one folder goes.
The first mismatch or non-zero code ends the script. No wildcard anywhere."""
import hashlib, re, sys
from pathlib import Path
E = Path(__file__).resolve().parent.parent
raw = (E / 'DELETION_LIST_WF_NUPLAN_142_20261226.md').read_bytes()
assert hashlib.sha256(raw).hexdigest() == '48f1b521452428a9bbf82bc86f334a9c21d583dd2ecd97289ef840b0321836dc'
rows = {int(a): p for a, p in re.findall(r'(?m)^\|(\d+)\|Lab Drive\|`([^`]+)`\|', raw.decode())}
assert sorted(rows) == list(range(1, 28)) and all(re.fullmatch(r'/home/thsxw/labdrive_home/CL1331_WF_[A-Za-z0-9_-]+', p) for p in rows.values())
want = {}
for n in ('dl142.txt', 'dl142_drive.txt'):
    for p, a, b in re.findall(r'(?m)^DIR (\S+) (\d+) files (\d+) bytes', (E / 'records/dellist' / n).read_bytes().decode()):
        want[p] = (a, b)
real = sys.argv[1] == 'real'
act = 'rm -r -- "$p"; rc=$?' if real else 'rc=dry'
gone = '[ "$rc" = 0 ] && [ ! -e "$p" ]' if real else 'true'
head = '''[ "$(hostname)" = arm-a100 ] || { echo WRONG HOST; exit 2; }
one() {
  n=$1; p=$2; want="$3 $4"
  m=$(findmnt -no SOURCE,FSTYPE /home/thsxw/labdrive_home | tr -s ' ')
  [ "$m" = "thsxw@140.112.28.100:/home fuse.sshfs" ] || { echo "ROW $n STOP mount $m"; exit 2; }
  [ -d "$p" ] && [ ! -L "$p" ] && [ "$(realpath "$p")" = "$p" ] || { echo "ROW $n STOP path"; exit 2; }
  got=$(find "$p" -type f -printf '%%s\\n' | awk '{s+=$1;n++} END{printf "%%d %%.0f",n,s}')
  [ "$got" = "$want" ] || { echo "ROW $n STOP count $got listed $want"; exit 2; }
  %s
  %s || { echo "ROW $n STOP rc=$rc"; exit 2; }
  echo "ROW $n %s rc=$rc files,bytes=$got $(date '+%%F %%T') $p"
}
''' % (act, gone, 'DELETED' if real else 'WOULD DELETE')
out = E / 'site' / ('delete_rows_1_27.%s.sh' % sys.argv[1])
out.write_bytes((head + ''.join('one %d %s %s %s\n' % ((n, rows[n]) + want[rows[n]]) for n in sorted(rows)) + 'echo ALL ROWS DONE\n').encode())
print(out.name, hashlib.sha256(out.read_bytes()).hexdigest())
