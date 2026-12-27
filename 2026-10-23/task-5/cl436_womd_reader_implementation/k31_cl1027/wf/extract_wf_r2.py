"""Read only selected local source lines. No model imports or network access."""
from pathlib import Path
import json
from hashlib import sha256

root = Path(__file__).resolve().parents[3]
p = root / "cl992_wayformer_womd_training_package/s3_exec"
base = p / "p6_p7_cl1020"
g = base / "code/p7g"
c = g / "cl807_wayformer_noise_production/code"
dev = root / "cl436_womd_reader_implementation/s12/records"
d = dev / "cl885_candidate_and_A/candidate/dev35/womdr"
mod = root / "cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md"
evidence = [
    (p/"p5_phase_a_cl1014/scripts/p5code_r2/unitraj_copy/unitraj/datasets/base_dataset.py","584-599 688-699"),
    (g/"ref_xy30.py","135 158 176"),
    (mod,"1 14-19 25-32 41-45 52-71 78-86 137-147 155-167"),
    (g/"wfledger/history.py","10-15 19-22 36-38 55-84"),
    (g/"wfledger/ledger.py","28-70 92-104"),
    (g/"wfledger/adapter.py","46-57 117-122"),
    (g/"action_ledger.py","101-116 151-169"),
    (g/"noise_wf.py","69-76 178-196 229-265"),
    (g/"noise_r30.py","1-9"),
    (c/"cl807_artifacts.py","40-81 139-159 176-197"),
    (c/"cl807_forward.py","14-16 95-113 122-142 171-194"),
    (c/"cl807_frozen.py","38-44"),
    (g/"cl286_noise_controls_execution/stageB/code/cl286_forward.py","32-33 104-113"),
    (base/"code/p5x/build_candidates_wf.py","52-95 105-140 162-165 192-217 236-252"),
    (p/"p5_phase_b_cl1014/code/build_eval_wf_b.py","74-116"),
    (p/"p5_phase_b_cl1014/code/plan_B.json","4-10"),
    (d/"inputs.py","14 40-48 71-113"),
    (d/"seed_main.py","240-254"),
    (d/"provider.py","81-112 283-297"),
    (d/"joint_main.py","304-306"),
    (d/"items18.py","75-89"),
    (d/"scoring.py","33-38 62-66"),
    (dev/"cl436_formal_presign/REPORT_CL436_FORMAL_TERMINAL_241.md","14-15"),
]
for path, specs in evidence:
    data=path.read_bytes()
    print("PREMISE",path.relative_to(root),sha256(data).hexdigest())
    rows=data.decode("utf-8-sig").splitlines()
    for spec in specs.split():
        a,b=map(int,(spec+"-"+spec).split("-")[:2])
        for n in range(a,b+1):
            if n <= len(rows):
                print(n,rows[n-1])
            else:
                print(n, 'past EOF, source length', len(rows))
with (base/"records/BUILD_P5X_console.txt").open(encoding="utf-8-sig") as f:
    for _ in range(18):
        receipt=next(f)
print("PREMISE P5X line 18",receipt.strip())
r=json.loads(receipt.split("BUILD_DONE ")[1])
config=dev/"cl436_formal_evo_short/readback_5935/FORMAL_CONFIG.json"
source=config.read_text("utf-8-sig")
wf_hash=r["bindings"]["window_manifest_sha256"]
print("PREMISE",config.relative_to(root),sha256(config.read_bytes()).hexdigest())
print("expected from P5X",wf_hash,"observed occurrences in formal config",source.count(wf_hash))
print("observed",r["actions"],"expected decomposition S0,D,R",r["windows"],r["actions"]-r["windows"]-31*r["candidates"],31*r["candidates"])
print("observed cl787 stored arrays and action keys above; expected from dev35 original inputs.py lines 14 and 98 above")
