"""PC-only static provenance. No numerical result, runtime member, or server I/O."""
import sys
from pathlib import Path
from hashlib import sha256
import json
import ast
import re

here = Path(__file__)
def check(s, got, expected=True):
    print(s, "observed", got, "expected", expected, flush=True)
    if got != expected:
        raise ValueError(s)
def pinned(path,expected):
    raw = Path(path).read_bytes()
    check(path,sha256(raw).hexdigest(),expected)
    return raw.decode("utf-8-sig")
check("self",sha256(here.read_bytes()).hexdigest(),sys.argv[1])
base = "cl436_womd_reader_implementation/s12/records/"
ab = base + "p12_29h/"
j = ab+"fit_h/29i/29j/"
doc = pinned(j+"HANDOFF_AB_FIXED_29J.md","36ed61218e2ae4b8881c80e39a3a42c8aa2c65b9afea10ad2230e21ea6409c64")
receipt = pinned(j+"CLAIMS_HANDOFF_AB_FIXED_29J.txt","df719796e89190da97483ed3803f73202a74b21868420fc142b5928db4701d66").splitlines()
check("filled",receipt[1],"draft sha256 after fill: 36ed61218e2ae4b8881c80e39a3a42c8aa2c65b9afea10ad2230e21ea6409c64")
check("claims",receipt[-1],"RESULT: PASS")
rules = pinned("cl_mainline_coord_resume_20261226/takeover/records/owner_29k.json","d71214c20a86139a0b73eda26b78e827433fad3a6558225b796c2f2967587d9f")
check("owner","先跑一格" in rules)
cfg=json.loads(pinned(base+"cl436_formal_presign/issued_20261206/config.json","1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1"))
manifest=json.loads(pinned(base+"cl436_formal_presign/issued_20261206/CODE_MANIFEST.json","c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987"))
ledger=pinned(base+"cl885_candidate_and_A/candidate/dev35/cl131/ledger.py","45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5")
check("first-read source ledger",manifest["files"]["cl131/ledger.py"] == sha256((Path(base)/"cl885_candidate_and_A/candidate/dev35/cl131/ledger.py").read_bytes()).hexdigest())
f="cl250_womd_eval_ledger_forward/"
prep=pinned(f+"prepare_inputs_cl250.py","9265474637ccda3cdd702de644c0b7108b54938a7cdd481488cc7f194c738da4")
phase=pinned(f+"REPORT_CL250_PHASE_B.md","2f6c753a09625a085ff405bc6173f2cc6ed1142136ac9703791b1bf4d9d1f958").splitlines()
seed3=pinned(f+"REPORT_CL250_SEED3.md","b7226958c4ff6e08f40595b324c80a7ca354df6075c5206e5215149417a40ec8").splitlines()
def closed_dict(code, lineno, expected):
    calls=[x for x in ast.walk(ast.parse(code)) if isinstance(x,ast.Call) and x.lineno==lineno and isinstance(x.func,ast.Name) and x.func.id=="dict"]
    check("dict at "+str(lineno), len(calls),1)
    check("forbid unpack",len(calls[0].args),0)
    check("fields", [x.arg for x in calls[0].keywords],expected.split())
closed_dict(prep,194,"window_id scenario_id superset_index status meta_file npz_file meta_sha256 npz_sha256 native deletion replacement order")
check("cache identity by report",all(cfg["cache"]["index_sha256"] in row for row in [phase[4],seed3[447]]))
check("first two sealed output format check","11,716" in phase[49] and "输出字段集合" in phase[49])
check("third closed output format check","5,858" in seed3[121] and "字段集合" in seed3[121])
check("first two not resumed","续跑窗口数为 0" in phase[47])
check("third not resumed","续跑窗口数 | 0 | 0" in seed3[134])
for name,h,lineno in (("r3","c293f2506615cf7721044a24b84f471290d1d5744ebaa98bbfb07644444e0d21",213),("s3","1ba435b13441ab0a93792f1731942d6863289211609dcecbd564e5f48dc53b07",212)):
    source=pinned(f+"forward_cl250_"+name+".py",h)
    check(name+" tools assertion",source.splitlines()[lineno-1].strip(),"assert tools_sha256() == '914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26'")
    closed_dict(source,142,"seed store gpu device checkpoint batch_size cache_index_sha256 tools_sha256 matmul_precision deterministic")
    check(name+" tools header","tools_sha256=tools_sha256()" in source.splitlines()[143])
    closed_dict(source,185,"scenario_id superset_index slot_ids candidate_ids action_ids order_slots")
    closed_dict(source,189,"scenario_id superset_index file sha256 actions")
for seed,r,lines in [("20261006",phase,(54,56,50)),("20261007",phase,(55,57,50)),("20261008",seed3,(180,181,182))]:
    for role,n in zip(("index","header","identities"),lines):
        check(seed+" "+role,cfg["ledgers"][seed][role+"_sha256"] in r[n-1])
port="cl279_womd_analysis_port/"
writer=pinned(port+"port/adapters.py","3e3383f56c7bec8f6c9d7f9d8b02c2e69d5b063ec130808bd0b1107dc1b5e481")
hist=pinned(port+"REPORT_CL279.md","a4f7502ac9e4169bd1f96a0159868a0c5bc46f88a1d639563f47c76ec93fc142").splitlines()
check("cache and history same",cfg["cache"]["index_sha256"] in writer.splitlines()[31])
for k,n in (("folds",31),("history",32),("s0_features/20261006",33),("s0_features/20261007",34)):
    ent=cfg
    for part in k.split("/"):
        ent=ent[part]
    check(k, ent[1] in hist[n-1] and ent[1]==manifest["inputs"]["/"+k])
check("08 pointer only",cfg["s0_features"]["20261008"][1] ==manifest["inputs"]["/s0_features/20261008"])
check("self after",sha256(here.read_bytes()).hexdigest(),sys.argv[1])
print("PASS static provenance only. No site verification or permission inferred.")
