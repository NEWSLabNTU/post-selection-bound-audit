from pathlib import Path
import json, sys
R=Path(__file__).resolve().parent
print(sys.version)
raw=json.loads((R/'print_once_observation.json').read_bytes())
for k in ('start','end'):
    print(k, repr(raw[k]))
print((R/'print_once_scan.py').read_text(encoding='utf-8').splitlines()[168])
print((R/'print_once_scan.txt').read_text(encoding='utf-8').splitlines()[-3])
