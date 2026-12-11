set -eu
T=/mnt/evo/thsxw/cl436_a_dev35_02
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
"$PY" -I -B - <<'PYEOF'
import hashlib
import json
from pathlib import Path
T = Path('/mnt/evo/thsxw/cl436_a_dev35_02')
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(T/'release/staging_check.out') == 'f8f06ff775baf731ce570f40519a974d455dd0a16f16470aa0791564f1748fcf'
assert json.loads((T/'release/staging_check.out').read_bytes())['status'] == 'refused'
assert not any((T/p).exists() for p in ('run','ADMISSION.jsonl','bindings/launch.json'))
source = T/'tools/exec/prepare_a_cl889.py'
manifest = T/'bindings/TOOLS_SHA256SUMS.txt'
assert sha(manifest) == '2c932808589504884b02318d6b2744786f573148de4b4aa808239765baefaec8'
assert f'{sha(source)}  exec/prepare_a_cl889.py' in manifest.read_text().splitlines()
raw = source.read_bytes()
assert raw.count(b"work = path(TASK / 'release')") == 1
raw = raw.replace(b"work = path(TASK / 'release')",b"work = path(TASK / 'release_r2')")
new = T/'tools/exec/prepare_a_cl893_r2.py'
with new.open('xb') as out:
    out.write(raw)
print('release_helper_sha256=' + sha(new))
PYEOF
set -C
setsid nohup nice -n 19 ionice -c2 -n7 bash -c '
set -C
"$1" -I -B - <<'"'"'PYEOF'"'"'
import json
import os
from pathlib import Path
import sys
T = Path("/mnt/evo/thsxw/cl436_a_dev35_02")
TOOLS = T/"tools"
PKG = T/"deploy/dev35"
sys.path[:0] = [str(TOOLS/"exec"),str(PKG)]
from a_exec_common import PY, bound, command, environment, invoke, put, read, ref, require
from cl888_rehearsal_capacity import site_observation
from womdr.release import verify_release
A = T/"release_assembly_r2"
A.mkdir()
prior_approval = T/"bindings/release_approval.json"
approval = read(prior_approval)
prior_binding = bound(approval["final_binding"])
scope = read(prior_binding)
cfg_path = bound(scope["config"])
cfg = read(cfg_path)
site_p = T/"bindings/cl893/site.json"
site = read(site_p)
require(not any(os.path.lexists(T/p) for p in ("run","ADMISSION.jsonl","audit")), "cl893_reader_fresh")
site_check = put(A/"site_pass.json",site_observation(site))
require(read(Path(site_check["path"]))["status"]=="pass","cl893_capacity")
members = bound(scope["candidate_manifest"])
pins = dict((rel,pin) for pin,rel in (line.split("  ",1) for line in members.read_text().splitlines()[1:]))
scorers = {str(PKG/"scorer/ego_scorer.py"):"2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5",
           str(PKG/"scorer/reference_predictors.py"):"c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb"}
found = {}
for row in scope["inventory"]:
    p=row["path"]
    if p in scorers:
        require(row["group"]=="bound_code" and row["sha256"]==scorers[p]==pins[Path(p).relative_to(PKG).as_posix()],
                "cl893_scorer_classification_basis")
        found[p]=scorers[p]
        row["group"]="scorer_cores"
require(found==scorers,"cl893_scorer_classification_size")
helper = ref(TOOLS/"exec/prepare_a_cl893_r2.py")
require(Path(helper["path"]).parent.as_posix() in scope["label_free_roots"],"cl893_bound_release_helper")
scope["inventory"].append(dict(helper, group="launcher"))
fixed=put(T/"bindings/final_binding_r2.json",scope)
approval["final_binding"]=fixed
ap=put(T/"bindings/release_approval_r2.json",approval)
env=environment(bound(approval["environment"]))
inv=invoke(command("exec/prepare_a_cl893_r2.py","release",ap["path"],ap["sha256"]),PKG,env,A/"release.out")
rr=read(bound(inv["receipt"]))
verify_release(rr["release"]["path"],rr["release"]["sha256"],cfg,str(T/"run"),"standin")
pre=T/"prelaunch_acceptance/ACCEPTANCE_RECEIPT.json"
accepted=read(bound({"path":str(pre),"sha256":"760b8279c9b7d0401a3c8eb7eaa233039440c1f7f65d4d31f2f00f6a2080bad6"}))
envrec = read(bound(scope["environment_receipt"]))
archives={}
for name in ("dev34","dev35"):
    archives[name]={"archive":ref(T/"archives"/(name+".tar")), "members":ref(T/"archives"/(name+".tar.sha256"))}
launch=put(T/"bindings/launch.json",{"purpose":"CL436-A-launch-r5","registered_identity":"CL436-A-dev35-241",
    "prior_claim":False,"tools_manifest":approval["tools_manifest"],"python":approval["python"],
    "environment":approval["environment"],"release_receipt":inv["receipt"],"site_binding":ref(site_p),
    "site_approval_receipt":site_check,"wording":ref(TOOLS/"exec/wording_r5.json"),"cases":accepted["cases"],
    "prelaunch_acceptance":ref(pre),"archives":archives,"import_plans":envrec["import_plans"],
    "rss_sample_interval_seconds":1,"search_path":envrec["search_path"]})
print(json.dumps({"status":"pass","launch":launch,"launcher":scope["launch_checker"],"release":inv["receipt"],
                  "inventory_rows":len(scope["inventory"]),"reclassified_scorer_cores":len(scorers)},sort_keys=True),flush=True)
PYEOF
result=$?
printf "%s\n" "$result" > "$2/CL893_ASSEMBLY_R2.exit"
exit "$result"
' _ "$PY" "$T" </dev/null >"$T/CL893_ASSEMBLY_R2.out" 2>&1 &
printf 'assembly_r2_supervisor=%s\n' "$!"
