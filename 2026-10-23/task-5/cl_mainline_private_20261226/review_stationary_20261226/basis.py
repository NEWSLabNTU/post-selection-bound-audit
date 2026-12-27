from pathlib import Path
from hashlib import sha256
ROOT=Path(__file__).resolve().parents[2]
pairs=[["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_RULING_ACL_ROUTE_SPEED_20261226.md","30a3f3e1527f4b30f1d39a9911660ac062d18593d1c537671b73c09ffdb47414","cl_mainline_threeway_20261226/CLAIMS_JUDGEMENT_CODEX_RULING_ACL_ROUTE_SPEED_20261226.txt","b1e1241ffd78918c89e9582823192532c222e079d16e70a1d4f8c3e140e7a3a8"],["cl1329_keyan11/b2_1226/deliv3/B3_ITEM4B_SPEED_LAYERS_R2_20261226.md","bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470","cl1329_keyan11/b2_1226/deliv3/CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt","ee69e5a650f37a28dbe96cd89880f28521509eadce48f46b5739ac3b07739ea3"]]
libs=[["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/rehearsal/read54.py","7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb"],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/check_records42.py","8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510"],["cl_mainline_private_20261226/records/SPEED_GROUPS_20261226.txt","dd9c2164c48cc68f37354d309540d0de1e7d56602b435669e5cb2b168559346f"]]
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
    for item in libs:docs.append(read(*item))
    return docs
if __name__=='__main__':
    docs=audit()
    for index in (0,1,2,3,4):
        print('Document:',(pairs+libs)[index][0])
        for num,line in enumerate(docs[index],1):
            if index==0 and line.startswith('```claims'):break
            if index==1 and not (72<=num<=78 or 103<=num<=122):continue
            if index==3 and not (70<=num<=105 or any(x in line for x in ('cut','speed','_stat','W2','F0','np.allclose','bootstrap'))):continue
            if index==4 and 'conditional_' not in line:continue
            print(num,line)
