from pathlib import Path
import hashlib,json
here=Path(__file__).resolve().parent
base=here.parents[2]
receipts={243:"cl131_post_seed2_tools/phase_b/ssh_log/3042_10.4.42.243",241:"cl131_post_seed2_tools/phase_b/ssh_log/3043_10.4.42.241",142:"cl447_wayformer_train_h5_build/remote/ssh142_log/0038_10.2.15.142"}
for host,source in receipts.items():
    path=base/source
    meta=json.loads((path/"meta.json").read_bytes())
    print(host,source,meta["start"],meta["end"],"observed rc",meta["rc"],"expected 0")
    assert meta["rc"]==0
    for kind,suffix in [("request","request"),("stdout","stdout"),("stderr","stderr")]:
        data=(path/(kind+".txt")).read_bytes()
        if kind=="request":
            sent=(here/f"probe_{host}.sh").read_bytes()
            assert data==sent.replace(b"\n",b"\r\n")
            data=data.replace(b"\r\n",b"\n")
        found=hashlib.sha256(data).hexdigest()
        print(kind,"observed",found,"expected",meta[suffix+"_sha256"])
        assert found==meta[suffix+"_sha256"]
        if kind=="request": assert data==(here/f"probe_{host}.sh").read_bytes()
        if kind=="stdout": (here/f"stdout_{host}.txt").write_bytes(data)
