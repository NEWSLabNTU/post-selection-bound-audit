nvidia-smi -L || exit 1
exec nice -n 19 /usr/bin/python3 -I -S -B -c '
import os,stat,hashlib,base64,zlib,json
print("nice",os.nice(0),flush=True)
for path in [
 "/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261006-v1.json",
 "/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261007-v1.json",
 "/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json",
 "/tmp3/thsxw_wf/formal_v3_2/daemon_state.json",
 "/tmp3/thsxw_wf/train/formal-s20261006-v1/RUN_LINEAGE.jsonl",
 "/tmp3/thsxw_wf/train/formal-s20261007-v1/RUN_LINEAGE.jsonl",
 "/tmp3/thsxw_wf/train/formal-s20261008-v1/RUN_LINEAGE.jsonl",
 "/tmp3/thsxw_wf/formal_v3_2/frozen/FREEZE_RECORD_f20.json",
 "/tmp3/thsxw_wf/formal_v3_2/frozen/frozen_h_manifest_f20.jsonl",
 "/tmp3/thsxw_wf/formal_v3_2/frozen/frozen_roots_f20.json",
 "/tmp3/thsxw_wf/formal_v3_2/frozen/train_roots_f20.json"
]:
    try:
        fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK)
        with os.fdopen(fd,"rb") as f:
            st=os.fstat(fd)
            if not stat.S_ISREG(st.st_mode): raise ValueError("nonregular")
            data=f.read()
            if len(data)!=st.st_size: raise ValueError("size changed")
        print("READ",path,len(data),hashlib.sha256(data).hexdigest(),flush=True)
        print("BLOB",base64.b64encode(zlib.compress(data,3)).decode("ascii"),flush=True)
        del data
    except FileNotFoundError: print("MISSING",path,flush=True)
    except Exception as e: print("ERROR",path,repr(e),flush=True)
print("END")
'
