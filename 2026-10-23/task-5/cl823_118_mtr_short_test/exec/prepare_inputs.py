import base64
import json
import re

from remote_io_r2 import CL820, HERE, RECORDS, T5, sha


OLD = T5 / "cl722_mtr_trial_dispatch"
REF_RECORDS = OLD / "records/supp04_20261129"


def claimed(document, number):
    text = document.read_text(encoding="utf-8")
    return next(line.split(" | ")[-1] for line in text.splitlines() if line.startswith(f"{number} | sha |"))


def require(path, digest):
    actual = sha(path)
    print(f"BOUND {path} observed={actual} expected={digest}", flush=True)
    if actual != digest:
        raise ValueError(path)


def extract():
    delivery = OLD / "DELIVERY_CL722_SUPPLEMENT_04_20261129.md"
    ledger = REF_RECORDS / "script_and_relay_digests.tsv"
    require(ledger, claimed(delivery, "C45"))
    digests = {T5 / path: h for path, _, h in (line.split("\t") for line in ledger.read_text(encoding="utf-8").splitlines()[1:])}
    prior = REF_RECORDS / "build_womd241.sh"
    stage = REF_RECORDS / "stage241_request.sh"
    reference = OLD / "supp04_train_241.py"
    for path in (prior, stage, reference):
        require(path, digests[path])
    text = reference.read_text(encoding="utf-8")
    base, method = re.search(r"file_sha\(base\) != '([0-9a-f]{64})' or file_sha\(method\) != '([0-9a-f]{64})'", text).groups()
    settings_sha = re.search(r"file_sha\(saved\) != '([0-9a-f]{64})'", text)[1]
    recipe = re.search(r"^printf '%s' '([A-Za-z0-9+/=]+)' \| base64 -d > mtr_read_config\.json$",
                       prior.read_text(encoding="utf-8"), re.M)[1]
    settings = HERE / "mtr_read_config.json"
    with settings.open("xb") as stream:
        stream.write(base64.b64decode(recipe, validate=True))
    require(settings, settings_sha)
    stage_text = stage.read_text(encoding="utf-8")
    helpers = {}
    for name in ("trial_data.py", "trial_train_r5.py", "trial_stats.py", "trial_import_route_r4.py"):
        digest = re.search(r"([0-9a-f]{64}) " + re.escape(name) + r" \| sha256sum -c -", stage_text)[1]
        require(OLD / name, digest)
        helpers[name] = digest
    report = CL820 / "DELIVERY_CL820_LABDRIVE_LOADER_20261201.md"
    oldwire = CL820 / "records/source_142_wire.json"
    require(oldwire, claimed(report, "C05"))
    source = json.loads(oldwire.read_bytes())
    mh = CL820 / "records/benchmark_inputs.json"
    require(mh, claimed(report, "C20"))
    binding = CL820 / "records/sample1024_bindings.json"
    require(binding, json.loads(mh.read_bytes())["hashes"]["records/sample1024_bindings.json"])
    package_names = ("pytorch-lightning", "torchmetrics", "lightning-utilities", "easydict", "wandb", "setuptools")
    plan = {
        "source_host": source["host"],
        "existing_python": dict((item["relative"], item["sha256"]) for item in source["files"]),
        "config_sha256": {"unitraj/configs/config.yaml": base, "unitraj/configs/method/MTR.yaml": method},
        "settings_sha256": settings_sha,
        "helpers": helpers,
        "training_reference_sha256": digests[reference],
        "dataset": json.loads(binding.read_bytes()),
        "versions": {name: source["packages"][name] for name in (*package_names, "torch", "h5py")},
        "settings_origin": str(prior),
    }
    with (RECORDS / "bound_inputs.json").open("x", encoding="utf-8") as receipt:
        json.dump(plan, receipt, indent=2, sort_keys=True)
    print(f"BOUND_CONFIGS {json.dumps(plan['config_sha256'])}; STAGED_PYTHON_FILES={len(plan['existing_python'])}")


if __name__ == "__main__":
    extract()
