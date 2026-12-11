import difflib
import json
from pathlib import Path

from remote_io_r2 import HERE, RECORDS, T5, sha


REFERENCE = T5 / "cl722_mtr_trial_dispatch/supp04_train_241.py"
ENTRY = HERE / "supp04_train_118.py"
GPU_CHECK = '''def gpu_state():
    rows = smi('--query-gpu=index,uuid,name,compute_cap,memory.total,memory.used,pci.bus_id', '--format=csv,noheader,nounits')
    target = next((tuple(x.strip() for x in row.split(',')) for row in rows
                   if row.split(',')[1].strip() == CARD), None)
    expected = (os.environ['CL823_GPU_INDEX'], CARD, 'NVIDIA GeForce RTX 4090', '8.9',
                os.environ['CL823_GPU_TOTAL_MIB'])
    if target is None or target[:5] != expected or target[6] != os.environ['CL823_GPU_BUS']:
        raise ValueError(f'118 RTX 4090 identity differs: observed={target!r} expected={expected!r}')
    apps = [tuple(x.strip() for x in row.split(',')) for row in smi('--query-compute-apps=gpu_uuid,pid', '--format=csv,noheader')]
    if any(uuid == CARD for uuid, _ in apps):
        raise ValueError('118 target GPU currently has one or more compute applications')
    return {'target': target, 'non_target_apps': sorted(apps)}


'''


def port_value(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Expected one exact 241 entry occurrence: {old!r}")
    return text.replace(old, new, 1)


def main():
    name = "bound_inputs.json"
    facts = json.loads((RECORDS / name).read_bytes())
    if sha(REFERENCE) != facts["training_reference_sha256"]:
        raise ValueError("241 reference drifted")
    original = REFERENCE.read_text(encoding="utf-8")
    revised = original
    edits = (
        ("free 241 GPU", "free 118 RTX 4090"),
        ("ROOT = Path('/home/thsxw/cl722_supp04_20261129')", "ROOT = Path('/home/thsxw/cl820/cl823')"),
        ("CARD = 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'", "CARD = os.environ['CL823_GPU_UUID']"),
        ("241 task or allocator binding differs", "118 task or allocator binding differs"),
        ("data_root = ROOT / 'sample1024'", "data_root = Path('/home/thsxw/labdrive_home/cl820_sample1024')"),
        ("SUPP04_241_GPU_BEFORE", "CL823_GPU_BEFORE"),
        ("SUPP04_241_TRAIN_RESULT", "CL823_TRAIN_RESULT"),
    )
    for old, new in edits:
        revised = port_value(revised, old, new)
    start = revised.index("def gpu_state():")
    end = revised.index("class Cycle:")
    revised = revised[:start] + GPU_CHECK + revised[end:]
    compile(revised, ENTRY.name, "exec")
    with ENTRY.open("x", encoding="utf-8", newline="\n") as out:
        out.write(revised)
    delta = difflib.unified_diff(original.splitlines(keepends=True), revised.splitlines(keepends=True),
                                 REFERENCE.name, ENTRY.name)
    with (RECORDS / "supp04_train_241_to_118.diff").open("x", encoding="utf-8", newline="\n") as out:
        out.writelines(delta)
    print(json.dumps({"reference": str(REFERENCE), "reference_sha256": sha(REFERENCE),
                      "entry": str(ENTRY), "entry_sha256": sha(ENTRY)}))


if __name__ == "__main__":
    main()
