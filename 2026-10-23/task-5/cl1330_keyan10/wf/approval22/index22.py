"""Compile or verify only a local list of public evidence. No login or operation authority."""
import sys, importlib.util, datetime, re
from pathlib import Path
A=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("wf22_admin",A/"desk22.py")
d=importlib.util.module_from_spec(spec)
spec.loader.exec_module(d)
T,Q=d.T,d.Q
W=Q/"cl1330"
C=W/"split/pc22/sources"
M=W/"mig142_pc_r1"
K=T/"cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc"
L=T/"cl471_wayformer_training/remote/ssh142_log"
R=T/"cl788_wayformer_ledger_stage_b/records"
MIG=b'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
entries={}
X=Path("D:/Codex/NewsLab RTX5090/数据集/pretraining_readiness_2026-10-21/code")
helpers={X/'synthetic_validation.py':'e4ff41a781f9d3ad0e2ba77015efad08e593f8c965fabfddb2ef39e63332ac6a',
         X/'stat_inference.py':'f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df'}
def add(p,expected=None,role="reference"):
    p=Path(p)
    key=p.relative_to(T).as_posix()
    d.check('..' not in p.parts and p.resolve()==p and key not in entries)
    stamp=p.stat().st_mtime_ns
    b=d.raw(p,expected)
    d.check(p.stat().st_mtime_ns==stamp)
    entries[key]=dict(sha256=d.HASH(b),role=role,bytes=len(b),pc_mtime_ns=stamp)
    return b
def manifest(p,h,n,col,name):
    rows=d.tsv(add(p,h,name))
    d.check(len(rows)==n and len(set(r[col] for r in rows))==n)
    for row in rows:
        f=T/row[col]
        allowed=col=='candidate_on_PC' and f in helpers and helpers[f]==row['sha256'] and f.name==row['relative_to_code']
        d.check('..' not in f.parts and f.resolve()==f and (T in f.parents or allowed))
        d.raw(f,row["sha256"])
    return rows

