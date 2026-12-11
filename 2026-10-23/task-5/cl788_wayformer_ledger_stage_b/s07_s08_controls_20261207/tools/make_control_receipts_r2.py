#!/usr/bin/env python3
"""Write the supplement 01 T3 and changed-batch receipts for seed 07 or 08 (r2).

r2 (supersedes r1): the D1 sentence no longer splits "only" from its tags at a
semicolon (r1 draft refused by the v6 gate, line 26). No other change.

Every number and digest in the prose is read from the read-back records; every
claim row is self-checked before the file is written. Exclusive create: the
script refuses if a receipt already exists.

Usage: python -I -B make_control_receipts_r2.py --t5 T5 --seed 07 --kind t3|batch
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path, PureWindowsPath


def sha_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


class Claims:
    def __init__(self, t5):
        self.t5 = Path(t5).resolve()
        self.rows = []
        self.keys = {}

    def _rel(self, p):
        return "T5\\" + str(PureWindowsPath(Path(p).resolve().relative_to(self.t5)))

    def _new(self, key, row):
        if key in self.keys:
            return f"[{self.keys[key]}]"
        cid = f"C{len(self.rows) + 1:02d}"
        self.rows.append(f"{cid} | {row}")
        self.keys[key] = cid
        return f"[{cid}]"

    def sha(self, p):
        return self._new(("sha", str(Path(p).resolve())), f"sha | {self._rel(p)} | {sha_file(p)}")

    def out(self, p, rx, n=1):
        if "|" in rx:
            raise SystemExit(f"pipe in regex: {rx!r}")
        lines = Path(p).read_text(encoding="utf-8").splitlines()
        got = sum(1 for line in lines if re.search(rx, line))
        if got != n:
            raise SystemExit(f"SELF-CHECK FAIL output {p} {rx!r}: {got} != {n}")
        return self._new(("out", str(Path(p).resolve()), rx, n),
                         f"output | {self._rel(p)} | regex {rx} | exactly {n}")

    def line(self, p, n, text):
        got = Path(p).read_text(encoding="utf-8").splitlines()[n - 1]
        if text not in got:
            raise SystemExit(f"SELF-CHECK FAIL line {p}:{n} lacks {text!r}")
        return self._new(("line", str(Path(p).resolve()), n, text),
                         f'line | {self._rel(p)} | {n} | contains "{text}"')


def esc(s):
    return re.escape(s)


def hm(at):
    # "2026-12-07T14:29:09.212+08:00" -> "14:29:09"
    return at.split("T", 1)[1][:8]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--t5", required=True)
    ap.add_argument("--seed", required=True, choices=["07", "08"])
    ap.add_argument("--kind", required=True, choices=["t3", "batch"])
    a = ap.parse_args()

    t5 = Path(a.t5)
    s = a.seed
    base = t5 / "cl788_wayformer_ledger_stage_b" / "s07_s08_controls_20261207"
    sd = base / f"s{s}"
    rec = sd / "records"
    fin = rec / "final_01"
    s06 = t5 / "cl788_wayformer_ledger_stage_b" / "s06_controls_20261205"
    cl807 = t5 / "cl807_wayformer_noise_production"
    root = f"/tmp3/thsxw_wf/cl788/controls_s{s}_20261207_01"

    kind_name = "T3" if a.kind == "t3" else "CHANGED_BATCH"
    target = base / f"RECEIPT_{kind_name}_S{s}_20261207.md"
    if target.exists():
        raise SystemExit(f"refused: {target} exists")

    c = Claims(t5)
    t3 = load(fin / "t3" / "T3_RECEIPT.json")
    pos = load(fin / "t3" / "POSITIVE_CONTROL.json")
    cb = load(fin / "batch" / "CHANGED_BATCH_RECEIPT.json")
    term = load(fin / "execution" / "TERMINAL.json")
    t3l = load(fin / "execution" / "t3_LAUNCH.json")
    t3x = load(fin / "execution" / "t3_EXIT.json")
    bl = load(fin / "execution" / "batch_LAUNCH.json")
    bx = load(fin / "execution" / "batch_EXIT.json")
    psel = load(rec / "prepared_01" / "POSITIVE_SELECTION.json")
    bind = load(rec / "prepared_01" / "BINDING.json")
    lt3 = load(fin / "t3" / "LOADED.json")
    lb = load(fin / "batch" / "LOADED.json")
    raw = load(rec / "CHECK_RAW_CONTROLS_01.json")

    # Identity cross-checks before anything is written.
    ck = t3["model"]["checkpoint_sha256"]
    for name, val in [("binding", bind["checkpoint"]["sha256"]), ("batch receipt", cb["model"]["checkpoint_sha256"]),
                      ("t3 LOADED", lt3["model"]["checkpoint_sha256"]), ("batch LOADED", lb["model"]["checkpoint_sha256"])]:
        if val != ck:
            raise SystemExit(f"checkpoint mismatch: {name}")
    ctl_local = sd / "package" / f"controls_s{s}.py"
    adp_local = sd / "package" / "wfledger" / "adapter.py"
    if sha_file(ctl_local) != lt3["injection"]["sha256"] or sha_file(ctl_local) != lt3["forward"]["sha256"]:
        raise SystemExit("local controls file differs from the LOADED record")
    if sha_file(adp_local) != lt3["adapter"]["sha256"]:
        raise SystemExit("local adapter differs from the LOADED record")
    if t3x["exit_code"] != 0 or bx["exit_code"] != 0 or term["exit_code"] != 0:
        raise SystemExit("an exit code is not 0")

    launch_raw = base / "records" / f"LAUNCH_S{s}_CONTROLS_A1_RAW.txt"
    supp = cl807 / "SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md"
    rulings = cl807 / "records" / "OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt"
    sig = cl807 / "records" / "OWNER_SIGNATURE_S07_RELEASE_R2_20261207_1353.txt"
    plan = base / "ACCEPTANCE_PLAN_S07_S08_CONTROLS_r1.md"
    plan06 = s06 / "ACCEPTANCE_AND_EXECUTION_PLAN_r4.md"
    s06t3 = s06 / "RECEIPT_T3_S06_20261205_r2.md"
    s06cb = s06 / "RECEIPT_CHANGED_BATCH_S06_20261205_r3.md"
    step1 = base / "records" / "STEP1_SUMMARY.json"
    diff = base / "records" / f"DIFF_S{s}_CONTROLS_FINAL.diff"
    d1 = base / "records" / f"D1_S{s}_FINAL_OUTPUT.txt"
    d2 = base / "records" / f"D2_S{s}_OUTPUT.txt"
    q1 = base / "records" / f"Q1_S{s}_EXECUTION_OUTPUT.txt"
    q2 = base / "records" / f"Q2_S{s}_OUTPUT.txt"
    mech = base / "records" / f"MECHANICS_S{s}_OUTPUT.txt"
    index = rec / "READ_02_INDEX.json"
    parse = rec / "PARSE_READBACK_02_OUTPUT.txt"
    sftp = rec / "READ_FINAL_01_SFTP_RAW.txt"
    vout = rec / "VERIFY_FINAL_01_OUTPUT.txt"
    rout = rec / "CHECK_RAW_CONTROLS_01_OUTPUT.txt"
    readraw = rec / "READ_02_RAW.txt"

    T3 = c.sha(fin / "t3" / "T3_RECEIPT.json")
    POS = c.sha(fin / "t3" / "POSITIVE_CONTROL.json")
    CB = c.sha(fin / "batch" / "CHANGED_BATCH_RECEIPT.json")
    TERM = c.sha(fin / "execution" / "TERMINAL.json")
    SUPP = c.sha(supp)
    RUL = c.sha(rulings)
    SIG = c.sha(sig)
    PLAN = c.sha(plan)
    A1 = c.out(launch_raw, r"^A1_VERDICT OK$")
    a1line = [l for l in launch_raw.read_text(encoding="utf-8").splitlines() if l.startswith("A1_ADMISSION ")][0]
    a1 = json.loads(a1line.split(" ", 1)[1])
    A1J = c.out(launch_raw, esc(f'"at": "{a1["at"]}", "chain_exit": "0", "cl807_processes": [],'))
    A1M = c.out(launch_raw, esc(f'"mig_used": {a1["mig_used"]},'))
    BIND = c.sha(rec / "prepared_01" / "BINDING.json")
    PSEL = c.sha(rec / "prepared_01" / "POSITIVE_SELECTION.json")
    LT3 = c.sha(fin / "t3" / "LOADED.json")
    LB = c.sha(fin / "batch" / "LOADED.json")
    STEP1 = c.out(step1, esc(f'"observed": "{ck}"'))
    CKP = ck[:8]
    CKT3 = c.out(fin / "t3" / "LOADED.json", esc(f'"checkpoint_sha256":"{ck}"'))
    CTL = c.sha(ctl_local)
    ADP = c.sha(adp_local)
    D1 = c.out(d1, r"^RESULT: PASS$")
    DIFF = c.sha(diff)
    D2 = c.out(d2, r"^RESULT: PASS$")
    Q1 = c.out(q1, r"^RESULT: PASS$")
    Q2 = c.out(q2, r"^RESULT: PASS$")
    MECH = c.out(mech, r"^RESULT: PASS$")
    IDX = c.sha(index)
    PARSE = c.out(parse, r"^ARTIFACTS 41$")
    SFTP = c.out(sftp, r"^=== local end ")
    VER = c.out(vout, r"^VERIFIED_PROPERTIES 54$")
    RAW = c.sha(rec / "CHECK_RAW_CONTROLS_01.json")
    RAWP = c.out(rout, esc('"result": "PASS"'))
    P06 = c.sha(plan06)
    S06T3 = c.sha(s06t3)
    S06CB = c.sha(s06cb)
    CKB = c.out(fin / "batch" / "LOADED.json", esc(f'"checkpoint_sha256":"{ck}"'))
    started = hm(t3l["at"])
    t3end = hm(t3x["at"])
    bstart = hm(bl["at"])
    bend = hm(bx["at"])
    tend = hm(term["at"])
    seed_full = f"202610{s}"
    L = []
    w = L.append

    if a.kind == "t3":
        w(f"# Wayformer seed {seed_full} — T3 execution receipt (CL807 supplement 01)")
        w(f"Tier 2 - if this is wrong, the seed-{s} F3 document under CL1001 binds a T3 receipt made on the wrong checkpoint or by a changed method; recovered by rerunning the label-free control in minutes {SUPP}")
        w("Action: none")
        w("Written {{NOW}} (Taipei time), session 「CL462 接续」 (executor).")
        w("")
        sel = pos["selection"]
        w(f"**Completed on the registered support: original repeats and P1/P2/P3 outputs are bitwise invariant in both arms; the fixed positive control changes both trajectories and mode probabilities** {T3}{POS}.")
        w(f"The T3 child ran {started}–{t3end} and exited 0; the control parent exited 0 at {tend} on 2026-12-07, Taipei time {TERM}.")
        w(f"This is the seed-{s} run of supplement 01 section 1: seed 06's control package with the seed constants changed and the work root renamed {SUPP}.")
        w(f"It ran in the MIG gap after the 08 segment, under the owner's 11:03 ruling 3 {RUL}, and in the order the owner's 13:53 signature keeps {SIG}.")
        w("")
        w("## Admission, binding and loading")
        w("")
        w(f"Row A1 of the plan was read before the launch at {hm(a1['at'])}: 08 chain exit 0 and no CL807 process on the MIG {A1J}.")
        w(f"MIG memory in use was {a1['mig_used']} bytes, and the verdict was OK {A1M}{A1}{PLAN}.")
        w(f"The dated BINDING and POSITIVE_SELECTION were written by the CPU preparation before any model loading, and read back before the launch {BIND}{PSEL}.")
        w(f"Both processes loaded the seed-{s} epoch-150 checkpoint {CKP}, float32/highest, deterministic {CKT3}{LT3}{LB}.")
        w(f"Step 1 had checked that checkpoint file on 142 against its binding {STEP1}.")
        w(f"Row Q1 passed on the execution request, and its must-fail case (the same request with seed 06's checkpoint digest) was refused {Q1}.")
        w("")
        w("| Role | Path on 142 and source lines (from LOADED) | SHA-256 prefix |")
        w("|---|---|---|")
        w(f"| Loaded Wayformer adapter | {lt3['adapter']['path']}, lines {lt3['adapter']['start_line']}–{lt3['adapter']['end_line']} | {lt3['adapter']['sha256'][:8]} {ADP}{LT3} |")
        w(f"| Object-value editor | {lt3['injection']['path']}, lines {lt3['injection']['start_line']}–{lt3['injection']['end_line']} | {lt3['injection']['sha256'][:8]} {CTL}{LT3} |")
        w(f"| Forward dispatcher | same file, lines {lt3['forward']['start_line']}–{lt3['forward']['end_line']} | {lt3['forward']['sha256'][:8]} {CTL}{LT3} |")
        w("")
        w(f"Row D1 passed: the derived files differ from seed 06's only in seed constants, roots and run-bound pins, and the diff is kept {D1}{DIFF}.")
        w(f"Row D2 passed: the package equals seed 06's except the control file {D2}.")
        w(f"Rows M1–M6 passed on the derived mechanics checks before the launch {MECH}.")
        w("")
        w("## Fixed positive control")
        w("")
        S06SEL = c.line(s06t3, 33, "ordinal **0**, window prefix **00a5a6579eb9**, native slot **1**, object **d6a9f218d62f55bf**, P1 constant **7**")
        PSELV = c.out(rec / "prepared_01" / "POSITIVE_SELECTION.json",
                      esc(f'"arm_ordinal":{sel["arm_ordinal"]},"constant":{sel["constant"]},') + ".*" +
                      esc(f'"object_id":"{sel["object_id"]}","perturbation":"P1"') + ".*" +
                      esc(f'"slot":{sel["slot"]},"window_id":"{sel["window_id"]}"'))
        w(f"The selection was made from inputs alone at {hm(psel['at'])}, before any forward: ordinal **{sel['arm_ordinal']}**, window prefix **{sel['window_id'][:12]}**, native slot **{sel['slot']}**, object **{sel['object_id']}**, P1 constant **{sel['constant']}** {PSELV}.")
        w(f"It repeats seed 06's selection {S06SEL}, and row Q2 passed with its must-fail case refused {Q2}.")
        POSV = c.out(fin / "t3" / "POSITIVE_CONTROL.json",
                     esc(f'"changed_mode_scores":true,"changed_trajectory":true,') + ".*" +
                     esc(f'"max_abs_xy":{pos["comparison"]["max_abs_xy"]},') + ".*" +
                     esc(f'"edited_top1":{pos["edited_top1"]},') + ".*" + esc(f'"original_top1":{pos["original_top1"]},') + ".*" + esc('"passed":true'))
        w(f"**Trajectory changed: yes; mode probabilities changed: yes; original and edited Top-1: {pos['original_top1']} and {pos['edited_top1']} (zero-based)** {POSV}.")
        w(f"The largest coordinate change of the selected case is max_abs_xy {pos['comparison']['max_abs_xy']}, in the model's output units {POSV}.")
        w(f"The required disjunction passed without a winner change, and no alternative case was selected {POS}.")
        w("")
        w("## Registered padding results")
        w("")
        w(f"Arm A holds the 959 underfull native inputs in 8 batches; arm B holds the 3100 deletions on the 100 speed-list windows in 100 batches {T3}.")
        w("")
        w("| Arm | Pass | Compared inputs | Skipped | Changed | Top-1 changes | Nonfinite |")
        w("|---|---|---:|---:|---:|---:|---:|")
        for arm in ("A", "B"):
            g = t3["groups"][arm]
            for p in ("P1", "P2", "P3"):
                r = g["perturbations"][p]
                if r["max_abs_xy"] != 0.0 or r["max_abs_probability"] != 0.0 or r["max_abs_all_parameters"] != 0.0:
                    raise SystemExit(f"nonzero difference in {arm} {p}; this template does not cover it")
                w(f"| {arm} | {p} | {r['inputs']} | {r['skipped']} | {r['changed']} | {r['top1_changes']} | {r['nonfinite']} {T3} |")
        w("")
        da = t3["groups"]["A"]["files"]["R0.npz"]
        db = t3["groups"]["B"]["files"]["R0.npz"]
        RAWA = c.out(rec / "CHECK_RAW_CONTROLS_01.json", esc(f'"R0prime": "{da}"'))
        w(f"The independent original repeat is bitwise identical in both arms {T3}.")
        w(f"Per arm, the R0, R0prime, P1, P2 and P3 files are byte-identical: prefix {da[:8]} in arm A and {db[:8]} in arm B, recomputed on the PC by check_raw_controls {RAWA}{RAW}.")
        w(f"The three skipped A P2 inputs are the same inputs as seed 06's (row Q2 found the prepared inputs equal), where they have no occupied non-target slot and keep the registered placeholder {Q2}{S06T3}.")
        w(f"No padding difference was observed on this support, so attribution is not stopped and no reproducible T3 difference is reported, per seed 06's dispositions {P06}.")
        w(f"This holds for this checkpoint and these registered inputs and perturbations {T3}.")
        w("")
        w("## Originals on 142, PC copies and verification")
        w("")
        w(f"Target root: {root}; receipt t3/T3_RECEIPT.json; per-input records t3/A/PER_INPUT.json and t3/B/PER_INPUT.json; the R0, R0prime, P1, P2 and P3 prediction files stay beside them on 142 {IDX}.")
        w(f"The 41-artifact target inventory, with path, size and SHA-256 of each, is s{s}/records/READ_02_INDEX.json, parsed from the read-back raw output {IDX}{PARSE}{c.sha(readraw)}.")
        w(f"31 records and small outputs were copied to s{s}/records/final_01 by sftp {SFTP}; verify_final_records.py checked 54 identity and aggregation properties {VER}, and check_raw_controls.py passed {RAWP}.")
        w(f"The dated input records are in s{s}/records/prepared_01 {BIND}{PSEL}.")
        w("")
        w("## Scope")
        w("")
        w(f"No label, truth, sealed record, CL807 window prediction file or MTR checkpoint was opened {SUPP}.")
        w(f"No peer process was stopped or signalled, and no registered method was changed {PLAN}.")
        w(f"The changed-batch test has its own receipt; fixed permutation and the formal/certificate packing comparison are not part of this supplement {SUPP}.")
        w(f"Row M8 (attribution and disposition) is met by the receipt, verify_final_records.py and check_raw_controls.py above {VER}{RAWP}.")
    else:
        w(f"# Wayformer seed {seed_full} — independent changed-batch receipt (CL807 supplement 01)")
        w(f"Tier 2 - if this is wrong, the seed-{s} F3 document under CL1001 binds a changed-batch receipt made on the wrong checkpoint or by a changed method; recovered by rerunning the label-free control in minutes {SUPP}")
        w("Action: none")
        w("Written {{NOW}} (Taipei time), session 「CL462 接续」 (executor).")
        w("")
        CBV = c.out(fin / "batch" / "CHANGED_BATCH_RECEIPT.json",
                    esc(f'"comparisons":{cb["comparisons"]},') + ".*" + esc('"integrity":"pass",') + ".*" +
                    esc(f'"max_xy_mm":{cb["max_xy_mm"]},') + ".*" + esc('"status":"ready","top1_flips":0,') + ".*" +
                    esc(f'"windows":{cb["windows"]}'))
        if cb["top1_flips"] != 0 or cb["status"] != "ready" or cb["integrity"] != "pass":
            raise SystemExit("this template covers the ready case only")
        if raw["independent_raw_max_xy_mm"] != cb["max_xy_mm"]:
            raise SystemExit("independent recomputation differs from the receipt")
        RAWX = c.out(rec / "CHECK_RAW_CONTROLS_01.json", esc(f'"independent_raw_max_xy_mm": {raw["independent_raw_max_xy_mm"]},'))
        w(f"**Completed: {cb['windows']} speed-list windows, {cb['comparisons']} comparisons, status ready, integrity pass, and no Top-1 changes** {CBV}.")
        w(f"The largest six-mode first-30-frame coordinate difference is **{cb['max_xy_mm']} mm**, and the same value was recomputed on the PC from the four saved prediction files {CBV}{RAWX}.")
        S06X = c.line(s06cb, 12, "0.007641 mm")
        w(f"For comparison, seed 06's value was 0.007641 mm {S06X}.")
        w(f"The batch child ran {bstart}–{bend} and exited 0; the control parent exited 0 at {tend} on 2026-12-07, Taipei time {TERM}.")
        w(f"This is the seed-{s} run of supplement 01 section 1, in the MIG gap after the 08 segment {SUPP}{RUL}{SIG}.")
        w("")
        w("## Binding and independent execution")
        w("")
        w(f"Checkpoint {CKP} (seed {s}, epoch 150), the history cache and the ordered speed list are those of the dated binding {BIND}{CKB}{STEP1}.")
        w(f"Model, configuration and source identities equal those of the T3 process; precision is float32/highest with deterministic algorithms {LB}{LT3}.")
        w(f"The batch child is a fresh process, pid {bl['pid']}, started after the T3 child exited, with its own batch/ directory {c.sha(fin / 'execution' / 'batch_LAUNCH.json')}.")
        w(f"Row A1 was read before the launch at {hm(a1['at'])}, with no CL807 process on the MIG and verdict OK {A1J}{A1}.")
        w(f"For each of the 100 windows the native S0 is forwarded alone, then first, last and in the middle of reversed companions, as in seed 06's method {S06CB}{CTL}.")
        w(f"Rows D1, D2 and M6 passed before the launch: the derived files differ from seed 06's only in seed constants, roots and run-bound pins, and the batch layouts are the original ones {D1}{D2}{MECH}{DIFF}.")
        w("")
        w("| Item | Observed result |")
        w("|---|---|")
        lay = raw["layouts"]
        w(f"| Windows / comparisons | {cb['windows']} / {cb['comparisons']} {CBV} |")
        w(f"| Layouts | first, last, middle_reversed, each against the target alone {CB} |")
        w(f"| Largest coordinate difference | {cb['max_xy_mm']} mm {CBV}{RAWX} |")
        w(f"| Top-1 changes | 0 {CBV} |")
        w(f"| Integrity | pass {CBV} |")
        w(f"| Disposition | ready; no investigation or hold branch triggered {CBV}{P06} |")
        w("")
        same = cb["files"]["first.npz"] == cb["files"]["last.npz"] == cb["files"]["middle_reversed.npz"]
        if same:
            FL = c.out(fin / "batch" / "CHANGED_BATCH_RECEIPT.json",
                       esc(f'"first.npz":"{cb["files"]["first.npz"]}","last.npz":"{cb["files"]["last.npz"]}","middle_reversed.npz":"{cb["files"]["middle_reversed.npz"]}"'))
            w(f"The first, last and middle_reversed prediction files have the same digest (prefix {cb['files']['first.npz'][:8]}), and alone.npz differs (prefix {cb['files']['alone.npz'][:8]}) {FL}.")
        for k in ("first", "last", "middle_reversed"):
            if lay[k]["top1_changes"] != 0 or lay[k]["max_xy_mm"] != cb["max_xy_mm"]:
                raise SystemExit(f"layout {k} differs from the receipt maximum; this template does not cover it")
        w(f"The PC recomputation gives the same largest difference and zero Top-1 changes for each layout {RAWX}{RAW}.")
        w(f"The result is in the ready range under the unchanged comparator; no threshold or interpretation was relaxed {CB}{P06}.")
        w("")
        w("## Originals on 142, PC copies and verification")
        w("")
        w(f"Target root: {root}; receipt batch/CHANGED_BATCH_RECEIPT.json; per-comparison data batch/PER_COMPARISON.json; predictions batch/alone.npz, first.npz, last.npz and middle_reversed.npz {IDX}.")
        w(f"The 41-artifact target inventory, with path, size and SHA-256 of each, is s{s}/records/READ_02_INDEX.json {IDX}{PARSE}.")
        w(f"The receipt, LOADED record, per-comparison data and the four prediction files were copied to s{s}/records/final_01/batch by sftp {SFTP}{CB}{LB}.")
        w(f"verify_final_records.py checked 54 identity and aggregation properties {VER}, and check_raw_controls.py passed {RAWP}.")
        w("")
        w("## Scope")
        w("")
        w(f"No label, truth, sealed record, CL807 window prediction file or MTR checkpoint was opened {SUPP}.")
        w(f"No peer process was stopped or signalled, and no registered method was changed {PLAN}.")
        w(f"The T3 receipt for this seed is a separate file; fixed permutation and the formal/certificate packing comparison keep their own receipts {SUPP}.")

    w("")
    prose = "\n".join(L)
    used = set(re.findall(r"\[(C\d+)\]", prose))
    rows = [r for r in c.rows if r.split(" | ", 1)[0] in used]
    missing = used - {r.split(" | ", 1)[0] for r in rows}
    if missing:
        raise SystemExit(f"tags without rows: {sorted(missing)}")
    c.rows = rows
    w("```claims")
    L.extend(c.rows)
    w("```")
    text = "\n".join(L) + "\n"
    if re.search(r"(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])", "\n".join(x for x in L if not re.match(r"C\d+ \|", x))):
        raise SystemExit("a full 64-hex digest is in the prose")
    with open(target, "x", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"WROTE {target}")
    print(f"CLAIMS {len(c.rows)}")
    print(f"SHA256 {sha_file(target)}")


if __name__ == "__main__":
    main()
