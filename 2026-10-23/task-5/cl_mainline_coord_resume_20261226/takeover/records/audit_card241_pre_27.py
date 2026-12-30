# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"1925":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"2002":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_cards_bytes27.json","cf03f1734c296e9f5b86554185a0319675f26ae47e2fd8540b90dcf6bef6614f"],"2011":["cl_mainline_coord_resume_20261226\\takeover\\PREP_CARDS_AND_NONLABEL_ID_20261227.md","7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2"],"2012":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_CARDS_AND_NONLABEL_ID_20261227.txt","c89042ac9512b7c9407f5df5a87dfe757e8ae288805c039f14f0f69a96810e22"],"2019":["cl_mainline_coord_resume_20261226\\takeover\\records\\clarify_products27.json","27628c024633fae33dcfe81649cc2ab516ba0ce49dcc0473e4fc776a06d360ba"],"2070":["cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\card27_pc_20261227\\card27_241.sh","cf348dc798a3ddcc4c5c3c91e70502f4a35b09a172357d4b8e30c0cb86f06741"],"2071":["cl_mainline_coord_resume_20261226\\takeover\\records\\note241_card27.json","e5f46bc97accda8136be21d51de00cf6a0372747432c95d524b836138d41228d"],"2072":["cl1328_wf_origin\\nuplan_service241_import_pc01\\short01\\request_r2.sh","e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"],"2073":["cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\DELIVERY_S07_LATER_CHAIN_COMPLETE_20261214.md","afd8294d5bd70f1f886bf1b2e1fd3cf5650de4f2d6be9db940260ae3215e4a36"],"2074":["cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\DELIVERY_CL1038_MAINLINE_FIRST_REHEARSED_R2_20261212.md","73fb0ab30c216f1d025804b34d926dad26f71957841383b7a23187623ff441cd"],"2075":["cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\DELIVERY_CL1162_EVO_SPACE_AND_S08_TO_HOME_20261214.md","c3aa3d7dfcdce6bd1e97dbe71e9e9aee26300bb3f1b747ffc7468bc361005ac0"],"2076":["cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\code\\handover\\make_p7g_release.py","bd671a830b8a0c3ebff3dd61477b0579d4b5a8619879a8f860ee6c7b43072217"],"2077":["cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\card27_pc_20261227\\card27_241_r2.sh","189f162e1462cb187d67bd4e15552c9daf4b4a8a03b7f002d2916654a181f4f5"],"2078":["cl_mainline_coord_resume_20261226\\takeover\\records\\wf241_history27.json","18741b2cc968cfe47ff09f933d9dd304a878b0d493969aa4e58366f9ec8a06f7"]}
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

rc(2011)
mark(1925,9,'10.4.42.241')
mark(2077,1,'--query-gpu=index,name,memory.used,utilization.gpu')
mark(2077,21,'os.O_PATH | os.O_DIRECTORY | os.O_NOFOLLOW')
mark(2077,34,'follow_symlinks=False')
mark(2077,53,'1000090')
mark(2077,80,"'SEAL.json'")
mark(2077,86,"'WINDOWS.jsonl'")
import ast
body=buf[2077].decode().split("<<'CARD27'\n")[1].split('\nCARD27')[0]
t=ast.parse(body)
values={n.targets[0].id:ast.literal_eval(n.value) for n in t.body if isinstance(n,ast.Assign) and n.targets[0].id in ('BASE','ORDER')}
check('seed_disk_index',values['BASE'],((20261006,'evo',1),(20261007,'evo',0),(20261008,'home',0)))
check('order',values['ORDER'],tuple('zero_gates N1_a0 N1b_a0 N2_a0 N2_a1 N1_a1 N1b_a1 N1_a2 N1b_a2 N1_a3 N1b_a3'.split()))
check('access functions',sorted(set(ast.unparse(n.func) for n in ast.walk(t) if isinstance(n,ast.Call) and ast.unparse(n.func).startswith('os.'))),['os.fstat','os.fstatvfs','os.geteuid','os.getuid','os.open','os.stat'])
check('no file IO or listing', [n for n in ('read(','open(name,os.O_RDONLY','read_text','write(','listdir','scandir','hashlib','glob(') if n in body],[])
check('explicit nofollow',body.count('follow_symlinks=False'),2)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
