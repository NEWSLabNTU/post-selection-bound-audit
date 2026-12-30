"""29N Dense. Ordinary software and control records only."""
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent
T=D.parents[3]
pins={"FD":["cl_mainline_coord_resume_20261226/takeover/P12_FIT_AND_DEV08_ISSUER_29N.md","2752c656cf4b00577b9e44a2e8f5bfe84d83b6382d2c2fe2c1bc5f8ac4edc853"],"FR":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_FIT_AND_DEV08_ISSUER_29N.txt","4ca85cc50a57406325c9cb1fcb8cefae00995209e5592079f34b4b432d795221"]}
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
