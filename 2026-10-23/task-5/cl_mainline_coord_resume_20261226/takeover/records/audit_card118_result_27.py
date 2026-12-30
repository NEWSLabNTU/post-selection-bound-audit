# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"2011":["cl_mainline_coord_resume_20261226\\takeover\\PREP_CARDS_AND_NONLABEL_ID_20261227.md","7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2"],"2012":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_CARDS_AND_NONLABEL_ID_20261227.txt","c89042ac9512b7c9407f5df5a87dfe757e8ae288805c039f14f0f69a96810e22"],"2040":["cl1332_mtr_nuplan_118\\card27_118_pc01\\card27_118.sh","d783fe4ce609c38e5ba4f61a69d2303f192ab885cf392846baed28a92591cdd5"],"2042":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\tools\\run118.py","93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6"],"2043":["cl820_labdrive_loader\\exec\\transport.py","4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3"],"2050":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_CARD27_118_20261227.md","6f068a16c1a2a784c6e0bb759ff2e4cf162bba3b1d5e73de3caac0d65ecf0c0f"],"2051":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_CARD27_118_20261227.txt","ad4a19616683f7bd0968d686f1e645d09c07630c81b72cd574f0895a90138c1b"],"2052":["cl_mainline_coord_resume_20261226\\takeover\\records\\sent_ORDER_CARD27_118_20261227.json","f80764cd0adb60828426dfb31b21bcf67abdba2559d71a7c500e9fdc3c6587b4"],"2053":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\card27_118_01.txt","2df25366476c44dc02cbf63d5ddfad04c0b83431631868a827f5f80769927df6"],"2055":["cl1332_mtr_nuplan_118\\card27_118_pc01\\records\\commit_result118_first_stop.txt","9ce65e81161eb0403643641ca4952d87551ddcc0cb6fe298988f9af16143726a"],"2056":["cl_mainline_coord_resume_20261226\\takeover\\records\\stop118_path27.json","307282170fe7afc6ac6b549c8ab935259bd073c981155afe8c7bbad9aece24e0"],"2057":["cl_mainline_coord_resume_20261226\\takeover\\RESOLVE_CARD27_PC_118_B_20261227.md","130fedd765f103bac8a0175ea0266ddfdc37eec5d3e1180cf8533b80d8b5812a"],"2058":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOLVE_CARD27_PC_118_B_20261227.txt","8ab6dd98afb7dd83c492697e1703bee95acb4706067d2847754c3bf38b3936ec"],"2059":["cl_mainline_coord_resume_20261226\\takeover\\records\\sent_RESOLVE_CARD27_PC_118_B_20261227.json","eaf6d7debad5eca51e5b17097797711cce95f303e2052b87b0881fa167976b95"],"2097":["cl1329_keyan11\\b2_1226\\pc_byte27_1227\\HANDOFF_BYTE27_CARD243_PC_20261227.md","3cc3373972aa4c0aa4cf89003dbb8cb9c13baa0390f6399e202ac912bc13def3"],"2098":["cl1329_keyan11\\b2_1226\\pc_byte27_1227\\CLAIMS_HANDOFF_BYTE27_CARD243_PC_20261227.txt","e733b6c7f3ab1e805a5cf0003731f762c6a5bf107f33b4ee0055effc59f48e13"]}
buf={}
for i,(f,h) in pins.items():
    b=Path(f).read_bytes()
    check(i,sha(b),h)
    buf[int(i)]=b
def lines(k):
    return buf[k].decode('utf-8-sig').strip().splitlines()
def rc(k):
    s=lines(k+1)
    check('receipt:'+str(k),s[1].split()[-1],pins[str(k)][1])
    check('result:'+str(k),s[-2:],['flags: 0','RESULT: PASS'])
def mark(i,l,term):
    check(str(i)+':'+str(l)+' '+term,term in buf[i].decode('utf-8-sig').splitlines()[l-1],True)

for k in (2011,2050,2057,2097):rc(k)
s=lines(2053)
check('script',s[2].split()[-1],sha(buf[2040]))
check('header and end',(s[3],s[11],s[12]),('--- remote output ---','--- end ---','SSH_EXIT 0'))
check("count",len(s),14)
check("times",s[0].split()[-1]<s[13].split()[-1],True)
for i in (0,1):
 row=s[i+5].split(', ')
 check('GPU'+str(i),[int(row[0]),row[1]],[i,'NVIDIA GeForce RTX 4090'])
 print('GPU memory/util',*row[2:])
for i,m in [(8,'/'),(9,'/mnt/renegade')]:
 q=s[i].split()
 check('mount',q[0],m)
 check('free/ifree',len(q)==3 and all(t.isdecimal() for t in q[1:]),True)
 print('GPU host 118 capacity',q)
check('stop hash',lines(2055)[2].split('(')[1].split(')')[0] in buf[2056].decode(),True)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
