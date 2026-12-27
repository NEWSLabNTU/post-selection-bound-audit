"""Offline audit of recorded WF development identities and MTR 07 installation. No call to research entry points."""
from pathlib import Path
from hashlib import sha256
import csv
import json
import zipfile
import io

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
t=Path(__file__).resolve().parent.parent
def hs(b):
    return sha256(b).hexdigest()
def read(p,expected):
    data=p.read_bytes()
    assert hs(data)==expected, p
    return data

q=t/"wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/cuda_review"
wf=t/"cl1330_keyan10/wf/approval22"
issued=t/"cl1330_wf241_cuda_issuer"
index=read(issued/"ISSUED_CL1330.tsv","302d7cc582baf6870077938dc077ec60a84c2f2579f52478cc16ae1bd1e1b436")
bound={r["file"]:r["sha256"] for r in csv.DictReader(index.decode().splitlines(),delimiter="\t")}
assert len(bound)==17
desk=json.loads(read(wf/"desk22.json","9b0b270a050f58c2661561e05f91bc2640b0341303feacbe1229fefe4a024b48"))
assert not desk["archive_attested_independently"] and not desk["approval"]
zr=read(q/"WF241_B_REVIEW.zip","c601fb9c5dcf85c6235d70315e2e77e0591afdefa5a7a67711d08792311d361a")
with zipfile.ZipFile(io.BytesIO(zr)) as z:
    manifest=z.read("review/CODE43.projected.sha256")
    code={}
    for line in manifest.decode().splitlines():
        sha,name=line.split("  ")
        assert name not in code
        if name=="cl449/realbind.py":
            assert bound["code/"+name]==sha
            data=read(issued/"code"/name,sha)
        else:
            data=z.read("draft/code/"+name+".review")
        assert hs(data)==sha
        code[name]=data
    assert len(code)==43
    worker=code["cl449/worker.py"]
    assert worker.index(b'seal.read_fd(')<worker.index(b'seal.verify(')<worker.index(b"'handoff': digest")
    seal=code["cl449/seal.py"]
    assert b'if not _same(got[k], arrays[k])' in seal and b"return hashlib.sha256(data).hexdigest()" in seal
    supervisor=code["cl449/supervisor.py"]
    assert supervisor.index(b"out.update(status='SUCCESS'")<supervisor.index(b"_strict_archive(run_root,system,pending)")
    print("43 historical source digests match. Includes bound realbind, reviewed supervisor and launcher.")
systems=desk["systems"]
assert [s["system"] for s in systems]==[20261006,20261007,20261008]
assert len(set(s["handoff"] for s in systems))==3
admin=t/"cl131_post_seed2_tools/phase_b/ssh_log"
def public_frames(tag):
    ix,pin=tag
    loc=admin/(str(ix)+"_10.4.42.241")
    meta=json.loads((loc/"meta.json").read_bytes())
    assert meta["rc"]==0 and meta["n"]==ix and meta["stdout_sha256"]==pin
    src=io.BytesIO(read(loc/"stdout.txt",pin))
    out={}
    while True:
        header=src.readline()
        if header==b"WF241 END\n":
            assert not src.read(1)
            return out
        mark,key,size,digest=header.decode().split()
        assert mark=="WF241" and key not in out and 0<int(size)<=65536
        data=src.read(int(size))
        assert len(data)==int(size) and hs(data)==digest
        out[key]=data
for s in systems:
    cfg=str(s["system"])+".json"
    assert bound[cfg]==s["binding"]
    read(issued/cfg,s["binding"])
    start=public_frames(s["first_log"])
    end=public_frames(s["exit_log"])
    assert hs(start["public"])==s["receipt"] and hs(start["first"])==s["first"]
    assert hs(end["terminal"])==s["terminal"]
    p=json.loads(start["public"])
    r=json.loads(end["terminal"])
    assert p["system"]==s["system"] and p["launch_id"]==r["attempt"]==s["launch_id"]
    assert p["entry_version"]=="cl1025-wf-blindfit-1.0" and p["status"]=="SUCCESS"
    assert p["code_manifest_sha256"]==s["manifest"]==hs(manifest)
    assert p["binding_sha256"]==s["binding"] and p["handoff_sha256"]==s["handoff"]
    assert p["exit_status"]==p["nonfinite_flag"]==r["wait_status"]==r["exit_code"]==0
    assert r["archive_declaration"]=="DECLARED" and s["evidence"]=="ACCOUNTED_DECLARATION_ONLY"
    print("WF",s["system"],s["first_log"][0],s["exit_log"][0],"binding, public success and handoff digest match. Declaration only.")
print("No sealed objects, model outputs, evaluation labels or independent archive attestation accessed.")
d=t/"cl1330_keyan10/mt/nuplan07_case"
x=t/"cl829_mtr_formal_training_entry/exec"
issue="MT07NU118_20261222_A01"
nr=d/("issue_"+issue)
logs=x/"eval_4090_118_20261212/records"
spec=json.loads((nr/"S000.json").read_bytes())
ticket=spec["ticket"]
assert spec["stage"]=="install" and ticket["number"]==issue
assert ticket["case"]=="4f9c5584420ee08bfed1e82c0b19a0e7ffc4dbe3f938a75b9b33198e96b13d95"
assert ticket["grant"]=="4be8622918b785073b5d5c4c6e38ca20a7997949f3b60ad0272d484a0737a3b5"
read(d/"CASE07.pyz",ticket["case"])
read(Path(__file__).parent/"MTR07_DEV_CHECK_A01_r2.md",ticket["grant"])
read(x/"cl1330_nuplan_pc_20261222/a1_rebind_01/ROLES07.sha256",ticket["roles"])
stem="mt07_"+issue+"_S000"
l=read(logs/(stem+".txt"),"21788788c52e72dfe16d23c9c9d31a3c2066de805006519eaf7a262342b9a3f9").decode().splitlines()
assert l[2]=="SCRIPT_SHA256 "+hs((nr/(stem+".sh")).read_bytes())
assert l[-2]=="SSH_EXIT 0"
actual=json.loads(l[4])
assert actual["ticket"]==ticket and actual["phase"]=="installed"
assert actual["stack"]==["3.10.12","2.11.0+cu128","12.8",91900,"2.2.6"]
print("MTR 07 A01",l[-1],"install confirmed only. No job result or scientific acceptance inferred.")
