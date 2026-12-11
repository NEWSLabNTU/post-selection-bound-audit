"""Compare retained fixture evidence offline. No production entry or dataset imports."""
import ast
import hashlib
import json
from check_inputs import TASK, NEW, REC, sha, textlines, equality


def load(p):
    return json.loads(p.read_bytes())


def canonical(x):
    return (json.dumps(x, ensure_ascii=False, sort_keys=True, allow_nan=False, indent=2) + "\n").encode("utf-8")


def main():
    cand = NEW.parent
    f1 = TASK / "amendment04_revision10_cl822_small" / "local_F1"
    prefix = f1 / "task" / "truth_run_01"
    cases = f1 / "records"
    s3 = TASK / "s3cl822"
    digest = lambda b: hashlib.sha256(b).hexdigest()
    with (REC / "checks.txt").open("x",encoding="utf-8") as log:
        manifest = {name: value for value, name in (r.split("  ",1) for r in textlines(cand/"CANDIDATE_SHA256SUMS.txt"))}
        observed = {r.split()[1]:r.split()[-1] for r in textlines(REC/"step0.txt") if r.startswith("member ")}
        equality(log, "manifest all members match tree", observed, manifest)
        equality(log, "unit plan digest in receipt", sha(cand/"UNIT_PLAN.txt").upper() in (cand/"UNIT_PLAN_RECEIPT.txt").read_text(encoding="utf-8-sig",errors="replace").replace("\x00","").upper(), True)
        result = load(cases / "CL822_RESULT.json")
        snap = load(cases / "snapshot_0020.json")
        envelope = snap["receipts"][0]["receipt"]
        published = envelope["payload"]
        equality(log, "F1 parent completed/exit", [published["role"],published["status"],published["child_exitcode"]], ["A1","completed",1])
        equality(log, "F1 journal digest",digest(canonical(published)),envelope["payload_sha256"])
        original = {k:v for k,v in published.items() if k!="child_exitcode"}
        equality(log, "F1 removing exactly exitcode reproduces child actual bytes digest",digest(canonical(original)),result["fault"]["disk_sha256"])
        equality(log, "F1 published and original dictionaries equal",published == original,False)
        equality(log, "F1 publication hash",load(prefix/"publication.json")["sha256"],sha(prefix/"REPORT_CL286.md"))
        equality(log, "F1 recorded spawns",result["spawns"],["A1","A2","A3"]+[r+str(i) for i in range(1,7) for r in ("B","C")])
        f2 = load(s3/"run_records"/"F2ab_verified.json")
        equality(log,"F2b guard", "line 329, in continuation_eligible" in f2["remote_denial"], True)
        equality(log,"F2b spawns",f2["spawns"],["A1"])
        recv = load(s3/"run_records"/"F2c_verified.json")
        equality(log,"F2c changed count",recv["observed"]["changed_bytes"],1)
        # The fault log's restored_sha is reconstructed from the envelope, not a repair to disk.
        equality(log,"F2c distinct bytes",recv["restored_sha256"]!=recv["observed"]["disk_sha256"],True)
        cfg=load(NEW/"config.json")
        rows=[json.loads(r.split(" ",1)[1]) for r in (s.lstrip() for s in textlines(REC/"C24.txt"))]
        # Strip line numbers by splitting on whitespace for robustness.
        for seed in ("20261006","20261007","20261008"):
            values={row["check"]:row["observed"] for row in rows if row["seed"]==seed}
            wanted=dict(windows_sha256=cfg["input_sha256"][seed]["windows"],windows_header_has_best_swap=True,
                        actions_header_has_o_slot=True,windows=cfg["windows"],replaceable=cfg["replaceable"],unscorable=0)
            wanted.update({"invalid_"+k:0 for k in ("L_w","n_occ","best_swap","J_S0_mm","H_w_mm")})
            equality(log,"table "+seed,values,wanted)
        roles = textlines(NEW/"cl286_roles.py")
        fn=next(n for n in ast.walk(ast.parse("\n".join(roles))) if isinstance(n,ast.FunctionDef) and n.name=="search")
        for node in ast.walk(fn):
            if isinstance(node,ast.Call) and isinstance(node.func,ast.Name) and node.func.id in {"int","float"}:
                print("search cast",node.lineno,ast.unparse(node),file=log)
        print("RESULT: PASS",file=log)
    with (REC/"adjacent_lines.txt").open("x",encoding="utf-8") as log:
        for name, path, spans in [
            ("controller",NEW/"cl286_controller.py",[(96,122),(125,186),(465,507),(631,648)]),
            ("roles",NEW/"cl286_roles.py",[(54,61),(75,86),(193,236)]),
            ("S3 checker",s3/"check.py",[(1,12)]),("S3 run",s3/"run_s3.py",[(1,400)]),
            ("S3 fault",s3/"p14_small_payload_cl562"/"cl822_fault.py",[(1,25)]),
            ("F1 publication",prefix/"publication.json",[(1,5)]),
            ("N conditional",TASK.parent/"GATE_CL286_N_FINAL_R1_CONDITIONAL.md",[(5,11)])]:
            for i, line in enumerate(textlines(path),1):
                if any(a<=i<=b for a,b in spans):
                    print(name,i,line,file=log)
    print("Static evidence checks passed.")


if __name__=="__main__":
    main()
