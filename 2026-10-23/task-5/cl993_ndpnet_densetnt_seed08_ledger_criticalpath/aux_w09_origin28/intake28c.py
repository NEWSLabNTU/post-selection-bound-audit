"""W09/W12 current order. No other line's inputs or code."""
from pathlib import Path
from hashlib import sha256
import stat
home=Path.cwd()
desk=home/'cl_mainline_coord_resume_20261226/takeover'
old=home/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_w10_index28'

def eq(label,obs,want):
    print(label,"observed=",obs,"expected=",want,flush=True)
    if obs!=want: raise SystemExit(2)

def read(f,want):
    st=f.lstat()
    eq(f.name+" ordinary",stat.S_ISREG(st.st_mode) and f.resolve(strict=True)==f and not (getattr(st,'st_file_attributes',0)&1024),True)
    raw=f.read_bytes()
    eq(f.name,sha256(raw).hexdigest(),want)
    return raw.decode('utf-8-sig')

def pair(root,name,pin,side):
    rec=read(root/("CLAIMS_"+name+".txt"),side).splitlines()
    eq(name+" verdict",rec[-1],"RESULT: PASS")
    eq(name+" filled",rec[1],"draft sha256 after fill: "+pin)
    read(root/(name+".md"),pin)

pair(desk,'AUX_PC_RECEIPT_AND_SOURCE_NEXT_28C','2173305f373f695e0f54a9685136ed38abace126abee1765c4664a7a9e3d861e','19c31ecf9b932a93f9d22aa526828b3e520fab196d71b10a20b14f890e1ba7d6')
pair(old,'W10_HANDOFF_28','c5b3641bcb096c763980a2331135c103f27334ebb718f85b4e45d1bfc87fc0d7','19ad718a5e71c53c109493967ddb05d74dba0a77c7411365ea1b763bd2cdde28')
pair(desk,'ORDER_AUX_FOUR_PC_EVIDENCE_20261228','1faa591273408be8edea34f5d06c1b822bf857abbd240630c1446e178c047bba','511d4a1248c53c7bccba2e2f62b7d679d864163fa5be6b87f6c902bb6eb60f5c')
read(home/'cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md','32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd')
print("W09/W12 intake: seven administrative documents matched.")
