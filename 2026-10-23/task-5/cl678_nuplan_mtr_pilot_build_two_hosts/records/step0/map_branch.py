import ast, base64, hashlib, json
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parents[2]
repo = root / "cl649_three_model_tech_survey/repos/UniTraj/unitraj"
receipt = root / "cl471_wayformer_training/remote/ssh142_log/0158_10.2.15.142/stdout.txt"
rows = receipt.read_text(encoding="utf8").splitlines()
def evidence(key, name):
    return next(v for line in rows if line.startswith(key+" ") for v in [json.loads(line.partition(" ")[2])] if v["path"]==name)
def sha(data):
    return hashlib.sha256(data).hexdigest()
name="unitraj/datasets/base_dataset.py"
historic=base64.b64decode(evidence("FIXTURE", name)["bytes_b64"],validate=True)
print("142 historical source observed",sha(historic),"receipt",evidence("SHA",name)["sha256"])
assert sha(historic)==evidence("SHA",name)["sha256"]
for rel in ("configs/method/MTR.yaml","datasets/MTR_dataset.py"):
    actual=sha((repo/rel).read_bytes())
    expected=evidence("SHA","unitraj/"+rel)["sha256"]
    print(rel,"upstream bytes",actual,"142 historical",expected)
settings=(repo/"configs/method/MTR.yaml").read_text().splitlines()
print("MTR config",next(s for s in settings if s.startswith("manually_split_lane:")))
for label,data in [("upstream",(repo/"datasets/base_dataset.py").read_bytes()),("142 historical",historic)]:
    tree=ast.parse(data)
    lines=data.decode().splitlines()
    branch=next(n for n in ast.walk(tree) if isinstance(n,ast.If) and ast.unparse(n.test)=="self.config.manually_split_lane")
    print(label,"selector",branch.lineno,ast.unparse(branch))
    for method in ("get_manually_split_map_data","get_map_data"):
        fn=next(n for n in ast.walk(tree) if isinstance(n,ast.FunctionDef) and n.name==method)
        strings={n.value for n in ast.walk(fn) if isinstance(n,ast.Constant) and isinstance(n.value,str)}
        print(label,method,fn.lineno,fn.end_lineno,"map_range config key", "map_range" in strings,"max_num_roads key","max_num_roads" in strings)
        for num in range(fn.lineno,fn.end_lineno+1):
            if any(p in lines[num-1] for p in ("topk_idxs =","in_range_mask =","range(0, len(polyline_list[k])")):
                print(num,lines[num-1].strip())
