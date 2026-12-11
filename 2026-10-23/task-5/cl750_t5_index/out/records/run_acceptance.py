"""Execute the five precommitted checks in order. Refuse to overwrite first-run evidence."""
import datetime as dt
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys

RECORDS=Path(__file__).resolve().parent
OUT=RECORDS.parent
TZ=dt.timezone(dt.timedelta(hours=8))
plan_sha="aebdf04cab55f19b54f2cc5bef5060a8c78c46fcb1c869545a7304659e2a3fd2"
sha_ps="088dce9a7aa595acbf6ce1158d1ffbdb2736a61390d70f29c1be415a9cbbb7ad"
sha_py="8855a485417267390a20d498a7dcd51094d8154b3bc8c25a93b1994bfcbae214"

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    assert digest(OUT/"ACCEPTANCE_PLAN.md")==plan_sha
    assert plan_sha in (RECORDS/"PLAN_BEFORE_RUN.txt").read_text(encoding="utf-8-sig")
    assert all(not (RECORDS/(k+".txt")).exists() for k in ("P1","P2","P3","P4","P5"))
    for i in range(1,6):
        key=f"P{i}"
        if i<=2:
            script=RECORDS/"check_windows.ps1"
            required=sha_ps
            args=[shutil.which("pwsh"),"-NoProfile","-NonInteractive","-File",str(script),key]
        else:
            script=RECORDS/"check_index.py"
            required=sha_py
            args=[sys.executable,"-B","-u",str(script),key]
        assert digest(script)==required
        with (RECORDS/(key+".txt")).open("xb") as f:
            pre=f"{key} start={dt.datetime.now(TZ).isoformat()} plan={plan_sha} script={required}\n"
            f.write(pre.encode("utf-8"))
            f.flush()
            result=subprocess.run(args,cwd=OUT,stdout=f,stderr=subprocess.STDOUT)
            stamp=dt.datetime.now(TZ).isoformat()
            f.write(f"end={stamp} exit={result.returncode} script_after={digest(script)}\n".encode("utf-8"))
        print(key,"exit",result.returncode,stamp,flush=True)
        if result.returncode or digest(script)!=required: return 1
    return 0

if __name__=="__main__":
    sys.exit(main())

