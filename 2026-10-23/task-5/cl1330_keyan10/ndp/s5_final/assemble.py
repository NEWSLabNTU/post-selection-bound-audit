"""Build an inert PC snapshot. No connection, order, launch, site identity or data input."""
from pathlib import Path, PurePosixPath
from hashlib import sha256
import json, re, sys

HERE = Path(__file__).resolve().parent
D = HERE.parent
T5 = D.parents[1]
Q = "cl436_womd_reader_implementation/k31_cl1027"
ENTRY = Q+"/cl1257_main/"
S = T5/Q/"cl1330_ndp_s5"
TIMING = S/"conditional_a02/code"
BASE = "68ee47b1a0f624eb05f320e62b0372d14bbcf91a128ee86fa2871a688b65235a"
READER = "0c08d5689addaa664eb55fe2caf3221a310cc503c295ce13b0b4dd361fa409d2"
FIRST = "ce49d7c872fca11c44f000dcaa4d7d74fc809bf3ea7843eb8e24ac7f6f434ffb"
BUCKETS = "3a01e7adbecc5a8c753ace14512959ac2c7e3961b17031257979bc794f69befe"
PARENT = "2ec8fac1da314b448fc5b2146d0ee0ba90adc2e4363fb9e60ce14e85afa8e50c"

def need(ok):
    if not ok: raise ValueError("source binding mismatch")

def sha(raw): return sha256(raw).hexdigest()
def canon(obj):
    return (json.dumps(obj,sort_keys=True,allow_nan=False,ensure_ascii=False,separators=(",",":"))+"\n").encode()

def get(path,digest):
    raw=path.read_bytes()
    need(sha(raw)==digest)
    return raw

def manifest(base,digest,count):
    f=get(base/"FILES.sha256",digest).decode().splitlines()
    pairs=[row.split("  ",1) for row in f]
    need(len({name for _,name in pairs})==len(pairs)==count)
    return {name:get(base/name,h) for h,name in pairs}

def change(one,old,new):
    need(one.count(old.encode())==1)
    return one.replace(old.encode(),new.encode())

def hunks(raw,patch,name):
    # Strict source and exact context only. No fuzzy apply or offset search.
    part,= [chunk for chunk in patch.split("--- a/")[1:] if chunk.startswith(name+"\n")]
    lines=part.splitlines(True)
    need(lines[:2]==[name+"\n","+++ b/"+name+"\n"])
    src=raw.decode().splitlines(True);out=[];cur=0;i=2
    while i<len(lines):
        x,n,y,m=map(int,re.fullmatch(r'@@ -(\d+),(\d+) \+(\d+),(\d+) @@\n',lines[i]).groups())
        need(cur<=x-1)
        out.extend(src[cur:x-1]);cur=x-1
        need(len(out)==y-1)
        i+=1
        while i<len(lines) and not lines[i].startswith("@@"):
            c,row=lines[i][0],lines[i][1:]
            need(c in ' +-')
            if c!='+':
                need(src[cur]==row);cur+=1
            if c!='-':out.append(row)
            i+=1
        need(cur==x-1+n and len(out)==y-1+m)
    return ''.join(out+src[cur:]).encode()

def base():
    prior=json.loads(get(TIMING/'FILES.json',BASE))
    need(len(prior)==74)
    ignore={"host5.py","prior_a01.py","OWNER_S5_A02.txt","independent.py"}
    need(ignore<=set(prior))
    blobs={k:get(TIMING/k,h) for k,h in prior.items() if k not in ignore}
    code=json.loads(blobs["code.json"])
    need(len(code)==62 and all(sha(blobs["tree/"+k])==v for k,v in code.items()))
    hist=get(D/"fixed_history_review.diff","74cf9bc7d6065e86dee179bd10b6b07a2f7fb3d527fd66a8cb83d95d29d3d4a5").decode()
    for name in ("main.py","adapter_r3.py"):
        key="tree/"+ENTRY+name
        blobs[key]=hunks(blobs[key],hist,"cl1257_main/"+name)
    blobs["tree/"+ENTRY+"fixed_history_pc.py"]=get(D/"fixed_history_pc.py","adf02613a5d4978954faad2c37bd0f91e1a6ac6dab2664c215f813dab8cce183")
    for name in ("main.py","adapter_r3.py","fixed_history_pc.py"):
        code[ENTRY+name]=sha(blobs["tree/"+ENTRY+name])
    blobs["code.json"]=canon(code)
    checks=manifest(S/"retained107",READER,17)
    del checks["mini.py"],checks["check_delta.py"]
    patch=get(D/"s5_projection.diff","4ff3f99c915ebda004e727f08c424bb060c2af5c48c12f9f9a76b47397dee2bc").decode()
    for name in ("engine.py","coverage5.py"):
        checks[name]=hunks(checks[name],patch,"retained107/"+name)
    blobs.update({"retained107/"+k:v for k,v in checks.items()})
    reader="".join(sha(v)+"  "+k+"\n" for k,v in sorted(checks.items())).encode()
    blobs["retained107/FILES.sha256"]=reader
    blobs["k6_projection_r2.py"]=get(D/"k6_projection_r2.py","bdc6890033deef2069d94533f7322e2b367f40026344325fb24736deac418cbe")
    blobs["k6_directed_pc.py"]=get(D/"k6_directed_pc.py","006a0d141a38ca8cc1e9c41b8c81b54d294cf5617524deb739cdad70639bb2d1")
    blobs["s5_buckets_pc.py"]=get(D/"s5_buckets_pc.py",BUCKETS)
    blobs["first_bucket.py"]=change(get(S/"advance_pc/first_bucket.py",FIRST),READER,sha(reader))
    parent=manifest(S/"parent_pc_r2",PARENT,5)
    del parent["check_queue.py"]
    parent["parent.py"]=change(parent["parent.py"],FIRST,sha(blobs["first_bucket.py"]))
    blobs.update(parent)
    return blobs

def pins(b):
    return [sha(b[k]) for k in ("first_bucket.py","s5_buckets_pc.py","retained107/FILES.sha256")]

def freeze(code,blobs):
    for name,v in blobs.items():
        p=PurePosixPath(name)
        need(p.as_posix()==name and not p.is_absolute() and '..' not in p.parts and '\\' not in name)
        if name.endswith(".py"):compile(v,name,"exec")
    need(len({k.casefold() for k in blobs})==len(blobs))
    for name,v in blobs.items():
        f=code/name
        if f.exists():need(f.is_file() and not f.is_symlink() and f.read_bytes()==v)
        else:
            f.parent.mkdir(parents=True,exist_ok=True)
            with f.open("xb") as h:h.write(v)
        need(f.read_bytes()==v)
    return {k:sha(v) for k,v in blobs.items()}

if __name__=="__main__":
    need(sys.argv[1:]==["base"])
    b=base()
    listing=freeze(HERE/"code",b)
    print("PC BASE ONLY",len(listing),sha(canon(listing)),"code.json",listing["code.json"])
    print("pins",*pins(b))
