from fixture import h,r,l,seeds
import projected,json
folder=h.H/"records/try02"
cfg=json.loads((folder/"DenseTNT.json").read_bytes())
p=folder/"DenseTNT-result"/str(seeds[0])
prior=h.code()
projected.PS.load_core()
live=h.code()
print("initial code equals config",prior==cfg["code"],"after lazy imports",live==cfg["code"])
print("added",set(live)-set(prior))
print("policy paths",__import__("policies").core.__file__,__import__("policies").fx.__file__)
print("raw seed",p)
z=json.loads((p/"seed.json").read_bytes())
print("profile count",len(z["profiles"]),"gate",z["gate"],"status",z["projection"]["status"])
print("keys",[(x["F0-29"]["S_action"],x["F0-29"]["W2"]) for x in map(json.loads,(p/"actions.jsonl").read_bytes().splitlines())])
