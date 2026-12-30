"""W10 administrative intake. No execution of any prior submission."""
from pathlib import Path
from hashlib import sha256
import stat

pc=Path.cwd()
t=pc/'cl_mainline_coord_resume_20261226/takeover'
a=pc/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_ad2_pc28'

def verify(label,observed,expected):
    print(label, "observed=",observed,"expected=",expected,flush=True)
    if observed != expected:
        raise SystemExit(2)

def read(p,h):
    st=p.lstat()
    verify(p.name+' plain',stat.S_ISREG(st.st_mode) and p.resolve(strict=True)==p and not (getattr(st,'st_file_attributes',0)&1024),True)
    data=p.read_bytes()
    verify(p.name,sha256(data).hexdigest(),h)
    return data.decode('utf-8-sig')

def pair(root,stem,doc,receipt):
    lines=read(root/('CLAIMS_'+stem+'.txt'),receipt).splitlines()
    verify(stem+" last",lines[-1],"RESULT: PASS")
    verify(stem+" bound",lines[1],"draft sha256 after fill: "+doc)
    read(root/(stem+'.md'),doc)

pair(t,"AUX_W05_W10_NEXT_PC_28","2c52e9d9a30e89fe38466d992c237f5b2a5d2411876b7a057f3e11a709510a94","d670527f4b529c6d3843638579bed73502bbbb9229974ed48ad6898ca3243595")
pair(a,"AD2_CLOSURE_28B","24bc464d1b84fc3ef065edb3dccb60c959f1e700d1668b8a7f542bed19fea64f","a036f4a1713a043119ee88eed816f4d2334cdcf477555dc50fa8b9719f0543b1")
pair(t,"DISPATCH_AUX_ENGINEERING_WOMD_28A","c09b653e3807dc70ae1e3cbdb84c9c90b8141bbf6fd7f82d559d819efde472e4","53e929b323500cb2eb1a9582db95bcf45ad298e3b788e2136b6c1caa579932ad")
author=read(t/"OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c")
job=read(t/"records/owner_aux_matrix28.json","1acd744353c8153b761c1d742d4c60ca760dd8a7aefe7d8d1eebcbcd894df76b")
verify('coordinator','01a2b0bf-f980-7873-aa98-d3d18493af92' in author,True)
verify('request','01a2ba70-318a-73c0-ba7f-b333b81d6c13' in job,True)
print("W10 intake complete. Eight named administrative items.")
