import json
from pathlib import Path
from permission_scan_v2 import masked_js,literal_calls
D=Path(__file__).resolve().parent
j=json.loads((D.parents[2]/'cl861_cl286_s4_gate/PERMISSION_RECONSTRUCTED.json').read_bytes())
r=dict(arguments=j['request']['arguments'],masked=masked_js(j['request']['arguments']),parsed=literal_calls(j['request']['arguments']))
with (D/'SCANNER_DIAGNOSIS.json').open('x') as f:json.dump(r,f,indent=2)
print(json.dumps(r,indent=2))
