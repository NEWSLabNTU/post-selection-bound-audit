"""Stage the scoped NDPNet preparation files and run foreground commands on 118."""
import argparse
import io
import json
import shlex
import subprocess
import sys
import tarfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREP = HERE.parents[1]
T5 = PREP.parents[1]
sys.path.insert(0, str(T5 / "cl820_labdrive_loader" / "exec"))
from transport import ssh

def archive():
    buffer = io.BytesIO()
    native = HERE.parent / "executor" / "native"
    files = list(native.rglob("*.py"))
    files.extend((native / "LICENSE", HERE.parent / "executor" / "build_training_scene_graph.py",
                  PREP / "shared" / "womd_roster.py", HERE / "womd_data.py", HERE / "train_womd.py",
                  HERE / "measure_member.py", HERE / "measure_storage.py", HERE / "build_training_set.py",
                  HERE / "select_memory_windows.py"))
    inputs = PREP / "densetnt" / "executor" / "records"
    files.extend(inputs / name for name in ("matched_training_scenario.pb", "scenario_descriptor_set.pb",
                                             "matched_training_member.json"))
    with tarfile.open(fileobj=buffer, mode="w:gz") as tar:
        for path in files:
            tar.add(path, arcname=path.relative_to(PREP).as_posix())
    return buffer.getvalue()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("operation", choices=("stage", "shell"))
    parser.add_argument("record", type=Path)
    parser.add_argument("script", type=Path, nargs="?")
    parser.add_argument("--destination", help="Absolute remote task directory for staging")
    args = parser.parse_args()
    if args.operation == "stage":
        if not args.destination:
            parser.error("stage requires --destination")
        destination = shlex.quote(args.destination)
        command = ["bash", "-c", f"set -eu; mkdir -p {destination}; cd {destination}; tar xzf -"]
        body = archive()
    else:
        command = ["bash", "--noprofile", "--norc", "-s"]
        body = args.script.read_bytes().replace(b"\r\n", b"\n")
    cmd = ssh("118", command)
    args.record.parent.mkdir(parents=True, exist_ok=True)
    with args.record.open("xb") as log:
        log.write((json.dumps(cmd) + "\n").encode())
        log.flush()
        p = subprocess.run(cmd, input=body, stdout=log, stderr=subprocess.STDOUT)
    print(f"exit={p.returncode} record={args.record}")
    raise SystemExit(p.returncode)


if __name__ == "__main__":
    main()

