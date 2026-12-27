from pathlib import Path
from hashlib import sha256
ROOT=Path(__file__).resolve().parents[2]
pairs=[["cl_mainline_coord_resume_20261226/takeover/RECEIPT_R5_SUPP02_20261226.md","24a1c6b67fcb6ca5c4c0df6e652d002b568ca89222f04c36f821987e58160ac4","cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_R5_SUPP02_20261226.txt","4a910ae5e1b5e9884a47e44c7e1d43b5064ef63bab80db02312dd13695215383"],["cl1329_keyan11/b2_1226/pc_handover_1226_01/ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP02_GATE_QMIN.md","df46bd1d33c495141389616a965ca10ef4c1828f8e0beb69a8237d2002c518b4","cl1329_keyan11/b2_1226/pc_handover_1226_01/CLAIMS_ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP02_GATE_QMIN.txt","00f0764abc5c32a9c60acc6c6c58344dfdc1561e11f36e184e7660d49f950792"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md","a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6","cl_mainline_second_use_20261226/CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN_2.txt","d04330adc90bca880e7f54945aaa8142c96f31fb3eb85e2264aced729531291b"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e","cl_mainline_second_use_20261226/CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.txt","8db9a3c9abd6028a2d90b7e9de2ed6f5b81afbcc9cb52b41e152c3b3d6705a2c"],["cl1329_keyan11/b2_1226/pc_handover_1226_01/ACCEPTANCE_PLAN_WOMD_R5_20261226.md","aafa7ec94126fe6ad1a51b7ee8d7db04ca481bb5032b3c4b143ea51c058a3436","cl1329_keyan11/b2_1226/pc_handover_1226_01/CLAIMS_ACCEPTANCE_PLAN_WOMD_R5_20261226.txt","796b490f7d4638a6137a7f87b4355bcadfa52befa778fc5d193ba46cfbfc2f97"],["cl1329_keyan11/b2_1226/pc_handover_1226_01/STEP1_WOMD_R5_20261226.md","ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f","cl1329_keyan11/b2_1226/pc_handover_1226_01/CLAIMS_STEP1_WOMD_R5_20261226.txt","783bea99242a19a63297bb0ef17e00c8b006c40123beafb26b8bb33c33a2619b"]]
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
    for index in (0,1):
        print('Document:',pairs[index][0])
        for num,line in enumerate(docs[index],1):
            print(num,line)
