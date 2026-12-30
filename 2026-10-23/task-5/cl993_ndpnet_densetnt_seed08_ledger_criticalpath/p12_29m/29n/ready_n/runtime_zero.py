"""29N Dense. Ordinary software and control records only."""
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent
T=D.parents[3]
pins={"FD":["cl_mainline_coord_resume_20261226/takeover/P12_JOINT_RUNTIME_29N.md","d11f0eb5c638e27e96d554e89479dcf817c49edf630da1e8b2fd967041caeda9"],"FR":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_JOINT_RUNTIME_29N.txt","3213cd2605e72ea61c5117f7da9b4bf15c7edffe086a75249c78f29da1d4756c"]}
def compare(name,got,want):
    print(name,'observed=',got,'expected=',want,flush=True)
    if got!=want:
        raise ValueError(name)
def content(k):
    return (T/pins[k][0]).read_bytes()
def lines(k):
    return content(k).decode('utf-8-sig').splitlines()

for role in ('FD','FR'):
    compare(role,sha256(content(role)).hexdigest(),pins[role][1])
r=lines('FR')
compare('result',r[-1],'RESULT: PASS')
compare('binding',r[1],'draft sha256 after fill: '+pins['FD'][1])
print('ORDER AND RECEIPT MATCH')
