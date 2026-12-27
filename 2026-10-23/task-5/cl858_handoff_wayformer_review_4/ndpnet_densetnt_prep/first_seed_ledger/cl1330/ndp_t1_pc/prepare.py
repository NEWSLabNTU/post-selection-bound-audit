"""Assemble references and an unapplied NDP-only delta. No module under review is imported.
PC inputs are code, published digests and two administrative TSVs only.
"""
from pathlib import Path
import ast, csv, difflib, hashlib, io, json

here = Path(__file__).resolve().parent
root = here.parents[4]
pins = {}
def equal(label, got, expected):
    print(label, "observed", got, "expected", expected, flush=True)
    if got != expected:
        raise ValueError(label)

def read(name, expected):
    raw = (root/name).read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    equal(name, digest, expected)
    pins[name] = digest
    return raw.decode("utf8")

def rows(text):
    return list(csv.DictReader(io.StringIO(text), delimiter="\t"))

manifest = read("cl1330_keyan10/ndp/sources.sha256","ffb0bde2607a2fd738a18822cc8a5f9cf8a7e161c734a1026d43e2b7c3c80b8f")
sources = {}
for line in manifest.splitlines():
    digest, name = line.split("  ")
    # Exclude the historical simulation and K6 programs from the T1 dependency list.
    if Path(name).stem in {"same_pass","paper1309","gain20","tables21","paper23",
                           "paper_routes23","paper24","paper29","tables29","executed29","main","receive30"}:
        sources[Path(name).stem] = read(name, digest)
equal("T1 code members", len(sources), 12)
read("cl1303_keyan10_mainlines/womd/adapter_r3.py","f7084f43d4b397c3703cd4f47109c94baed00912e5d19859f92e98aeebc9ce58")
read("cl1302_keyan10_preparation/womd/reader/r9_input.py","421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb")
src = read((here/"receipt_args.py").relative_to(root).as_posix(),"1e00b43dd21f656d5c4bbb69f6b9d68b0df23edb92bcfa7c971534949d847946")
ast.parse(src)
binding = rows(read("cl1302_keyan10_preparation/womd/BINDINGS.tsv","d1b3a5441378bfd159d3101bb9775b651977bf9b7dae707a631ece385bf99b94"))
log = (here.parents[1]/"cl1169_export"/"ARRIVAL.tsv").relative_to(root).as_posix()
arrivals = rows(read(log,"04c7e7feff5c7ec684df786a1337a390a304ecfe867dc45c77433695a2ffc41b"))
equal("seed order", [b["seed"] for b in binding], ["20261006","20261007","20261008"])
equal("arrival entries",len(arrivals),6)
received = {x["file"]:x["observed"] for x in arrivals}
refs = {}
for b in binding:
    s = b["seed"]
    base = "ndpnet_"+s
    name = base+".manifest.json"
    equal(s+" payload",received[base+".bin"],b["payload"])
    ref = {k:b[k] for k in ("payload","checkpoint","accepted","S0_F0_sha")}
    ref.update(manifest=name,manifest_sha=received[name],readback_sha=b["excerpt_sha"])
    # CL1302 reader.py 11-17. Never substitute a transfer receipt for a seed excerpt.
    v = ["NDPNet",int(s),ref["payload"],ref["checkpoint"],ref["readback_sha"]]
    equal(s+" accepted",hashlib.sha256(json.dumps(v,ensure_ascii=False,sort_keys=True,allow_nan=False).encode()).hexdigest(),ref["accepted"])
    refs[s] = ref

base = sources["main"]
def change(text, old, new):
    equal("edit "+old.splitlines()[0],text.count(old),1)
    return text.replace(old,new)

# Keep the CL1329 T1 branch, runtime release checks and original reservations.
# Restore the NDP-only guards from CL1303, without adding a new scan or reader.
s = change(base, '    bound={Path(f).relative_to', '''    import adapter_r3
    files.append(adapter_r3.__file__)
    bound={Path(f).relative_to''')
s = change(s, '        summary=db.scan(roster,True,pin)', '''        if name=="NDPNet":
            summary=db.scan(roster,True,pin,actual_prepare=r.prepare_scene)
            need(summary==(3299254,3247,b["S0_F0_sha"]),"NDP S0/F0")
            need(identity([[m["id"],m["index_number"],m["lexical"]] for m in ordered])==cfg["order_sha"],"NDP order")
        else:
            summary=db.scan(roster,True,pin)''')
s = change(s, '    need(cfg["scope"]=="T1","T1 adapter only")', '''    need(cfg["scope"]=="T1" and cfg["model"]=="NDPNet" and cfg.get("review_only") is False,"NDP T1 only")''')
s = change(s, '    receive=runtime.paper_summary', '''    import adapter_r3
    adapter_r3.before(runtime,cfg,pin)
    need(runtime.verified_evidence(pin,cfg,stage="K6_pass") is True,"S5 measured evidence")
    need(set(cfg["training_status"])==set(map(str,SEEDS)),"training scope")
    receive=runtime.paper_summary''')
s = change(s, '                b["calibration"]=runtime.bound_table(cfg["train_sha"],cfg["model"],seed,db.checkpoint)', '''                status=cfg["training_status"][str(seed)]
                need(runtime.training_disposition(pin,seed,status) is True,"training disposition")
                if status=="available":
                    table=runtime.bound_table(cfg["train_sha"],cfg["model"],seed,db.checkpoint)
                    need(r.training(table,cfg["model"],seed,db.checkpoint) is not None,"training mismatch")
                    b["calibration"]=table
                else:
                    need(status in ("pending_absent","pending_invalid"),"no dummy calibration")
                    b["calibration"]=None''')
ast.parse(s)
print("AST parsed: receipt_args, unapplied NDP source. No import, test, deployment or activation.")
delta = "".join(difflib.unified_diff(base.splitlines(True),s.splitlines(True),"a/t1/main.py","b/t1/main.py"))
outputs = {"ledger_refs.json":json.dumps(refs,indent=2)+"\n","ndp_only.diff":delta,
           "inputs.sha256":"".join(h+"  "+n+"\n" for n,h in pins.items())}
for name, text in outputs.items():
    data = text.encode()
    with (here/name).open("xb") as f:
        f.write(data)
    print(name,hashlib.sha256(data).hexdigest())

