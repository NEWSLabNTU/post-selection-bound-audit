"""29N Dense. Ordinary software and control records only."""
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent
T=D.parents[3]
pins={"KD":["cl_mainline_coord_resume_20261226/takeover/PRIMARY_ORIGIN_AND_SETUP_29N.md","30b139d4419c2861a5fd13bf643df97b6cfa9d068f26e6f551ea1aa8abd222be"],"KR":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_ORIGIN_AND_SETUP_29N.txt","f0aa76257eb8bf753407d312086dabe4c581456c5014986f7032cf4d635e91df"]}
def compare(name,got,want):
    print(name,'observed=',got,'expected=',want,flush=True)
    if got!=want:
        raise ValueError(name)
def content(k):
    return (T/pins[k][0]).read_bytes()
def lines(k):
    return content(k).decode('utf-8-sig').splitlines()

for role in ('KD','KR'):
    compare(role,sha256(content(role)).hexdigest(),pins[role][1])
r=lines('KR')
compare('result',r[-1],'RESULT: PASS')
compare('binding',r[1],'draft sha256 after fill: '+pins['KD'][1])
print('ORDER AND RECEIPT MATCH')
