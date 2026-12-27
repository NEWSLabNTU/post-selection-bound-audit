from pathlib import Path
from fix_q import W
if __name__=='__main__':
    p=W.parent/'review/BRIEF_20261222_r2.md';s=p.read_text(encoding='utf-8')
    a="| `intake/receive_tail.py` | e9acd8751267cf1f2d80013f8493f583ba72ebad392e90d5ea346f0524c8a7a0 |\n";assert s.count(a)==1
    s=s.replace(a,a+"| `intake/tickets.py` | 8a51d5d3535009ea34fef5da88745fdd64fd8355086a1227614ef9361a459828 |\n")
    a="`tail08/intake/receive_tail.py` checks on the PC what comes back.\n";assert s.count(a)==1
    s=s.replace(a,"`tail08/intake/tickets.py` writes the ticket and the grants from saved streams; `tail08/intake/receive_tail.py` checks on the PC what comes back.\nThe steps for the day are in `tail08/RUNBOOK_20261223.md`.\n")
    p.write_bytes(s.encode());print('ok')
