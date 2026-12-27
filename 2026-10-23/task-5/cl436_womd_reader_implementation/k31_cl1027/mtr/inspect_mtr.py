"""Extract only governing text and producer code. Run from the PC task root."""
from pathlib import Path
from hashlib import sha256
import json
import re

exec_dir = Path("cl829_mtr_formal_training_entry/exec")
throughput = Path("cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd")
modules = Path("cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/package_r1/label_free_entry/work")
dev = Path("cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr")
config = Path("cl436_womd_reader_implementation/s12/records/cl436_formal_presign/FORMAL_CONFIG.json")
design = Path("cl783_mtr_design_r10/DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md")
signature = design.with_name("SIGNATURE_2026-11-30_0228_MTR_DESIGN_R10_r7.md")
plan = throughput / "ACCEPTANCE_PLAN_CL829_WOMD_THROUGHPUT_r2.md"
builder = throughput / "tools/derived/build_womd_inputs_r2.py"
sources = {
    "D": (design, "18 149 155 162 209 279 293-298 302 310"),
    "S": (signature, "9 13-15 19"),
    "P": (plan, "14 74-76"),
    "B": (builder, "44-45 91-99 135-164 180-191 216-222 243-251"),
    "06": (Path("cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/gpu0_a0016_20261209/womd_production_s06.py"), "8-11 18-33 46-47 83-109"),
    "07": (throughput / "tools/womd_production_s07_139_20261210.py", "108-129"),
    "08": (exec_dir / "mtr08_ledgers_139_20261211/s08_r2/womd_production_s08_r2_TEMPLATE.py", "106-121 217-225"),
    "T": (throughput / "gpu0_a0016_20261209/womd_throughput_gpu0.py", "42 49-51 71 254-256"),
    "E": (modules / "entry.py", "23-27 100-135"),
    "A": (modules / "mtr_adapter.py", "69-88"),
    "K": (modules / "editor.py", "18 31-40"),
    "I": (dev / "inputs.py", "14 36-50 74-113"),
    "V": (dev / "provider.py", "81-112"),
    "Q": (dev / "scoring.py", "27-30 66-81"),
    "J": (dev / "joint_main.py", "233-242 279-306"),
}

def digest(file):
    return sha256(file.read_bytes()).hexdigest()

def compare(label, actual, expected):
    print(label, "observed", actual, "expected", expected, "equal", actual == expected)
    if actual != expected:
        raise ValueError("MISMATCH in " + label)

for label, (file, selection) in sources.items():
    print(label, file.as_posix(), digest(file))
    lines = file.read_text("utf-8-sig").splitlines()
    for item in selection.split():
        bounds = [int(x) for x in item.split("-")]
        for n in range(bounds[0], bounds[-1]+1):
            print(f"{label}:{n}", lines[n-1])
print("C", config, digest(config))
cache = json.loads(config.read_text("utf-8-sig"))["cache"]
for label in ("E", "K", "A", "D"):
    file = sources[label][0]
    reference = signature if label == "D" else plan
    row = next(r for r in reference.read_text("utf-8-sig").splitlines()
               if " | sha | " in r and r.split(" | ")[2].endswith(file.name))
    compare(label, digest(file), row.split(" | ")[3].strip())
body = builder.read_text("utf-8-sig")
compare("cache index", re.search("WINDOWS_SHA = '([0-9a-f]+)'", body)[1], cache["index_sha256"])
compare("windows", int(re.search("WINDOW_COUNT = ([0-9]+)", body)[1]), cache["expected_n"])
for root in (Path("cl788_push64_wayformer_mtr"), design.parent, exec_dir):
    print("Filename search in", root, "for registration and appendix candidates")
    for file in sorted(root.rglob("*")):
        if "SEALED" in str(file).upper() or file.suffix.lower() not in (".md", ".txt", ".pdf"):
            continue
        if re.search(r"REGISTR|REPLIC|APPEND|ADDEN|登记|附录|复现", file.stem, re.I):
            print("candidate name only", file)
print("Script SHA256", digest(Path(__file__)))
