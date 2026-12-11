import argparse
import hashlib
import importlib.util
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
T5 = HERE.parent.parent
RECORDS = HERE / "records"
CL820 = T5 / "cl820_labdrive_loader/exec"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def transport():
    ledger = CL820 / "records/script_sha256.tsv"
    report = (CL820 / "DELIVERY_CL820_LABDRIVE_LOADER_20261201.md").read_text(encoding="utf-8")
    bound = next(line.split(" | ")[-1] for line in report.splitlines() if line.startswith("C15 | sha |"))
    if sha(ledger) != bound:
        raise ValueError("CL820 transport ledger digest differs")
    source = CL820 / "transport.py"
    expected = next(row.rsplit("\t", 1)[1] for row in ledger.read_text(encoding="utf-8").splitlines()
                    if row.split("\t")[0].replace("\\", "/") == source.as_posix())
    if sha(source) != expected:
        raise ValueError("CL820 pinned transport digest differs")
    spec = importlib.util.spec_from_file_location("cl820_transport", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.RECORDS = RECORDS
    return module


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("operation", choices=("first", "read"))
    parser.add_argument("--host", choices=("118", "142"), default="118")
    parser.add_argument("--script")
    parser.add_argument("--log")
    parser.add_argument("--capture")
    parser.add_argument("--args", default="[]")
    args = parser.parse_args()
    RECORDS.mkdir(exist_ok=True)
    client = transport()
    if args.operation == "first":
        if args.host != "118":
            raise ValueError("First command is scoped to 118")
        client.logged("118", ["nvidia-smi"], "step1_nvidia_smi.txt")
        return
    script = HERE / args.script
    if script.parent != HERE or not script.is_file():
        raise ValueError("Read-only probe must be a saved CL823 script")
    raw = script.read_bytes()
    checksum = hashlib.sha256(raw).hexdigest()
    print(f"PRE_RUN_SHA256 {script} {checksum}", flush=True)
    client.logged(args.host, ["python3", "-I", "-S", "-B", "-", *json.loads(args.args)], args.log,
                  raw.replace(b"\r\n", b"\n"), (script.name, checksum), args.capture)


if __name__ == "__main__":
    main()
