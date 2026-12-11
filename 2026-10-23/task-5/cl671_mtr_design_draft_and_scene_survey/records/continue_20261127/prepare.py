from pathlib import Path
import hashlib, json, re, shlex

here = Path(__file__).resolve().parent
base = here.parents[2] / "cl447_wayformer_train_h5_build"
config = base / "evidence/inputs/wf_config_v4.json"
expected = (config.parent / "deploy4.sha256").read_text().split()[0]
observed = hashlib.sha256(config.read_bytes()).hexdigest()
print("config observed", observed, "expected", expected)
assert observed == expected
def lines(name):
    return (base / name).read_text(encoding="utf-8").splitlines()
roots = {241: [], 243: [], 142: []}
cfg = json.loads(config.read_bytes())
for b in cfg["batches"]:
    path = b["scenario_root"]
    assert re.fullmatch(r"/mnt/disk1/thsxw/unitraj_av2_v1/(?:runtime/[\w.-]+/train-s02-batch-\d{4}/scenes/index|data/scenarionet/train-s02-batch-\d{4})",path)
    n = lines("evidence/inputs/wf_config_v4.json").index('   "scenario_root": "'+path+'",')+1
    roots[243].append((b["batch_id"],path,n))
dev = lines("REPORT_CL447_SUPPLEMENT_13.md")
for n in (121,122):
    host, path = re.match(r"\| (\d+) \| \x60([^\x60]+)",dev[n-1]).groups()
    roots[int(host)].append(("dev",path,n))
parts = {241:["/mnt/evo","/home"],243:["/mnt/disk1"],142:["/tmp3"]}
assert len(roots[243]) == 21 and len(roots[241]) == 1
for host, entries in roots.items():
    script = ["nvidia-smi", "set -eu", "date -Iseconds"]
    for batch,path,n in entries:
        # Only address the exact bound path. stat errors other than ENOENT propagate.
        script += ["python3 -I -B - "+shlex.quote(batch)+" "+shlex.quote(path)+" <<'PY'",
                   "import os, stat, sys", "batch, path = sys.argv[1:]",
                   "try:", "    mode = os.stat(path).st_mode", "except FileNotFoundError:",
                   "    status = 'missing'", "else:", "    status = 'directory' if stat.S_ISDIR(mode) else 'other'",
                   "print('ROOT', batch, path, status, sep='\\t')", "PY"]
    for p in parts[host]:
        script += ["echo 'PART "+p+"'", "df -B1 --output=source,size,used,avail,pcent,target "+p]
    script += ["echo SURVEY_END"]
    (here/f"probe_{host}.sh").write_bytes(("\n".join(script)+"\n").encode())
(here/"historical_roots.json").write_text(json.dumps(roots,indent=2),encoding="utf-8")
print("243 train roots observed",len(cfg["batches"]),"expected 20; development roots observed 2 expected 2")
