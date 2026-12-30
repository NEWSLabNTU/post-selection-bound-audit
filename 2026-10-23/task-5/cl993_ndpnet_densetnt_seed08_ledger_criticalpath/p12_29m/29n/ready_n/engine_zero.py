"""29N Dense. Ordinary software and control records only."""
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent
T=D.parents[3]
pins={"FD":["cl_mainline_coord_resume_20261226/takeover/PRIMARY_SIGN_AND_ENGINE_29N.md","201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"],"FR":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt","84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9"]}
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
