from pathlib import Path
import hashlib, json

here = Path(__file__).resolve().parent
base = here.parents[2]
for host, folder in [(243,"cl131_post_seed2_tools/phase_b/ssh_log/3042_10.4.42.243"),(241,"cl131_post_seed2_tools/phase_b/ssh_log/3043_10.4.42.241"),(142,"cl447_wayformer_train_h5_build/remote/ssh142_log/0038_10.2.15.142")]:
    path = base/folder
    print(host,"meta",json.loads((path/"meta.json").read_bytes())["request_sha256"])
    for source in [here/f"probe_{host}.sh",path/"request.txt"]:
        raw=source.read_bytes()
        lf=raw.replace(b"\r\n",b"\n")
        print(source.name,"length",len(raw),"LF",raw.count(b"\n"),"CRLF",raw.count(b"\r\n"),"raw",hashlib.sha256(raw).hexdigest(),"LF form",hashlib.sha256(lf).hexdigest())
