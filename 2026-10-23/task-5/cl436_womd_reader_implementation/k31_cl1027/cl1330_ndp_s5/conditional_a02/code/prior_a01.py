"""Administrative-only prerequisite for a02. No launch, watcher, grant or write.
Call prior() before a separately authorized fresh attempt. Keep this file outside a01.
Returns only administrative evidence. Exit=1 alone does not identify the failing gate.
"""
from pathlib import Path
import hashlib, json, os

OLD=Path("/home/thsxw/cl1330_ndp_s5")
ATTEMPT="NDPNet-CL1330-S5-cal.1.P0.0.0-a01"
GRANT="7d13da737f66c07ba9329c6fa4eed830537c7845f73fff2eac023fd1a1170bdb"
FILES="773ede7b55796c45b99527fbe43e0834d2e5a2b865de9abb748dde88cb1babd2"
CORE="a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6"
CALLS={177,233,269,271,304,378,441}  # workers=1 excludes the pool at 263
PID=455606

def require(ok):
    if not ok:
        raise ValueError("no demonstrated a01 RSS-only exit")

def prior(expected_terminal):
    pins={}
    def get(name):
        p=OLD/name
        require(p.resolve(strict=True)==p and p.is_file())
        data=p.read_bytes()
        pins[name]=hashlib.sha256(data).hexdigest()
        return data
    require(get("exit.rc")==b"1\n")
    grant=json.loads(get("grant.json"))
    require(pins["grant.json"]==GRANT and grant["attempt"]==ATTEMPT and grant["manifest_sha256"]==FILES)
    marker=json.loads(get("cal.1.P0.0.0.used"))
    require(pins["cal.1.P0.0.0.used"]=="b573e1decc2409c6759836d718d73d4cb6f757e28be8119a7f13d81798441d32")
    require(marker==dict(at_ns=1797814769677347454,attempt=ATTEMPT,grant=GRANT,pid=PID))
    for pid in (PID,455604):
        require(not os.path.lexists("/proc/"+str(pid)))
    raw=get("timing.jsonl")
    require(pins["timing.jsonl"]==expected_terminal)
    lines=raw.splitlines(keepends=True)
    require(all(v.endswith(b"\n") for v in lines))
    require(hashlib.sha256(b"".join(lines[:4])).hexdigest()=="906f8a9b7b2a09d27c6aa388c8089b625970ec64bbeb21be3249b2bb88fc6767")
    require(hashlib.sha256(b"".join(lines[:6])).hexdigest()=="b8b88c312308843e3f4481f4b6cad2c469e1f5b8f4670408f6debc4e503fa163")
    seq=[json.loads(line) for line in lines]
    stages=[v["stage"] for v in seq]
    require(stages[:5]==["dependencies","preflight","reserved","binding","bound"])
    require(seq[2]["grant"]==GRANT and seq[2]["manifest"]==FILES and seq[2]["unix_ns"]==1797814769791568512)
    require(stages.count("reserved")==stages.count("stopped")==1 and "timing_complete" not in stages)
    end=seq[-1]
    require(end["stage"]=="stopped" and end["exit"]==1 and end["error"]=="ResourceStop")
    require(end["where"]==stages[-2] and end["where"] in ("fit_F0-29","fit_F0-36-weight6"))
    require(end["peak_kib"]>12*1024*1024)
    expected=[("reference",s) for s in (20261006,20261007,20261008)]
    for s in (20261006,20261007,20261008):
        expected.extend((phase,s) for phase in ("seed","fit_F0-29","fit_F0-36-weight6","policies","seed_checked"))
    require([(v["stage"],v["seed"]) for v in seq[5:-1]]==expected[:len(seq)-6])
    frames=end["frames"]
    require(frames[:2]==[["source5.py",106],["s5_timing.py",93]] and len(frames)==6)
    require(frames[-4:-2]==[["s5_timing.py",216],["reader_r2.py",209]])
    require(frames[-2][0]=="cl298_core.py" and frames[-2][1] in CALLS and frames[-1]==["cl298_core.py",65])
    files=json.loads(get("code/FILES.json"))
    require(pins["code/FILES.json"]==FILES)
    rel,=[k for k in files if k.endswith("/cl298/cl298_core.py")]
    require(files[rel]==CORE)
    return dict(attempt=ATTEMPT,old_sha256=pins,caller=frames[-2][1],seed=seq[-2]["seed"],
                phase=end["where"],exit=1,elapsed_s=end["elapsed_s"],cpu_s=end["cpu_s"],peak_kib=end["peak_kib"])
