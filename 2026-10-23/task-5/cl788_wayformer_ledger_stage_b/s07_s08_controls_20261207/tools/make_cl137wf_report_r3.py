#!/usr/bin/env python3
"""Write the supplement 01 section 2 report (seed-07 in-place writeback comparison) (r3).

r3 (supersedes r2): the copy-verification sentence keeps its tag before the semicolon split
(r2 draft refused by the v6 gate, line 30). No other change.

r2 (supersedes r1): the per-slot sentence is computed from the receipt; r1 said slots 1-12
all had every action over tolerance, which is false for slots 6 and 9 (draft withdrawn on
self-review, before any gate run). No other change.

Numbers come from the run's CL137WF_RECEIPT.json, the independent check record and
the raw outputs; claim rows are self-checked. Exclusive create.

Usage: python -I -B make_cl137wf_report_r3.py --t5 T5
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_control_receipts_r2 import Claims, esc, hm, load, sha_file  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--t5", required=True)
    a = ap.parse_args()
    t5 = Path(a.t5)
    base = t5 / "cl788_wayformer_ledger_stage_b" / "s07_s08_controls_20261207"
    cw = base / "cl137wf"
    rec = cw / "records"
    run = rec / "run_01" / "run"
    exe = rec / "run_01" / "execution"
    cl807 = t5 / "cl807_wayformer_noise_production"
    target = base / "REPORT_CL137WF_S07_WRITEBACK_20261207.md"
    if target.exists():
        raise SystemExit(f"refused: {target} exists")

    r = load(run / "CL137WF_RECEIPT.json")
    chk = load(rec / "CHECK_RUN_02.json")
    term = load(exe / "TERMINAL.json")
    rl = load(exe / "run_LAUNCH.json")
    rx = load(exe / "run_EXIT.json")
    plan = load(rec / "plan_01" / "PLAN.json")
    if chk["passed"] != chk["total"] or chk["recomputed_summary"] != r["summary"]:
        raise SystemExit("independent check did not pass or differs from the receipt")
    if rx["exit_code"] != 0 or term["exit_code"] != 0:
        raise SystemExit("an exit code is not 0")
    s = r["summary"]
    al = s["all"]
    wa = s["worst_action"]

    c = Claims(t5)
    REC = c.sha(run / "CL137WF_RECEIPT.json")
    CHK = c.sha(rec / "CHECK_RUN_02.json")
    CHKO = c.out(rec / "CHECK_RUN_02_OUTPUT.txt", r"^CHECK_CL137WF_RECEIPT 14/14 ")
    SUPP = c.sha(cl807 / "SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md")
    SUPPL = c.line(cl807 / "SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md", 31,
                   "The result is recorded whatever it is, and the main line stays compaction")
    SIG = c.sha(cl807 / "records" / "OWNER_SIGNATURE_S07_RELEASE_R2_20261207_1353.txt")
    PLANDOC = c.sha(base / "ACCEPTANCE_PLAN_S07_S08_CONTROLS_r1.md")
    ALLV = c.out(run / "CL137WF_RECEIPT.json",
                 esc('"status":"outside_tolerance","summary":{"all":{"actions":%d,"max_abs_prob":%r,' % (al["actions"], al["max_abs_prob"]))
                 + ".*" + esc('"max_euclid_30":%r,' % al["max_euclid_30"]) + ".*"
                 + esc('"over_tolerance":%d,"top1_changes":%d}' % (al["over_tolerance"], al["top1_changes"])))
    WAV = c.out(run / "CL137WF_RECEIPT.json",
                esc('"worst_action":{"L_w":%d,"i_index":%d,' % (wa["L_w"], wa["i_index"])) + ".*"
                + esc('"o_slot":%d,"window_id":"%s"' % (wa["o_slot"], wa["window_id"])))
    s31 = s["by_slot"]["31"]
    S31 = c.out(run / "CL137WF_RECEIPT.json",
                esc('"31":{"actions":%d,' % s31["actions"]) + ".*?"
                + esc('"max_euclid_30":%r,' % s31["max_euclid_30"]) + ".*?"
                + esc('"over_tolerance":%d,"top1_changes":%d}' % (s31["over_tolerance"], s31["top1_changes"])))
    LSI = c.out(run / "CL137WF_RECEIPT.json", esc('"last_slot_identical_inputs":%d,' % r["last_slot_identical_inputs"]))
    TOL = c.out(run / "CL137WF_RECEIPT.json", esc('"frames":30,"tolerance_m":0.001,'))
    LR = rec / "LAUNCH_CL137WF_A1_RAW.txt"
    A1 = c.out(LR, r"^A1_VERDICT OK$")
    A1J = c.out(LR, esc('A1_ADMISSION {"at": "2026-12-07T14:35:08+08:00", "chain_exit": "0", "cl807_processes": [],'))
    EXL = c.out(LR, esc('CL137WF_EXIT {"at": "%s", "exit_code": 0, "mode": "run",' % rx["at"]))
    TERML = c.out(LR, esc('CL137WF_TERMINAL {"at": "%s", "exit_code": 0,' % term["at"]))
    SSH = c.out(LR, r"^\[ssh_log\] #2292 host=10\.2\.15\.142 rc=0$")
    LOADED = c.sha(run / "LOADED.json")
    CKV = c.out(run / "CL137WF_RECEIPT.json", esc('"checkpoint_sha256":"%s"' % r["model"]["checkpoint_sha256"]))
    PLANJ = c.sha(rec / "plan_01" / "PLAN.json")
    PTOT = c.out(rec / "plan_01" / "PLAN.json", esc('"total_replacements":%d,' % plan["total_replacements"]))
    FIX = c.out(base / "records" / "C2_CL137WF_FIXTURES_OUTPUT.txt", r"^RESULT: PASS$")
    FIXW1 = c.out(base / "records" / "C2_CL137WF_FIXTURES_OUTPUT.txt",
                  r"^PASS must-fail in-place differs from S0 outside the replaced slot")
    FIXW2 = c.out(base / "records" / "C2_CL137WF_FIXTURES_OUTPUT.txt",
                  r"^PASS must-fail window whose replacement count differs from the ledger")
    CODE = c.sha(cw / "cl137wf_s07.py")
    FWD = c.out(rec / "CHECK_RUN_02_OUTPUT.txt", esc('"forward_events": 1165'))
    C3 = c.out(rec / "CHECK_RUN_02_OUTPUT.txt", r"^PASS C3 row count .*\"rows\": 143158")
    C9 = c.out(rec / "CHECK_RUN_02_OUTPUT.txt", r"^PASS C9 summary recomputed from ACTIONS\.jsonl equals the receipt")
    N12 = c.out(rec / "CHECK_RUN_02_OUTPUT.txt", r"^PASS N[12] must fail", 2)
    VER = c.out(rec / "VERIFY_RUN_01_OUTPUT.txt", r"^VERIFY_CL137WF_COPIES all_match 15 copies; 100 npz kept on 142")
    INV = c.sha(rec / "READ_RUN_01_RAW.txt")
    SFTP = c.out(rec / "READ_RUN_01_SFTP_RAW.txt", r"^rc=0$")
    STEP1 = c.sha(base / "records" / "STEP1_SUMMARY.json")
    PL = cl807 / "records" / "CL807_S07_PRODUCTION_LAUNCH_RAW.txt"
    PSUB = c.out(PL, esc('"at": "2026-12-07T14:44:45.730+08:00"'))

    L = []
    w = L.append
    w("# Seed 20261007 in-place writeback comparison (CL137 port to Wayformer) — supplement 01 section 2 report")
    w(f"Tier 2 - if this is wrong, the seed-07 record of whether in-place writeback and compaction agree is wrong; the compacted main line does not depend on it, and the run can be repeated in about 8 minutes {SUPP}")
    w("Action: none")
    w("Written {{NOW}} (Taipei time), session 「CL462 接续」 (executor).")
    w("")
    w(f"**Recorded as found: status outside_tolerance; {al['over_tolerance']} of {al['actions']} in-place actions are over tolerance, with {al['top1_changes']} Top-1 changes** {ALLV}{REC}.")
    w(f"Tolerance: Euclidean distance of at most 1e-3 m over the first 30 frames and all six modes, and the same Top-1 {TOL}.")
    w(f"The largest first-30-frame difference is {al['max_euclid_30']} m and the largest probability difference is {al['max_abs_prob']} {ALLV}.")
    w(f"The worst action is slot {wa['o_slot']}, candidate index {wa['i_index']}, in window prefix {wa['window_id'][:12]} with L_w {wa['L_w']} {WAV}.")
    w(f"Slot 31, where the in-place input is byte-identical to the compacted one, has {s31['over_tolerance']} of {s31['actions']} actions over tolerance, largest difference {s31['max_euclid_30']} m {S31}{LSI}.")
    w(f"Per supplement 01 section 2 the result is recorded whatever it is, and the registered main line stays compaction {SUPPL}.")
    w(f"The run passed every one of its own checks, so nothing here holds 07 production, which was submitted after this run in the owner's order {CHKO}{SIG}{PSUB}.")
    w("")
    w("## Run")
    w("")
    w(f"Row A1 was read at 14:35:08: 08 chain exit 0, no CL807 process on the MIG, verdict OK {A1J}{A1}{PLANDOC}.")
    w(f"The child ran {hm(rl['at'])}–{hm(rx['at'])} and exited 0; the parent exited 0 at {hm(term['at'])}, ssh log #2292 {EXL}{TERML}{SSH}.")
    w(f"The model is the seed-07 epoch-150 checkpoint {r['model']['checkpoint_sha256'][:8]}, equal to the ledger header and the model check (row W4) {CKV}{LOADED}{STEP1}.")
    w(f"The CPU plan pass ({hm(plan['at'])}) counted {plan['total_replacements']} replacements on the 100 speed-list windows, equal to step 1 (row W2), and checked the ledger's compacted-input digests against this cache (row W3) {PTOT}{PLANJ}.")
    w(f"Every in-place input was checked against S0 outside the replaced slot before its forward (row W1) {CODE}{FIXW1}.")
    w(f"The fixture cases for W1–W3, with their must-fail cases, passed before the run {FIX}{FIXW2}.")
    w(f"Each in-place input was forwarded once, per window in ledger action order at offsets of 128, in 1165 forwards {FWD}.")
    w("")
    w("## Independent check and copies")
    w("")
    w(f"check_cl137wf_receipt_r2.py passed 14 of 14 checks on the PC copies {CHKO}{CHK}.")
    w(f"It found {al['actions']} rows {C3}, recomputed the overall, per-slot and worst-action summary from ACTIONS.jsonl and found it equal to the receipt {C9}.")
    w(f"Its two must-fail cases (one difference raised by 1e-3 m; one row removed) were refused {N12}.")
    w(f"Thirteen run and execution files were copied by sftp, and the two optional ERROR.json files are absent on 142 {SFTP}.")
    w(f"verify_cl137wf_copies.py matched all 15 entries against the 142 inventory {VER}, and the 100 per-window output files stay on 142, listed by path, size and SHA-256 in READ_RUN_01_RAW.txt {INV}.")
    w("")
    w("## By slot")
    w("")
    w(f"Slot o is the replaced slot; each slot has {s['by_slot']['1']['actions']} actions {REC}{C9}.")
    w("")
    w("| Slot | Over tolerance | Top-1 changes | Largest first-30-frame difference (m) | Largest probability difference |")
    w("|---:|---:|---:|---:|---:|")
    for o in sorted(s["by_slot"], key=int):
        b = s["by_slot"][o]
        w(f"| {o} | {b['over_tolerance']} | {b['top1_changes']} | {b['max_euclid_30']:.4g} | {b['max_abs_prob']:.3g} {REC} |")
    w("")
    w(f"The table rounds the receipt values to four and three significant figures; the full values are in the receipt {REC}.")
    full = [int(o) for o in sorted(s["by_slot"], key=int) if s["by_slot"][o]["over_tolerance"] == s["by_slot"][o]["actions"]]
    low12 = min(s["by_slot"][str(o)]["over_tolerance"] for o in range(1, 13))
    hi = [s["by_slot"][str(o)]["over_tolerance"] for o in range(13, 31)]
    w(f"Every action is over tolerance at slots {', '.join(str(o) for o in full)}, and no slot from 1 to 12 has fewer than {low12} {REC}.")
    w(f"From slot 13 to slot 30 the count ranges from {max(hi)} down to {min(hi)}, not monotonically, and slot 31 has none {REC}.")
    w(f"For slots below 31 the in-place and compacted inputs hold the same objects in a different slot order, so these differences show that the seed-07 model's outputs depend on agent slot order on these inputs {REC}{FIX}.")
    w(f"The comparison does not say which form is right; it records that the two forms are not interchangeable for this model, and the compacted main line is unchanged {SUPPL}.")
    w("")
    w("## Scope")
    w("")
    w(f"No label, truth, sealed record, CL807 window prediction file or MTR checkpoint was opened; the run read the seed-07 formal ledger index and the history cache {SUPP}{PTOT}.")
    w(f"No peer process was stopped or signalled {PLANDOC}.")
    w(f"The tie-order comparison of the 403 records is not part of this supplement {SUPP}.")
    w("")
    prose = "\n".join(L)
    used = set(re.findall(r"\[(C\d+)\]", prose))
    rows = [x for x in c.rows if x.split(" | ", 1)[0] in used]
    w("```claims")
    L.extend(rows)
    w("```")
    if re.search(r"(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])", prose):
        raise SystemExit("a full 64-hex digest is in the prose")
    text = "\n".join(L) + "\n"
    with open(target, "x", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"WROTE {target}")
    print(f"CLAIMS {len(rows)}")
    print(f"SHA256 {sha_file(target)}")


if __name__ == "__main__":
    main()
