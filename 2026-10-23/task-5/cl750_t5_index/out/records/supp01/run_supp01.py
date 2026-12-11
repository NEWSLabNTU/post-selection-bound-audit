"""CL750 supplement run sequence; keep the first evidence at each stage."""
import datetime as dt
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys

REC=Path(__file__).resolve().parent
OUT=REC.parents[1]
TZ=dt.timezone(dt.timedelta(hours=8))
PLAN="ac518cb1f7fe13f00f76b28950b21444f7cdbd9f1214a1ba44bdb4b5d7166347"
BUILD="be10dfd1c7b89e3ee94ce3ed18d0cdd320cd80489873f193e299093c5c183b7a"
DIGESTS={"check_p1b.ps1":"750ad227a2fa412f022229fa4aa6ea91fbb99d82e53353893205ef553d11be37",
"check_windows_supp01.ps1":"f91c5d7456e1c29990cca76cf0c1defe979a361fcd6bb01f03e8910505bb61ab",
"check_index_supp01.py":"d02927f032ef24be338fd2dbe018ad6a437f4739ef13288adabc9ddfcb94e3fb"}

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()

def invoke(label,path,h,cmd):
    if sha(path)!=h: raise ValueError(f"pre-run digest mismatch: {path.name}")
    with (REC/(label+".txt")).open("xb") as f:
        f.write(f"{label} start={dt.datetime.now(TZ).isoformat()} script={h} plan={PLAN}\n".encode());f.flush()
        ret=subprocess.run(cmd,cwd=OUT,stdout=f,stderr=subprocess.STDOUT).returncode
        after=sha(path)
        f.write(f"end={dt.datetime.now(TZ).isoformat()} exit={ret} script_after={after}\n".encode())
    print(label,"exit",ret,flush=True)
    if ret or after!=h: sys.exit(ret or 1)

if __name__=="__main__":
    assert sha(OUT/"ACCEPTANCE_PLAN_supp01.md")==PLAN and PLAN in (REC/"PLAN_BEFORE_RUN.txt").read_text(encoding="utf-8-sig")
    for i in (1,2):
        stage=f"BUILD_{i}"
        invoke(stage,OUT/"build_index.py",BUILD,[sys.executable,"-X","utf8","-B","-u","build_index.py"])
        shutil.copyfile(OUT/"RUN_LOG.txt",REC/f"RUN_LOG_{i}.txt")
    shell=shutil.which("pwsh")
    for test,name in (("P1b","check_p1b.ps1"),("P2","check_windows_supp01.ps1"),("P3","check_index_supp01.py"),("P4","check_index_supp01.py"),("P5","check_index_supp01.py")):
        path=REC/name
        if name.endswith(".ps1"):
            cmd=[shell,"-NoProfile","-NonInteractive","-File",str(path)]
            if test=="P2": cmd.append(test)
        else: cmd=[sys.executable,"-X","utf8","-B","-u",str(path),test]
        invoke(test,path,DIGESTS[name],cmd)

