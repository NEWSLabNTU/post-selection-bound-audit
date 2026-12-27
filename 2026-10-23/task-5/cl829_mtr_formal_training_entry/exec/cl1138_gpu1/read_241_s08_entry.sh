# CL1154 section 2, reading only (READ /home/thsxw/mtr_formal_241): does the entry package of seed 06 on 241 hold the files bound by the configuration of seed 08, and are the two configurations bound to the same environment?
/usr/bin/python3 -I -S -B - <<'PY'
import hashlib, json
from pathlib import Path
M = Path("/home/thsxw/mtr_formal_241")
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
C = {"06": M / "evo_nas_cuda_recovery16/MTR_WOMD_S20261006_NAS.json", "07": M / "evo_nas_s07_a0008/MTR_WOMD_S20261007_NAS.json", "08": M / "evo_nas_s08_a0004/MTR_WOMD_S20261008_NAS.json"}
v = {}
for s, p in C.items():
    d = json.loads(p.read_bytes())
    f = {k: x["value"] for k, x in d["fields"].items() if isinstance(x, dict) and "value" in x}
    v[s] = {"interpreter": f.get("interpreter_path"), "unitraj_root": f.get("unitraj_root"), "purelib": d["mtr"]["extra_purelib"], "anchors": d["mtr"]["anchors"], "entry": f.get("entry_code_sha256"), "required_env": f.get("required_process_env")}
    print("CONFIG", s, sha(p), v[s]["interpreter"], v[s]["unitraj_root"], json.dumps(v[s]["anchors"]), "entry files", len(v[s]["entry"] or {}))
for s in ("07", "08"):
    print("SAME_AS_06", s, json.dumps({k: v[s][k] == v["06"][k] for k in v[s]}))
for e in (M / "evo_nas_cuda_recovery16/entry_evo", M / "evo_nas_s08_a0004/entry_evo", M / "evo_nas_s07_a0008/entry_evo"):
    for s in ("06", "07", "08"):
        print("ENTRY", e.parent.name, "holds the files bound for", s, e.is_dir() and {n: (e / n).is_file() and sha(e / n) == d for n, d in v[s]["entry"].items()} == {n: True for n in v[s]["entry"]})
print("DIFFERENT_ENTRY", sorted(n for n in set(v["06"]["entry"]) | set(v["08"]["entry"]) if v["06"]["entry"].get(n) != v["08"]["entry"].get(n)))
PY
echo "READ_END $(date -Iseconds)"
