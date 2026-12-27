"""watch118_02.py = watch118.py, with one extra block in the FIRST read only (CL1092 section 5): space used by each folder of this account on 118.
The extra block is read-only (du, nice 19, at most 150 s); every later read is byte for byte the old one."""
from pathlib import Path
H = Path(__file__).resolve().parent; s = (H / 'watch118.py').read_bytes().decode().replace('\r\n', '\n')
EXTRA = '''
EXTRA = b\'\'\'echo "DF $(df -B1 --output=source,size,used,avail,target / /home/thsxw | tail -n +2 | tr '\\\\n' ';')"
timeout 150 nice -n 19 du -x -B1 -d1 /home/thsxw 2>/dev/null | sort -rn | sed "s/^/DU /"; echo "DU_RC ${PIPESTATUS[0]} $(date -Is)"
\'\'\'
'''
for a, b in (("'''\nevery, name,", "'''" + EXTRA + "every, name,"), ("seen, bad = set(), 0", "seen, bad, first = set(), 0, True"),
             ("input=REMOTE, capture_output=True, timeout=90)", "input=REMOTE + (EXTRA if first else b''), capture_output=True, timeout=240 if first else 90)"), ("    bad = 0; new =", "    bad, first = 0, False; new =")):
    assert s.count(a) == 1, a; s = s.replace(a, b)
(H / 'watch118_02.py').open('xb').write(s.encode())
