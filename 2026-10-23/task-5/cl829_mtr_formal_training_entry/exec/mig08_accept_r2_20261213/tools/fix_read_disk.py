"""Simplify snap() in remote/read_disk08.sh before its first run.  usage: python -B fix_read_disk.py"""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'remote/read_disk08.sh'
L = p.read_bytes().decode().splitlines()
i, = [k for k, x in enumerate(L) if x.startswith('snap() {')]
j, = [k for k, x in enumerate(L) if x.startswith('P=$(pgrep')]
L[i] = ('snap() { awk \'$3=="sdc"{print "sdc sectors_read",$6,"sectors_written",$10,"busy_ms",$13}\' /proc/diskstats; '
        'for n in cl829-mtr-nuplan-s20261008/MTR_NUPLAN womd-s20261008-v1-application-corrected; do for q in $(pgrep -f $n); do awk \'/^read_bytes/{print $2}\' /proc/$q/io; done '
        '| awk -v n=$n \'{a+=$1}END{print n, "processes", NR, "read_bytes", a}\'; done; }')
del L[j]
p.write_bytes(('\n'.join(L) + '\n').encode())
