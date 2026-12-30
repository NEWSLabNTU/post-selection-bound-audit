"""29N Dense. Ordinary software and control records only."""
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent
T=D.parents[2]
pins={"XD":["cl_mainline_coord_resume_20261226/takeover/P12_AND_DEV08_EXECUTORS_29N.md","37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6"],"XR":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_AND_DEV08_EXECUTORS_29N.txt","f5695530a2483f527409e063b31ec0ad05aa624f5f742535ee7412f1f0b5adf0"]}
def compare(name,got,want):
    print(name,'observed=',got,'expected=',want,flush=True)
    if got!=want:
        raise ValueError(name)
def content(k):
    return (T/pins[k][0]).read_bytes()
def lines(k):
    return content(k).decode('utf-8-sig').splitlines()

for role in ('XD','XR'):
    compare(role,sha256(content(role)).hexdigest(),pins[role][1])
r=lines('XR')
compare('result',r[-1],'RESULT: PASS')
compare('binding',r[1],'draft sha256 after fill: '+pins['XD'][1])
print('ORDER AND RECEIPT MATCH')
