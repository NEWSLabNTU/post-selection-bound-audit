from pathlib import Path
import sys
for f in sys.argv[1:]:
    print(f)
    for n,line in enumerate(Path(f).read_text(encoding='utf-8-sig').splitlines(),1):
        if Path(f).name=='run_e.txt':
            if n in (21,22,23,138,139,140,141):print(n, line)
        elif Path(f).name=='verify_e.py':
            if n in (13,14,15,16,17) or 'WOMD missing panels' in line or 'coarse_no_unknown' in line:print(n,line)
        elif Path(f).name=='check_synthetic_e.py':
            if 'raw mismatch' in line or 'split(\' expected ' in line: print(n,line)
        elif 'raw mismatch' in line: print(n,line)
