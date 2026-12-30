"""29I P06. Local static evidence only. No execution of embedded programs.
Expect: receipt attests disk-only order, PC26 C18 attests d03, d03 06 names
contain the manifest plus its twenty-four members. The non-deploying probe
compares positions only. No archive, administrative log, or database is opened.
"""
from pathlib import Path
from hashlib import sha256
import sys,ast,re
def check(label,actual,expected):
    print(label,'observed',actual,'expected',expected,flush=True)
    if actual!=expected or type(actual)!=type(expected):
        raise SystemExit(1)
def signed(file,pin):
    b=Path(file).read_bytes()
    check('bound '+Path(file).name,sha256(b).hexdigest()==pin,True)
    return b.decode('utf-8-sig').splitlines()
paths=["cl_mainline_coord_resume_20261226/takeover/P06_DISKS_ORDER_29I_r6.md","cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DISKS_ORDER_29I_r6.txt","cl1332_mtr_nuplan_118/exec/WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md","cl1332_mtr_nuplan_118/exec/site241/remote/d03_scoring_r3.sh","cl1332_mtr_nuplan_118/exec/site241/make_deploy_r2.py","cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md","cl1332_mtr_nuplan_118/primary_29a/env_29h/HANDOFF_P06_29H.md","cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_SOFTWARE_29I.sh"]
pins=['ec92bbcb446291b408dd11f1dd1151cb5b95ba450e2f511f4f44ad0341679887',
'a65c301a08e8df7706253ba90bb879826d5902dca980497942cc45e0ca0e33b1',
'bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e',
'3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230',
'bfeb0086f8dbeca7a9a140b90976f000277a23437242ceb7659219506deeed56',
'223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365',
'8391e825fe5ee5c08d04870be3bf5fe4e6dbae7975d8bdfb1a748a4f5c03e01e',
'752c8fe4a3c70596f22cee3f1f38491d500488dac16a9e3c7af9e52e46cc0cfb']
signed(__file__,sys.argv[1])
t=[signed(p,h) for p,h in zip(paths,pins)]
check('filled',t[1][1]=='draft sha256 after fill: '+pins[0],True)
check('pass',t[1][-1],'RESULT: PASS')
check('PC26 C18',t[5][87].split(' | ')[-1]==pins[3],True)
lst=t[3][1695:1720]
check('manifest and 24',len(lst),25)
prefix='bundle_s06/candidate_01/'
check('scoped entries',all(re.fullmatch('[0-9a-f]{64}  '+prefix+'[^ ]+',s) for s in lst),True)
names={s[66+len(prefix):] for s in lst}
check('unique',len(names),25)
check('manifest',lst[2].endswith('/candidate_manifest.json'),True)
soft=ast.parse('\n'.join(t[7][4:-1]))
atoms={n.targets[0].id:ast.literal_eval(n.value) for n in soft.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','') in ('members','bundle','python')}
check('target',atoms['bundle']==t[3][6][3:]+'/'+prefix[:-1],True)
check('interpreter declaration matches shell',t[7][3].split()[1]==atoms['python'],True)
members=set(atoms['members'])
check('candidate list only',len(members),15)
check('all in original',members<names,True)
print('extra names excluding manifest',sorted(names-members-{'candidate_manifest.json'}))
check('position only',t[7][33].strip(),'return "POSITIONS_ONLY"')
check('runtime libraries',t[7][68],'for name in ("numpy", "h5py"):')
check('PC26 24', '24 项' in t[5][31],True)
check('29H limitation','15 件检查未覆盖模板全部 24 件' in t[6][19],True)
check('independent external declarations in scope',sum(bool(re.search(r'\b(?:cl149_gate|cl131|cl131\.common|cl131\.scoring)\b',line)) for line in t[7]),0)
signed(__file__,sys.argv[1])
print('STATIC ONLY')
