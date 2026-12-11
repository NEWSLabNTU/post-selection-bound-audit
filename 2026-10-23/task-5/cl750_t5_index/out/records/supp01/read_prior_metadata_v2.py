"""First-round metadata only, before either reconstruction."""
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
here=Path(__file__).resolve().parent
out=here.parents[1]
base=out.parents[1]
tops={p.name for p in base.iterdir() if p.is_dir() and re.search(r"_s$|judg",p.name,re.I)}
rows=defaultdict(Counter)
dirs=Counter()
n=mir=0
with (out/"INVENTORY.csv").open(encoding="utf-8-sig",newline="") as f:
    for r in csv.DictReader(f):
        n+=1
        parts=r["相对路径"].split("\\")
        mir+=bool({"task-5",".git"}.intersection(x.casefold() for x in parts[:-1]))
        if len(parts)<2: continue
        top=parts[0];dirs[top]+=1
        if top in tops:
            rows[top]["prior_inventory"]+=1
            if re.fullmatch(r"[0-9a-f]{64}",r["SHA-256"]): rows[top]["prior_hashed"]+=1
csv.field_size_limit(268435456)
with (out/"CATALOG.csv").open(encoding="utf-8-sig",newline="") as f:
    rd=csv.reader(line.replace(chr(0), chr(0xfffd)) for line in f); idx=next(rd).index("相对路径")
    for row in rd:
        top=row[idx].split("\\",1)[0]
        if top in tops: rows[top]["prior_catalog"]+=1
for t in tops:
    rows[t].update({"prior_inventory":0,"prior_hashed":0,"prior_catalog":0})
small=[n for n in dirs.values() if n<=200]
data={"prior_rows":n,"prior_nested_task5_or_git":mir,"small_top_count":len(small),"small_top_files":sum(small),"prior_access_by_dir":dict(sorted(rows.items()))}
with (here/"prior_metadata.json").open("x",encoding="utf-8") as f: json.dump(data,f,indent=2,ensure_ascii=False)
print(json.dumps(data,ensure_ascii=False))

