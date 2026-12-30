"""Before any execution of the initial draft, aligned the receipt index to the administrative report (#12), not code #11. All digests retained. Scope: R11, authoritative decisions, prior synthetic records and the administrative receipt."""
import hashlib,sys,datetime,os
import importlib.util
from pathlib import Path
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
print('start', datetime.datetime.now().astimezone().isoformat(),sys.version)
files=[["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r12_THREE_TABLES.md","4b527fccf7bb70af97c72f5841fd137143b4d2daaadd9724878dc60a73992a03"],["cl_mainline_second_use_20261226\\NOTE_TO_COORDINATOR_CARDS_AND_AUXILIARY_20261227.md","a6d50594ede8e7d8341a821b55bf0420d3d4dd116ff2ffa73db2af07d1195bed"],["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_SPLIT_AND_CERTIFY_20261227.md","f32769d5c879aafd1084bf20e4a533f9ab71dc24a55334f8ecaf44c43c24bb8c"],["cl_mainline_private_20261226\\cl_dg_1227\\raw_column_bound_check.py","18ec31e76ad098b7abdba5dd3d5f852a0bc8800a48d2dcbc6e001acdcf337967"],["cl_mainline_private_20261226\\cl_dg_1227\\raw_column_bound_check.txt","15712db0658092633ccbc2d74510d82d7880b0b1e34aa1b3aaf0e2db9878499c"]]
for i,(f,s) in enumerate(files,1):
    p=Path(f)
    if i in (1,2,3):
        matches=[]
        for suf in ['',*['_'+str(j) for j in range(2,14)]]:
            r=p.with_name('CLAIMS_'+p.stem+suf+'.txt')
            if r.is_file():
                lines=r.read_text(encoding='utf-8-sig').splitlines()
                if 'draft sha256 after fill: '+s in lines:matches.append((str(r),lines[-1],digest(r)))
        print(i,'expected matching RESULT: PASS, observed',matches)
        assert any(v=='RESULT: PASS' for _,v,_ in matches)
    print(i,'expected',s,'actual',digest(f),p.name)
    assert digest(f)==s
print('RESULT: PASS')