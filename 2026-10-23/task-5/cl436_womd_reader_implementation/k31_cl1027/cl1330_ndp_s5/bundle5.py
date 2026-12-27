"""Local source assembly only. Releases, consumption markers and research inputs excluded."""
from pathlib import Path
import hashlib, json, difflib
D=Path(__file__).resolve().parent
T=D.parents[2]
P=D.parent/"cl1330_ndp"
dest=D/"code"
sha=lambda b:hashlib.sha256(b).hexdigest()
def get(p,pin=None):
    b=p.read_bytes()
    if pin and sha(b)!=pin:raise ValueError(str(p))
    return b
def assemble():
    inputs=get(P/"FILES.sha256","9c72428466a0ad7902849aaeeab681f5c541e6428a23fe46b18922ea9dc7dd02")
    data={}
    for line in inputs.decode().splitlines():
        h,k=line.split("  ")
        if k!="parent30.diff":data[k]=get(P/k,h)
    rel="cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md"
    data["tree/"+rel]=get(T/rel,"3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b")
    data["independent.py"]=get(T/"cl1303_keyan10_mainlines/womd/independent.py","bd861b52f2688d01e3a152749c9c51a2fbd74a1107e90b9ebe6e5e7e92e31021")
    data["s5_source_pins.json"]=get(T/"cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_ndp_origin/s5_source_pins.json","3434af1b7fb0572edf21a7d8cb5d95fbe7ad44f2c9559b52953ee400e2325e36")
    for k in ("host5.py","source5.py","s5_timing.py"):data[k]=get(D/k)
    manifest={k:sha(b) for k,b in data.items()}
    data["FILES.json"]=(json.dumps(manifest,sort_keys=True,separators=(",",":"))+"\n").encode()
    dest.mkdir(exist_ok=True)
    for k,b in data.items():
        p=dest/k
        p.parent.mkdir(parents=True,exist_ok=True)
        if not p.is_file() or p.read_bytes()!=b:p.write_bytes(b)
    orig=get(D/"s5_adapter.py","d734646ce605329b689bb598e2eedde6e835b8aea85d824c8f0707077425f6a4")
    (D/"timing.diff").write_bytes(b"".join(difflib.diff_bytes(difflib.unified_diff,orig.splitlines(True),data["s5_timing.py"].splitlines(True),b"s5_adapter.py",b"s5_timing.py")))
    print(len(manifest),sha(data["FILES.json"]))
if __name__=="__main__":assemble()
