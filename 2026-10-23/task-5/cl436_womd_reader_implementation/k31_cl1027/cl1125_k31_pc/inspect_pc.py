import json
from pathlib import Path
p=Path(__file__).parent/"records/try01/h0.jsonl"
with p.open() as f:
    for i in (0,1):
        x=json.loads(next(f))
        print(x["id"],"speed",repr(x["speed"]),"anchor",x["history"]["s0_obj_trajs"][0][20][35:37],"context",x["context"])
