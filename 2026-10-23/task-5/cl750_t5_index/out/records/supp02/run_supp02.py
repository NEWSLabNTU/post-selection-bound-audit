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
PLAN="3a0722e5a2a3d410657327d007a975af7c63c80805f50bc8dd3f97f9428c55e1"
BUILD="7d67b4317aeedba5dc61e19e334832b41e8bab9b846bd406ca810f0a2731427f"
DIGESTS={"check_p1b.ps1":"750ad227a2fa412f022229fa4aa6ea91fbb99d82e53353893205ef553d11be37",
"check_p2_supp02.ps1":"c649ddea20e74597c47e046ca9f2c23db205926321e07d932577159af1f60a11",
"check_p5_supp02.py":"b2127254878b6a99ff381d74a54f6a05edb514bd14e9263e2e30801cf4281baf",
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
    assert sha(OUT/"ACCEPTANCE_PLAN_supp02.md")==PLAN and PLAN in (REC/"PLAN_BEFORE_RUN.txt").read_text(encoding="utf-8-sig")
    invoke("BUILD",OUT/"build_index.py",BUILD,[sys.executable,"-X","utf8","-B","-u","build_index.py"])
    shutil.copyfile(OUT/"RUN_LOG.txt",REC/"RUN_LOG.txt")
    shell=shutil.which("pwsh")
    for test,name in (("P1b","check_p1b.ps1"),("P2","check_p2_supp02.ps1"),("P3","check_index_supp01.py"),("P4","check_index_supp01.py"),("P5","check_p5_supp02.py")):
        path=(REC.parent/'supp01' if test in ('P1b','P3','P4') else REC)/name
        if name.endswith(".ps1"):
            cmd=[shell,"-NoProfile","-NonInteractive","-File",str(path)]
            if test=="P2": cmd.append(test)
        else: cmd=[sys.executable,"-X","utf8","-B","-u",str(path),test]
        invoke(test,path,DIGESTS[name],cmd)
