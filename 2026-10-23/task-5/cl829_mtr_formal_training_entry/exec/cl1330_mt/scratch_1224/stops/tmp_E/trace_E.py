import csv
from pathlib import Path
B = Path(__file__).resolve().parents[3]
want = {'staged_r11.py': None, 'projection39.py': None, 'decision42.py': None, 'endpoint40.py': None, 'profile39.py': None, 'projection_sign/womdr/projection_sign_joint.py': None, 'projection_sign/womdr/endpoints.py': None, 'projection_sign/womdr/common.py': None, 'projection_sign/womdr/projection_sign.py': None}
with open(B / 'first_read_s_donor/records/stops47/STOPS_WITH_TRACE.tsv', encoding='utf-8', newline='') as f:
    for r in csv.DictReader(f, delimiter='\t'):
        if r['file'] in want:
            print(r['file'].rsplit('/', 1)[-1], r['line'], r['kind'], r['ran_in'], r['deciding_line'])
