from pathlib import Path
from hashlib import sha256
ROOT=Path(__file__).resolve().parents[2]
pairs=[["cl_mainline_coord_resume_20261226/takeover/REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md","048de991e8d033d5e460228bf35fa06b0622c6e71bd6592665260592452277b0","cl_mainline_coord_resume_20261226/takeover/CLAIMS_REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.txt","3b23e850b783b006c5d2518db0e2affba70eab80983f7eb0b392f1b4b5ede1ad"],["cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.md","de2e90067bf43dc0d5e2a98608e608c39c4ec37ec8ec8c61d1986f57e4b4db40","cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.txt","f92252043ee8ea44327ec746746bf78574607361ad35ad23cbb83619ce826184"],["cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN_DEV_START_PC_20261226.md","e47dc1730af4ae33fa6e06b2d0e0e48ce5e889dee47dc87c2808909fdfdd6cd2","cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_NUPLAN_DEV_START_PC_20261226.txt","1534850cb3af4445b549c6ed2325cfa55dc78bd28e4433e10b445a2a7e494b16"]]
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
    for index in (0,1,2):
        print('Document:',pairs[index][0])
        for num,line in enumerate(docs[index],1):
            print(num,line)