def build():
    entries.clear()
    snap=d.lock_rows()
    d.check(add(A/'desk22.json','9b0b270a050f58c2661561e05f91bc2640b0341303feacbe1229fefe4a024b48')==d.DUMP(snap))
    for name in ['desk22.py','roster22.py','mapping22.json','archive22.py','check22.py','check_alias.py','REVIEW22.md','index22.py','SCOPE22.md']:
        add(A/name)
    add(Q/'fit241/plan.md','405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e')
    add(T/'cl997_heldout7b_approval_package/LOCK_INDEX_ITEM05_FROM_CLONE.txt',snap['plan_index'])
    add(T/'cl439_heldout_blind_final_fit/out/SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md','032201e7e82d70e27cc6e5dc94ecb1335199d2fc0821520760307448984eb252')
    add(T/'cl972_heldout7b_blindfit_prelaunch/RECEIPTS_7B_ITEMS_05_06_07_12.md','cc4b01500a0047385540ce07d91ba6f561d1d2989f4e3737331ba649574ca467')
    add(T/'cl967_heldout7b_item7_receipt_check/CHECK_CL967_ITEM7_EXPOSURE_RECEIPT_INPUTS.md')
    manifest(W/'split/bindings.tsv',snap['review_index'],48,'t5_relative','historical')
    manifest(W/'wf_k31_day_mt/r2/BINDINGS.tsv','6714c6566573d34ac24f1493daab512d903bb3fd09721080aa880cca16858fc0',36,'t5_relative_path','analysis_synthetic')
    old=manifest(C/'site241/SOURCES.tsv','e3254f837fefc5c80ffc8fd520d9d08efb86feee90d39f6b499cd29575e034bf',50,'candidate_on_PC','superseded')
    new=manifest(C/'site241/close_r2/SOURCES.tsv','a7603159aa9b2188246a8c604c8932f35e9b9dfae6f905d2da1c946e2e956062',50,'candidate_on_PC','candidate241')
    index=lambda a:{r['relative_to_code']:r['sha256'] for r in a}
    a,b=index(old),index(new)
    d.check(len(b)==50 and a.keys()==b.keys() and [k for k in b if a[k]!=b[k]]==['phase.py'])
    for name in ['site241/close_r2/finish.diff','HOST241.md','DELTA241_r3.md','proof01/receipt.json','join01.json','site241/check01.json']:
        add(C/name)
    add(C.parent/'RECEIPT_PC22.md')
    add(K/'WF241_OWN_BASE_CATALOG.json','c5f56c9bc4e241d1d71f334624e3a61cdcb2a13b63b1678bd470c786e90f4fb4','catalog_only')
    add(Q.parent/'cl1012_r1/bound_launch_r4.py','d2798784bc6d3e3ea8eab9e85f2c305824b1ab10ce35df042877b195f780cf66')
    add(T/'cl447_wayformer_train_h5_build/REPORT_CL447_SUPPLEMENT_14.md','63de16690c021c1145abae74b5813a9a5f52334dab81a8ca5943bf1961347a92')
    for name in ['s20261006_formal_first_readback/formal_gpu.json','S07_FORMAL_AVAILABLE_BINDINGS_20261205.json','S08_STATUS_20261205_03_RAW.txt']:
        content=add(R/name,role='device_identity')
        d.check(set(re.findall(rb'MIG-[0-9a-fA-F-]{36}',content))=={MIG})
    add(d.LOG/'10436_10.4.42.241/stdout.txt','d131e556fee52b64d4cbbbc7ae6f4754fe153127ba5a0257b37801a5cf8a6669','host241')
    add(L/'3260_10.2.15.142/stdout.txt','cd1d82ca40144c09cabddaed4fe7ee0f6cb91d5c184aee6ee3ffc061d671c9bd','smi_partial')
    d.check(MIG in add(L/'3261_10.2.15.142/stdout.txt','ca228884a5d0cff9960c01eed47013971265a31493a2e9bc51a0b90925b56f67','cuda_visibility'))
    d.check(MIG in add(M/'joint_lf/forward142.py','e37f483ba6d8101e3b8584fdcba9449e9e1ed4787fce623b6f3f55cf3311ca88','candidate142'))
    add(M/'device_pc_r3.py')
    add(M/'device_pc_r3.txt')
    sheet=add(M/'PORT142_PC.txt','20aad2a71816017728dba699604026b2cc3de31ba35c6a252f0df7ae074c2ba0','description_with_line7_erratum')
    ports={}
    for line in sheet.decode('utf8').splitlines()[4:11]:
        n,h=line.split()
        if n=='split/split.py':
            d.check(h=='7f2121a5217c4adacd0ff6788b01dd2a6c918db0da6f6feaa38a25b0a9552f3')
            h='7f2121a5217c4adacd0ff6788b01dd2a6c918db0da06f6feaa38a25b0a9552f3'
        if n.startswith('split/'): add(W/n,h,'shared' if Path(n).name in b else 'superseded')
        else: d.raw(W/n,h)
        ports[Path(n).name]=h
    d.check(len(ports)==7 and all(ports[k]==b[k] for k in ['forward142.py','receive.py','return_bridge.py','split.py']))
    for row in ['attach142.py 7faead7c1ee838394f67381e432df84890876c876c39bc14d44964ab24908549',
                'endpoint142.py 9de46c6512681c5d91de620d12bc5e4b4abb2e13520026bac397777dd62bfbb9',
                'port30_142.py 3faec580ab6496691a31374b6bdc52795ce50e1e616887c85a2dc87b2bcb2af5']:
        name,expected=row.split()
        add(M/'site142_r2'/name,expected,'endpoint_adapter_pc')
    add(W/'split/ITEM13.md',role='preparation_history')
    return dict(role='WF_nuPlan_7b_unsigned_evidence_only',permit=False,independent_archive_proof=False,
        counts=dict(history=48,candidate241=50,analysis=36),files=entries)

if __name__=='__main__':
    f=A/'INDEX22.json'
    ob=build()
    if sys.argv[1:]==['--snapshot']:
        ob['checked_at']=datetime.datetime.now().astimezone().isoformat(timespec='seconds')
        with f.open('xb') as out: out.write(d.DUMP(ob))
    else: d.check(sys.argv[1:]==[])
    raw=d.raw(f)
    past=d.json.loads(raw)
    ob['checked_at']=past['checked_at']
    d.check(ob==past and d.DUMP(ob)==raw)
    print(len(entries),ob['counts'],ob['checked_at'],d.HASH(raw))
