"""Extract the CL149 invocation as data. Never execute the historical shell script."""
import ast
import base64
import hashlib
import io
import json
import mmap
from pathlib import Path, PurePosixPath
import re
import shlex
import tarfile
from string import Template
import zlib

task = Path(__file__).resolve().parents[1]
root = task.parent
cl149 = root / "cl149_seed2_usability_gate"
cl788 = root / "cl788_wayformer_ledger_stage_b"
supp = task / "SUPPLEMENT_03_CL812_F3_INPUTS_FROM_CL149.md"
digest = lambda data: hashlib.sha256(data).hexdigest()

def verified(path, expected):
    data = path.read_bytes()
    got = digest(data)
    print(path.name, "expected", expected, "observed", got, flush=True)
    if got != expected:
        raise ValueError(str(path))
    return data

supp_sha = "5bc21829ffc3add1d6aa407d16d2a82e61e390c74220e4de405c220ef573315f"
verified(supp, supp_sha)
receipt = (task / ("CLAIMS_" + supp.stem + ".txt")).read_text(encoding="utf-8").splitlines()
print("receipt", receipt[1], receipt[-1])
assert receipt[1] == "draft sha256 after fill: " + supp_sha and receipt[-1] == "RESULT: PASS"
shell = verified(cl149 / "s_a1.sh", "5d711d65ec00a50edaedd5646b45b4c4f6fc40ecfe918775b38dadcd00cc64a0").decode()
variables = dict(re.findall(r"(?:^|; )([CDG]|PY)=(/[^;\s]+)", shell, re.M))
command, = [line for line in shell.splitlines() if "cl149_gate.py rehearse " in line]
tokens = shlex.split(command.split(" rehearse ", 1)[1].split(" < ", 1)[0])
args = {k: Template(v).substitute(variables) for k, v in zip(tokens[::2], tokens[1::2])}
dev = json.loads((cl788 / "PRODUCTION_BINDINGS_CL788.json").read_bytes())["dev"]
assert args["--window-list"] == dev["windows"]["path"] and args["--scene-manifest"] == dev["scene_manifest"]["path"]
def literals(data):
    return {n.targets[0].id: n.value.value for n in ast.parse(data).body
            if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and isinstance(n.value, ast.Constant)}
gate = literals(verified(cl149 / "cl149_gate.py", "3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8"))
scorer_root = PurePosixPath(args["--scorer-dir"])
payload, = re.findall(r"echo '([A-Za-z0-9+/=]+)' \| base64 -d > deploy_cl149.tar", shell)
with tarfile.open(fileobj=io.BytesIO(base64.b64decode(payload))) as tar:
    member, = [m for m in tar if PurePosixPath(m.name).name == "ego_scorer.py"]
    scorer = tar.extractfile(member).read()
assert digest(scorer) == gate["EGO_SCORER_SHA"]
elig_sha = literals(scorer)["ELIG_SHA"]
paths = {
    "windows": (args["--window-list"], args["--window-list-sha256"]),
    "matched": (args["--matched"], args["--matched-sha256"]),
    "scene_manifest": (args["--scene-manifest"], dev["scene_manifest"]["sha256"]),
    "scorer": (str(scorer_root / "ego_scorer.py"), gate["EGO_SCORER_SHA"]),
    "references": (str(scorer_root / "reference_predictors.py"), gate["REF_PRED_SHA"]),
    "eligibility": (args["--eligibility"], elig_sha),
    "cl149": (str(scorer_root / "cl149_gate.py"), digest((cl149 / "cl149_gate.py").read_bytes())),
}
print("A1_INPUTS", json.dumps(paths, sort_keys=True))
print("SCENE_ROOT", args["--scene-root"])
directory = cl788 / "records/s20261006_formal_first_readback"
complete = json.loads((directory / "formal_complete.json").read_bytes())
with (directory / "formal_index.json").open("rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as data:
    actual = hashlib.sha256(data).hexdigest()
    print("formal INDEX expected", complete["ledger_sha256"], "observed", actual)
    assert actual == complete["ledger_sha256"]
    keys = [json.loads(m[1]) for m in re.finditer(rb'"key":(\{[^{}]+\}),"shard_sha256":', data)]
assert len(keys) == complete["windows"] and all(k["center_id"] == "ego" for k in keys)
pairs = [(k["recording_id"], k["anchor_us"]) for k in keys]
assert len(set(pairs)) == len(pairs)
bindings = dict(files=paths, scene_root=args["--scene-root"],
                formal_sha256=actual, formal_windows=len(keys), python=variables["PY"],
                cl131_code=variables["C"]+"/code",
                a1=json.loads((cl149 / "results/A1_REHEARSAL.json").read_bytes())["identities_sha256"])
encode = lambda obj: base64.b64encode(zlib.compress(json.dumps(obj).encode())).decode()
template = (task / "exec/s03_check_241.py").read_text(encoding="utf-8")
with (task / "records/S03_INPUTS.json").open("x", encoding="utf-8") as f:
    json.dump(bindings, f, indent=2)
with (task / "records/S03_INPUTS_241.sh").open("x", encoding="utf-8", newline="\n") as f:
    f.write("nvidia-smi -L\nset -eu\n/usr/bin/python3 -IB - <<'CL812'\n")
    f.write("PACKED_BINDINGS = "+repr(encode(bindings))+"\nPACKED_KEYS = "+repr(encode(pairs))+"\n")
    f.write(template+"\nCL812\n")
