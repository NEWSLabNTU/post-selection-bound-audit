nvidia-smi --query-gpu=index --format=csv,noheader >/dev/null || exit 2
exec nice -n 19 python3 -I -B -S -c '
import os,stat,hashlib,json,re,gzip,csv,datetime,io,sys,base64,zlib
roots={
 "train-s02-batch-0001-wayformer-full-a2": "4dc53cf927712dbf8099f597259c761ed0fb39d24a0c53f39e8b51201b9be008",
 "train-s02-batch-0002-wayformer-full": "f98c7fef999499ebc7ec71bf75fd27e892344426653736715e215df0a752761f",
 "train-s02-batch-0003-wayformer-full": "d15afbb8994f86db6472b854c80a217ac6c5d141805a302048016b439043af14",
 "train-s02-batch-0004-wayformer-full": "f68488d26f1af49847fa3c163f29fe2c3a143441265c7fce914139509eda94bc",
 "train-s02-batch-0005-wayformer-full": "331a71ec315c16d1e7f0e7c429bdb756d8623ad3e8b204a104356b0f8b19c302",
 "train-s02-batch-0006-wayformer-full": "0ae12465e8187d0690b8ddd58d5cd86389e68df55d2e57e619eb35503c6f1c0a",
 "train-s02-batch-0007-wayformer-full": "03afe9e48e0a9fa448777b9b0dafbf615e67011278bbe31c5e4ecac423871cff",
 "train-s02-batch-0008-wayformer-full": "bbd5aa99e58e3709e70783b1ea977c7a5b9f3363ff5993def9567cac1dcadc06",
 "train-s02-batch-0009-wayformer-full": "b87d64d0d6543287063ddfe44c5b4f31dc1dbc71c7046fa3d5306f5cc2b25a4f",
 "train-s02-batch-0010-wayformer-full": "82387b30b52fc2fc6174ede3aa5dbac64edc03f28a2d37c32fad927d188d6564",
 "train-s02-batch-0011-wayformer-full-a3": "f70d0ab6517283854341f9ea21cd078061fd84c8b801d64b15e45a1a588499af",
 "train-s02-batch-0012-wayformer-full": "896fd9f6bc5153234fafb8619b08e412a7517145716fba5d621ea5fa2ac6b765",
 "train-s02-batch-0013-wayformer-full": "e62d105cb4e158a5dfcc92ffb05cf7e93737db507c8e09117bc4340a70242bc9",
 "train-s02-batch-0014-wayformer-full": "a5ea8cbf26bf58f998bcb32535b3659410f9ef224d39401fb53fb6c32cecfc2e",
 "train-s02-batch-0015-wayformer-full": "c0ddde41585237de9ef3c149827713ac326e3387c039522163f16791f785dc18",
 "train-s02-batch-0016-wayformer-full": "b39a4d6ff4ed839f7ce8ee63dfa408f90e4ba1e023d067e47d15de236258d62f",
 "train-s02-batch-0017-wayformer-full": "5d50054f638c2e33ca427545623fca8b91e8e3c17e77928de6e73613531bbe12",
 "train-s02-batch-0018-wayformer-full": "d551ca573abb9b5c807c020bb89a490628d70a673053fb6434e13c03fa934175",
 "train-s02-batch-0019-wayformer-full": "cc5ccf77b3dd449e0f1b232ad067eef45dd46b5922c62ac14d60fa40a97a0fbc",
 "train-s02-batch-0020-wayformer-full": "a6611266079dba9e3681c56b4dab98a537454df9b03cd2c030815ca902fa1432"
}
base="/mnt/disk1/thsxw/cl447_wayformer_h5/h5/"
index="/mnt/disk1/thsxw/cl417_exposure/p1/SAMPLE_PROVENANCE_INDEX.tsv.gz"
pin="ae1376b9022b8fb16c5f88a0a1a6e1bc9bef09f926b114e8478128ac379a26f1"
def emit(tag,*data):
    print(tag,*data,flush=True)
