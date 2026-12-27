"""Offline audit of recorded WF development identities and original administrative handoff records. No call to research entry points."""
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

import sys
from datetime import datetime,timezone,timedelta
out=Path(__file__).resolve().parent
receipt=out/'WF7B_ITEM13_20261222_r2.md'
approval="f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6"
content=read(receipt,approval).decode()
accepted=read(out/'CLAIMS_WF7B_ITEM13_20261222_r2.txt','c93e5fae3033f61d1859d2e8d1e9a2eeedc1b8120e6632a9d4948c9a000e29b7').decode('utf-8-sig')
assert approval in accepted.splitlines()[1] and accepted.splitlines()[-1]=='RESULT: PASS'
signed=json.loads(read(out/'WF7B_BINDING_20261222.json','a4d8fffb0527f1657bbaf685f5d330d04703aab74ad065e0c00f049a4d1f4505'))
quote=read(out/'WF7B_USER_20261222.txt',signed['owner_text_sha256']).decode()
assert signed['source_user_message']=='01a29be8-27f4-70c2-b761-fdc1f4c53536'
assert signed['source_user_message'] in content and signed['signed_at'] in content and signed['owner'] in content
assert all(p in content for p in quote.splitlines() if p)
for filename,pin in signed['documents'].items():
    read(t/filename,pin)
    assert pin in content
index=json.loads((wf/'issue13_r3/INDEX13.json').read_bytes())
assert signed['at_signing']==index['at_signing'] and signed['stage_permit']==signed['truth_join']==False
assert len(index['items'])==len(signed['adopted_items'])==12 and index['first_receipts']==systems
for i,(entry,key) in enumerate(zip(index['items'],signed['adopted_items']),1):
    doc=entry.copy()
    pin=doc.pop('entry_sha256')
    assert key==dict(name=entry['name'],item=i,entry_sha256=pin) and pin in content
    assert json.loads(read(out/'WF7B_RECORD_20261222'/('ITEM%02d.json'%i),pin))==doc
assert b'NOT_INVOKED' in read(t/'cl1330_keyan10/records/wf_original_account06.txt','2f1344e761a3f8535ea4ca6f06a0977aa124766230021915ca32403b9908611f')
previous=None
end_before=0
proofs=[]
desk_hash=hs((wf/'desk22.json').read_bytes())
for s in systems:
    seed=s['system']
    loc=t/'cl1303_custody_local_only/WF241_CL1330/adm02'/s['launch_id']
    parts=public_frames(s['first_log'])|public_frames(s['exit_log'])
    assert set(parts)==set('first public done admin terminal intent child consume room'.split())
    for name,blob in parts.items(): assert blob==(loc/name).read_bytes()
    u={name:json.loads(blob) for name,blob in parts.items()}
    done,admin_rec,first,terminal,child,consume,room,intent=[u[n] for n in 'done admin first terminal child consume room intent'.split()]
    closed=json.loads(read(loc/'closed',s['closed']))
    assert json.loads((loc/'lock').read_bytes())==["SUCCESS_LOCKED",s['launch_id'],s['receipt']]
    assert s['previous']==previous==closed['previous']
    assert closed['status']==s['evidence']=='ACCOUNTED_DECLARATION_ONLY'
    assert first['public_sha']==hs(parts['public'])==s['receipt']
    assert terminal['child_record_sha']==hs(parts['child'])
    assert terminal['archive_declaration']=='DECLARED' and terminal['signal'] is None
    assert terminal['pid']==child['pid'] and terminal['intent_sha']==consume['intent_sha']==child['intent_sha']==hs(parts['intent'])
    for subkey in ('ticket_sha','host','args_sha','script_sha','parent'):
        assert terminal[subkey]==child[subkey]==intent[subkey]
    assert all(z['attempt']==s['launch_id'] for z in (intent,consume,child,terminal,done,admin_rec,first,closed,room))
    assert all(z['seed']==seed for z in (consume,done,admin_rec,first,closed,room))
    assert consume['ticket_sha']==closed['ticket_sha']==terminal['ticket_sha']
    assert consume['parent']==intent['parent'] and intent['state']=='BEFORE_SPAWN' and child['state']=='SPAWNED'
    assert admin_rec['event']=='DEV_READ_RESERVED' and admin_rec['status']=='MATCHED' and admin_rec['binding_sha256']==s['binding']
    assert admin_rec['marker_sha256']==hs(("%s DEV_READ_RESERVED %d %d\n"%(s['binding'],seed,admin_rec['time_ns'])).encode())
    assert done['status']=='PENDING'
    for key in ('first','public','admin','terminal','intent','child','consume'):assert done[key+'_sha']==hs(parts[key])
    for key in ('public','admin','terminal'):assert closed[key+'_sha']==hs(parts[key])
    assert s['receipt_utc']==u['public']['receipt_utc']
    slot=int(datetime.fromisoformat(s['receipt_utc'].replace('Z','+00:00')).timestamp())
    ns=10**9
    assert end_before<=intent['utc_s']*ns<=room['measured_ns']<=consume['consumed_ns']<=admin_rec['time_ns']<=slot*ns<=first['observed_ns']<=done['finished_ns']
    assert child['utc_s']<=admin_rec['time_ns']//ns and slot<=terminal['utc_s']<=done['finished_ns']//ns
    previous,end_before=s['closed'],done['finished_ns']
    fields='system launch_id receipt handoff binding manifest closed first terminal'.split()
    obj={k:s[k] for k in fields}
    obj.update(desk=desk_hash,item13=approval,scope='Wayformer-nuPlan-7b-apply-only',kind=s['evidence'])
    assert len(obj)==13 and 'grant_receipt' not in obj and 'attestation' not in obj
    raw=(json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False)+'\n').encode()
    proofs.append((seed,raw))
    print(seed,"prior link, first success, public, time order, real exit 0 and PC closure agree.",hs(raw))
assert len({hs(d) for _,d in proofs})==3
print("Original non-invocation retained. All three bindings reference the owner record.",approval)
print("Administrative confirmation only. No archive immutability claim, no sealed bytes, no stage ticket, no spend.")
if sys.argv[1:]==['--record']:
    dest=out/'WF7B_FIRST_20261222'
    dest.mkdir(exist_ok=False)
    for seed,body in proofs:
        target=dest/(str(seed)+'.json')
        with target.open('xb') as fp:assert fp.write(body)==len(body)
        assert target.read_bytes()==body
    print("Recorded at",datetime.now(timezone(timedelta(hours=8))).isoformat())
elif sys.argv[1:]==['--verify']:
    for seed,body in proofs:
        assert (out/'WF7B_FIRST_20261222'/(str(seed)+'.json')).read_bytes()==body
    print('Verified existing three documents.')
else: assert not sys.argv[1:]
