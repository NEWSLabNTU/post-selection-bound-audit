"""Read submission metadata only; expose referenced paths before source access."""
import json
import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from build_register import ROOT, OUT, Issue, guard, read_inputs

rows, _, issues, sessions = read_inputs(ROOT)
paths = {}
for r in rows:
    path = r["source_path"]
    if path not in paths:
        try:
            guard(ROOT,path)
            state = "admitted path"
        except Issue as e:
            state = e.kind
        paths[path] = state
result = {"sessions":sessions,"rows":len(rows),"references":paths,
          "formats":dict(Counter(r["locator_kind"] for r in rows))}
with (OUT/"records/B_admission.json").open("x",encoding="utf8") as f:
    json.dump(result,f,indent=2,ensure_ascii=False)
print(json.dumps(result,indent=2,ensure_ascii=False))

