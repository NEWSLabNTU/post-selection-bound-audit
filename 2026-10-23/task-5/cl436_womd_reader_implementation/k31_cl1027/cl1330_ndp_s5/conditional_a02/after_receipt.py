"""PC only. Builds no request unless a real terminal readback shows the authorized old failure."""
from pathlib import Path
import base64, hashlib, json, sys, zlib
D=Path(__file__).resolve().parent
T=D.parents[3]
C=D/"code"
G="6be9c75ba6d106844fc32fe442f080c70c1236b73587219e97b9bfcf937d8175"
M="68ee47b1a0f624eb05f320e62b0372d14bbcf91a128ee86fa2871a688b65235a"
sha=lambda raw:hashlib.sha256(raw).hexdigest()
def need(x):
    if not x: raise ValueError("prior disposition or current grant")
def check(n):
    d=T/"cl131_post_seed2_tools/phase_b/ssh_log"/(str(n)+"_10.4.42.241")
    meta=json.loads((d/"meta.json").read_bytes())
    raw=(d/"stdout.txt").read_bytes()
    need(meta["rc"]==0 and meta["stdout_sha256"]==sha(raw) and meta["host"]=="10.4.42.241")
    need(meta["request_sha256"]==sha((D.parent/"observe5.sh").read_bytes())=="986250bbac807b08f51da9a73b06b5f8a1f52e0089d44db001ca9668e7c69d49")
    lines=raw.splitlines(True)
    need(lines[-5:-3]==[b"EXIT\n",b"1\n"])
    pins={k.decode():h.decode() for h,k in (x.strip().split() for x in lines[-3:])}
    need(pins=={"timing.jsonl":sha(b"".join(lines[2:-5])),"exit.rc":sha(b"1\n"),"cal.1.P0.0.0.used":sha(lines[1])})
    need(pins["cal.1.P0.0.0.used"]=="b573e1decc2409c6759836d718d73d4cb6f757e28be8119a7f13d81798441d32")
    need(sha(b"".join(lines[2:8]))=="b8b88c312308843e3f4481f4b6cad2c469e1f5b8f4670408f6debc4e503fa163")
    items=list(map(json.loads,lines[2:-5]))
    e=items[-1]
    expected=[("reference",s) for s in (20261006,20261007,20261008)]
    for s in (20261006,20261007,20261008):
        expected.extend((stage,s) for stage in ("seed","fit_F0-29","fit_F0-36-weight6","policies","seed_checked"))
    need([(x["stage"],x["seed"]) for x in items[5:-1]]==expected[:len(items)-6])
    need(e["stage"]=="stopped" and e["exit"]==1 and e["error"]=="ResourceStop")
    need(e["where"]==items[-2]["stage"] and e["where"] in ("fit_F0-29","fit_F0-36-weight6") and e["peak_kib"]>12*1024**2)
    f=e["frames"]
    need(len(f)==6 and f[:4]==[["source5.py",106],["s5_timing.py",93],["s5_timing.py",216],["reader_r2.py",209]])
    need(f[4][0]=="cl298_core.py" and f[4][1] in (177,233,269,271,304,378,441) and f[5]==["cl298_core.py",65])
    return pins["timing.jsonl"]

def build(terminal):
    grant=(T/"cl1330_keyan10/ndp/grant_s5_a02.json").read_bytes()
    need(len(grant)==270 and sha(grant)==G)
    f=(C/"FILES.json").read_bytes()
    need(sha(f)==M and json.loads(grant)["manifest_sha256"]==M)
    m=json.loads(f)
    files={k:(C/k).read_bytes() for k in m}
    need(len(m)==74 and all(sha(b)==m[k] for k,b in files.items()))
    files["FILES.json"]=f
    data=json.dumps({k:base64.b64encode(b).decode() for k,b in files.items()}).encode()
    prior=files["prior_a01.py"].decode()
    init=(D.parent/"probe.sh").read_text().split('mkdir -m 700 "$d"')[0]
    init=init.replace("d=/home/thsxw/cl1330_ndp_s5","d=/home/thsxw/cl1330_ndp_s5_a02")
    old=(D.parent/"start_one_posix.sh").read_text()
    call=old[old.index("nohup setsid"):].replace("one 7d13da737f66c07ba9329c6fa4eed830537c7845f73fff2eac023fd1a1170bdb","one "+G+" "+terminal)
    script=init+f"""test ! -e "$d"
test ! -L "$d"
test "$(sha256sum "$py" | cut -d' ' -f1)" = 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8
nice -n 19 ionice -c3 taskset -c 23 "$py" -IBS - <<'OLD'
{prior}
print(prior("{terminal}"))
OLD
mkdir -m 700 "$d"
cd "$d"
test "$(pwd -P)" = "$d"
nice -n 19 ionice -c3 taskset -c 23 "$py" -IBS - <<'PC'
from pathlib import Path
import base64,zlib,hashlib,json
files=json.loads(zlib.decompress(base64.b64decode('{base64.b64encode(zlib.compress(data,9)).decode()}')))
digest=lambda x:hashlib.sha256(x).hexdigest()
raw=base64.b64decode(files["FILES.json"])
assert digest(raw)=="{M}"
m=json.loads(raw)
assert len(m)==74 and set(files)==set(m)|{{"FILES.json"}}
for k,v in files.items():
 p=Path("code")/k
 assert not p.is_absolute() and ".." not in p.parts
 p.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
 b=base64.b64decode(v)
 assert k=="FILES.json" or digest(b)==m[k]
 with p.open("xb") as f:f.write(b)
 p.chmod(0o400)
 assert p.read_bytes()==b
print("checked",len(m),digest(raw))
PC
set -C
cat >grant.json <<'GRANT'
{grant.decode().rstrip()}
GRANT
chmod 400 grant.json
test "$(sha256sum grant.json | cut -d' ' -f1)" = {G}
test ! -e cal.1.P0.0.0.used
test ! -L cal.1.P0.0.0.used
"""+call
    with (D/"once.sh").open("xb") as f:f.write(script.encode())
    print("a01 terminal",terminal,"a02 request",sha(script.encode()))
if __name__=="__main__":
    build(check(int(sys.argv[1])))
