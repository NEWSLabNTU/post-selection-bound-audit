"""Read-only scan of the six full-text materials named by the dispatch.
Prints (1) every absolute POSIX path token, (2) every line that names DenseTNT,
Dense or S6 outside folder names and carries a digit. Writes nothing."""
import pathlib, re, sys
T5 = pathlib.Path(sys.argv[1])
FULL = [
    r"cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md",
    r"cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md",
    r"cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md",
    r"cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md",
    r"cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md",
    r"cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md",
]
PATH = re.compile(r"(?<![\w:/.\]\)])/[A-Za-z0-9_.~+-]+(?:/[A-Za-z0-9_.~+*{}-]*)*")
FOLDER = re.compile(r"[\w\\/.-]*(?:densetnt|dense_)[\w\\/.-]*", re.I)
DENSE = re.compile(r"densetnt|\bdense\b|\bS6\b", re.I)
for rel in FULL:
    lines = (T5 / rel).read_text(encoding="utf-8").split("\n")
    name = rel.split("\\")[-1]
    for i, s in enumerate(lines, 1):
        for m in PATH.finditer(s):
            print("PATH", name, i, m.group(0))
    for i, s in enumerate(lines, 1):
        t = FOLDER.sub(" ", s)
        if DENSE.search(t) and re.search(r"\d", t):
            print("DENSE", name, i, s[:260].encode("ascii", "backslashreplace").decode())
