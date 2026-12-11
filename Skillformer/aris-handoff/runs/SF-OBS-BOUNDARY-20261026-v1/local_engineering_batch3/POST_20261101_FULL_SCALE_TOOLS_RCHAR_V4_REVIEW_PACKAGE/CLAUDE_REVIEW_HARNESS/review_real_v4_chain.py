"""One-off reviewer harness, synthetic only: worker v12 -> real supervisor v10 -> stub extractor -> real receipt v4.  Writes only to a temp dir."""
import json, shutil, sys, tempfile, traceback
from pathlib import Path
TOOLS = Path("/mnt/d/Codex/Skillformer/aris-handoff/tools")
sys.path.insert(0, str(TOOLS))
import formal_rchar_formula_v4 as formula
import formal_scaleout_remote_worker_v12 as worker
import formal_parent_receipt_v3 as rv3
import test_formal_scaleout_remote_worker_v11 as fx
import test_formal_scaleout_worker_v11_real_chain as chain
import test_formal_scaleout_worker_v11_real_receipt as real
for m in (fx, chain, real):
    m.target = worker
chain.SUPERVISOR = TOOLS / "proc_io_supervisor_v9.py"
def run(role):
    with tempfile.TemporaryDirectory() as root:
        f = real.RealReceiptFixture(root, role=role)
        tools = f.work / "tools"
        for name in ("proc_io_supervisor_v10.py", "proc_io_supervisor_v9.py", "formal_rchar_formula_v4.py", "formal_parent_receipt_v4.py"):
            shutil.copy2(str(TOOLS / name), str(tools / name))
        shutil.copy2(str(TOOLS / "formal_parent_receipt_v3.py"), str(f.receipt_tool))  # the sibling v3
        for name in ("formal_parent_receipt_v2.py",):
            if (TOOLS / name).exists():
                shutil.copy2(str(TOOLS / name), str(tools / name))
        f.supervisor = tools / "proc_io_supervisor_v10.py"
        f.receipt_tool = tools / "formal_parent_receipt_v4.py"
        f.limits["rchar_limit"] = formula.rchar_limit_bytes(f.limits["shard_bytes"], f.limits["map_bytes"], f.limits["max_records"])
        f.request["expected_limits"] = dict(f.limits)
        f.request["supervisor_tool"] = fx.pin(f.supervisor)
        f.request["parent_receipt_tool"] = fx.pin(f.receipt_tool)
        f.request["extraction_argv"] = worker.expected_extraction_argv(f.request, f.limits, f.work.resolve(), f.attempt.resolve(), f.role_dir.resolve(), f.request["evidence"])
        f.rewrite()
        old = worker._v11.WORK_ROOT
        worker._v11.WORK_ROOT = str(f.work.resolve())
        try:
            res = f.run_real()
        finally:
            worker._v11.WORK_ROOT = old
        r = json.loads((f.attempt / "parent_receipt.json").read_bytes())
        sup = json.loads((f.attempt / "supervisor_receipt.json").read_bytes()) if (f.attempt / "supervisor_receipt.json").exists() else None
        print(role, "status", res["status"], "receipt", r["status"], "limits keys", sorted(r["limits"]), "rchar eq", r["limits"]["rchar"] == f.limits["rchar_limit"], "formula", r.get("rchar_formula"))
        print("   canonical", rv3.canonical(r) == (f.attempt / "parent_receipt.json").read_bytes(), "load_receipt ok", bool(rv3.load_receipt(str(f.attempt / "parent_receipt.json"), rv3.digest((f.attempt / "parent_receipt.json").read_bytes()))))
        print("   sup schema", (sup or {}).get("schema"), (sup or {}).get("max_records"), "worker sha is v12", res["worker_sha256"] == worker.sha256_file(worker.__file__), "attempt files", sorted(p.name for p in f.attempt.iterdir())[:14])
for role in ("D0", "A"):
    try:
        run(role)
    except Exception:
        print(role, "FAILED"); traceback.print_exc()
