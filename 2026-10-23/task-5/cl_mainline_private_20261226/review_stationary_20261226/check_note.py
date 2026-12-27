from pathlib import Path
from hashlib import sha256
ROOT=Path(__file__).resolve().parents[2]
pairs=[["cl_mainline_coord_resume_20261226/takeover/NOTE_COORD_STATIONARY_BEFORE_06_20261226.md","efaa0a8ba0c70e9f6579976e6a38313e9db6d0daddb8bba1923636a654dc9402","cl_mainline_coord_resume_20261226/takeover/CLAIMS_NOTE_COORD_STATIONARY_BEFORE_06_20261226.txt","da082a650d1c3c2f3a4f3cdb03ca5315bee1b8474bc88996186d80906d78c56e"]]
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
    return docs
if __name__=='__main__':
    docs=audit()
    for index in (0,):
        print('Document:',pairs[index][0])
        for num,line in enumerate(docs[index],1):
            print(num,line)