def stop(reason,*args):
    emit("STOP",reason,*args)
    raise SystemExit(3)
def read(path,digest):
    with os.fdopen(os.open(path,os.O_RDONLY|os.O_NONBLOCK|os.O_NOFOLLOW),"rb") as f:
        if not stat.S_ISREG(os.fstat(f.fileno()).st_mode):stop("type",path)
        raw=f.read()
    actual=hashlib.sha256(raw).hexdigest()
    emit("DIGEST",path,len(raw),digest,actual)
    if actual!=digest:stop("digest",path)
    return raw
def rec_ok(v):
    return type(v)==str and re.fullmatch(r"[A-Za-z0-9_.-]+",v)
def main():
    emit("UTC",datetime.datetime.now(datetime.timezone.utc).isoformat(),"nice",os.nice(0))
    if os.nice(0)!=19:stop("priority")
    paths={r:base+r+"/provenance.jsonl" for r in roots}
    missing=[]
    for path in paths.values():
        try:
            if not stat.S_ISREG(os.lstat(path).st_mode):stop("nonregular",path)
            emit("EXISTS",path)
        except FileNotFoundError:
            missing.append(path)
            emit("MISSING",path)
    if missing:stop("missing",len(missing))
    groups={}
    scenes=set()
    first=None
    for r,path in paths.items():
        data=read(path,roots[r])
        group={}
        fields=set()
        for line in io.BytesIO(data):
            row=json.loads(line)
            k=row.get("group_name")
            s=row.get("scenario_id")
            rec=row.get("recording_id")
            if first is None:
                first={name:row[name] for name in ("group_name","scenario_id","recording_id") if name in row}
            schema=tuple(sorted(row))
            if schema not in fields:
                fields.add(schema)
                emit("FIELDS",r,",".join(schema))
            if not isinstance(k,str) or not re.fullmatch(r"train-s02-batch-\d{4}_sample-\d+-\d+-\d+",k) or k in group:stop("key",r,json.dumps(first))
            if rec is not None:
                if not rec_ok(rec):stop("recording",r,json.dumps(first))
                group[k]=(rec,None)
            elif isinstance(s,(str,int)) and str(s):
                group[k]=(None,str(s))
                scenes.add(str(s))
            else:stop("fields",r,json.dumps(first))
        if not group:stop("empty",r)
        groups[r]=group
        emit("GROUPS",r,len(group))
    lookup={}
    if scenes:
        raw=read(index,pin)
        count=0
        with gzip.open(io.BytesIO(raw),"rt",encoding="utf-8",newline="") as f:
            for _,__,scene,rec,___ in csv.reader(f,delimiter="\t"):
                count+=1
                if scene not in scenes:continue
                if not rec_ok(rec) or lookup.setdefault(scene,rec)!=rec:stop("ambiguous-scene",json.dumps(first))
        emit("SCENES",len(scenes),len(lookup),"INDEX_ROWS",count)
        if scenes-set(lookup):stop("unmatched-scenes",len(scenes-set(lookup)),json.dumps(first))
    out=io.BytesIO()
    via=direct=0
    for r,group in groups.items():
        for key in sorted(group):
            rec,s=group[key]
            if s is not None:
                rec=lookup[s]
                via+=1
            else:direct+=1
            out.write((json.dumps([r,key],separators=(",",":"))+"\t"+rec+"\n").encode("ascii"))
    blob=out.getvalue()
    emit("COUNTS",direct,via)
    emit("MAP",direct+via,len(blob),hashlib.sha256(blob).hexdigest())
    emit("BLOB",base64.b64encode(zlib.compress(blob,3)).decode("ascii"))
    emit("END")
try:
    main()
except OSError as e:
    stop("IO",e.errno,e.filename)
except Exception as e:
    stop("parse",type(e).__name__)
'
