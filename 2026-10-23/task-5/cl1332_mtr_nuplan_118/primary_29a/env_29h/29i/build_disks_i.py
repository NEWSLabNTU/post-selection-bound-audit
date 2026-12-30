"""P06 29I. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[3]
pins={
 "C4807": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/P06_ENV_29H.in.json",
  "0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd"
 ],
 "C4810": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/request_h_r2.py",
  "453800cfe5c692501a4ffe39ab4919d5d8cade1f6ba37f4d87bcc12cb6d019f1"
 ],
 "C4407": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
  "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
 ],
 "C4606": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py",
  "69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/build_disks_i.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
    parts={Path(pins[k][0]).name:raw(k) for k in pins}
    interp=json.loads(parts["P06_ENV_29H.in.json"])["branches"]["runtime_observed"]["interpreter"]
    # Quoted Python -c. No heredoc, extraction, cache, deployment or log on the host.
    header=("nvidia-smi --help >/dev/null 2>&1 || exit $?\n"
            "export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1\n"
            "exec "+interp+" -IBS -X utf8 -c '\n")
    body=["import hashlib, sys, types","files = {"]
    for name,buf in parts.items():
        plain=json.dumps(buf.decode("utf-8"),ensure_ascii=True).replace(chr(39),r"\u0027")
        body.append('    '+json.dumps(name)+': '+plain+'.encode("utf-8"),')
    body+=['}', 'source = files.pop("request_h_r2.py")',
           'if hashlib.sha256(source).hexdigest() != "'+pins['C4810'][1]+'":',
           '    raise SystemExit(9)',
           'request = types.ModuleType("request_h_r2")',
           'exec(compile(source, "request_h_r2.py", "exec", dont_inherit=True), request.__dict__)',
           'frame = request.collect_disks(files.pop("P06_ENV_29H.in.json"), files, "P06_29I_241_DISKS_118", interval_s=1, io=None)',
           'sys.stdout.buffer.write(frame)']
    payload=(header+"\n".join(body)+"\n'\n").encode("ascii")
    name="P06_DISKS_29I.sh"
    with (W/name).open("xb") as f:f.write(payload)
    log(name, len(payload),sha(payload))
    me()
print('PC only: assembled unissued disk request')
