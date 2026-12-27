from pathlib import Path
from hashlib import sha256
ROOT=Path(__file__).resolve().parents[2]
pairs=[["cl_mainline_threeway_20261226/NOTE_TO_COORDINATOR_PRESPEC_AGREED_AND_STATIONARY_ADDS_20261226.md","e1f830ebff702ae8708097b10e9b4b8b418e616107bd2215b3920bb439d4fc12","cl_mainline_threeway_20261226/CLAIMS_NOTE_TO_COORDINATOR_PRESPEC_AGREED_AND_STATIONARY_ADDS_20261226.txt","69ff4f28d68d763df4976bd0942dc4bbf657c9944dc262152a82e31fbc144cfd"],["cl_mainline_threeway_20261226/PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md","ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62","cl_mainline_threeway_20261226/CLAIMS_PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_2.txt","3ac1eaba2901637bf9ea82abad7821328b66b5107d6fe22c34e3bf70a55f9b4a"]]
owner=["cl_mainline_owner_20261226/OWNER_AGREE_PRESPEC_MTR_STATIONARY_1458_20261226.txt","eef134c9a58f035621ac4b138d670698d5036ac9acab4178a6f41af927d707f5"]
def expect(name,actual,expected):
    print(name, 'observed',actual,'expected',expected,flush=True)
    if actual!=expected:raise SystemExit(2)
def read(f,h):
    f=ROOT/f
    data=f.read_bytes()
    expect(f.name,sha256(data).hexdigest(),h)
    return data.decode('utf-8-sig').splitlines()
def audit():
    expect('workspace',str(ROOT),r'D:\Codex\2026-10-23\task-5')
    docs=[]
    for name,h,receipt,sig in pairs:
        r=read(receipt,sig)
        expect('last',r[-1].strip(),'RESULT: PASS')
        expect('after fill',[ln.split(': ')[-1] for ln in r if ln.startswith('draft sha256 after fill:')],[h])
        docs.append(read(name,h))
    docs.append(read(*owner))
    return docs
if __name__=='__main__':
    docs=audit()
    for index in (2,0,1):
        print('Document:',(pairs+[owner])[index][0])
        for num,line in enumerate(docs[index],1):
            print(num,line)
