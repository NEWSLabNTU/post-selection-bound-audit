import argparse
import hashlib
import json
import os
import shlex
import subprocess
import threading
from datetime import datetime, timedelta, timezone
from pathlib import Path


HERE = Path(__file__).resolve().parent
T5 = HERE.parent.parent
RECORDS = HERE / "records"
SYSTEM_SSH = Path(os.environ["WINDIR"]) / "System32/OpenSSH/ssh.exe"
HOME = Path(os.environ["USERPROFILE"])
SSH_TARGETS = {
    "118": ("10.2.15.118", T5 / "cl776_server118_survey/exec/records/known_hosts_118_ed25519",
            "af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb", HOME / ".ssh/id_ed25519_cl776_118"),
    "142": ("10.2.15.142", T5 / "cl471_wayformer_training/remote/known_hosts_142",
            "c2899cd6df9496d780e8c91f740d4ee85efb7cb357d60ac305a2e39df9d7ad6e", HOME / ".ssh/id_ed25519"),
}
SAFE_ENV = ["env", "CUDA_VISIBLE_DEVICES=", "PYTHONDONTWRITEBYTECODE=1", "OMP_NUM_THREADS=1",
            "OPENBLAS_NUM_THREADS=1", "MKL_NUM_THREADS=1"]


def time_now():
    return datetime.now(timezone(timedelta(hours=8))).isoformat()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def ssh(host, command):
    address, pin, expected, key = SSH_TARGETS[host]
    digest = sha(pin.read_bytes())
    if digest != expected or not key.is_file():
        raise ValueError(f"pinned SSH inputs absent or changed on {host}")
    return [str(SYSTEM_SSH), "-F", "none", "-T", "-p", "22", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes",
            "-o", f"UserKnownHostsFile={pin.as_posix()}", "-o", "GlobalKnownHostsFile=none", "-o", "HostKeyAlgorithms=ssh-ed25519",
            "-o", "UpdateHostKeys=no", "-o", "PreferredAuthentications=publickey", "-o", "IdentitiesOnly=yes", "-i", key.as_posix(),
            "-o", "ForwardAgent=no", "-o", "ClearAllForwardings=yes", "-o", "ConnectTimeout=8", "-o", "ServerAliveInterval=15",
            "-o", "ServerAliveCountMax=4", f"thsxw@{address}", shlex.join(SAFE_ENV + command)]


def script_body(filename, expected):
    path = HERE / filename
    raw = path.read_bytes()
    if sha(raw) != expected:
        raise ValueError(f"script digest differs: {path}")
    return raw.replace(b"\r\n", b"\n")


def logged(host, command, log_name, body=None, script=None, capture_name=None, timeout=90, stream=False):
    path = RECORDS / log_name
    commandline = ssh(host, command)
    with path.open("x", encoding="utf-8", buffering=1) as log:
        print("START_TAIPEI=" + time_now(), file=log)
        print("COMMAND=" + json.dumps(commandline), file=log)
        if script:
            print(f"INPUT_SCRIPT={script[0]} SHA256={script[1]}", file=log)
        if stream:
            with subprocess.Popen(commandline, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE) as proc:
                stderr = []
                thread = threading.Thread(target=lambda: stderr.append(proc.stderr.read()), daemon=True)
                thread.start()
                if body:
                    proc.stdin.write(body)
                proc.stdin.close()
                print("BEGIN_STDOUT", file=log)
                for raw in proc.stdout:
                    line = raw.decode("utf-8", "replace").rstrip("\r\n")
                    print(line, file=log)
                    print(line, flush=True)
                status = proc.wait()
                thread.join()
                print("END_STDOUT\nBEGIN_STDERR", file=log)
                print((stderr[0] if stderr else b"").decode("utf-8", "replace"), file=log)
                print("END_STDERR", file=log)
        else:
            try:
                result = subprocess.run(commandline, input=body if body is not None else b"", capture_output=True, timeout=timeout)
                status, output, errors = result.returncode, result.stdout, result.stderr
            except subprocess.TimeoutExpired as problem:
                status, output, errors = "timeout", problem.stdout or b"", problem.stderr or b""
            if capture_name and output and status == 0:
                destination = RECORDS / capture_name
                with destination.open("xb") as handle:
                    handle.write(output)
                print(f"STDOUT_CAPTURE {destination} bytes={len(output)} sha256={sha(output)}", file=log)
            else:
                print("BEGIN_STDOUT\n" + output.decode("utf-8", "replace") + "\nEND_STDOUT", file=log)
                print(output.decode("utf-8", "replace"), end="")
            print("BEGIN_STDERR\n" + errors.decode("utf-8", "replace") + "\nEND_STDERR", file=log)
            if errors:
                print(errors.decode("utf-8", "replace"), end="")
        print("END_TAIPEI=" + time_now(), file=log)
        print(f"SSH_EXIT={status}", file=log)
    print(f"SSH {host} expected=0 observed={status} record={path}", flush=True)
    if status != 0:
        raise RuntimeError(f"SSH operation stopped: {path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("step", choices=("preflight", "source"))
    parser.add_argument("--script-sha", required=True)
    args = parser.parse_args()
    if args.step == "preflight":
        logged("118", ["nvidia-smi"], "step1_nvidia_smi.txt")
        file = "preflight_118.py"
        logged("118", ["python3", "-I", "-B", "-"], "preflight_118.txt", script_body(file, args.script_sha), (file, args.script_sha))
    else:
        file = "read_142_source.py"
        logged("142", ["/home/thsxw/cl464/venv310/bin/python", "-I", "-S", "-B", "-"], "source_142_ssh.txt",
               script_body(file, args.script_sha), (file, args.script_sha), "source_142_wire.json")
        receipt = json.loads((RECORDS / "source_142_wire.json").read_text(encoding="utf-8"))
        versions = receipt["packages"]
        print(f"VERSION_RECEIPT Python={receipt['python'].split()[0]} torch={versions['torch']} h5py={versions['h5py']} Python_source_files={len(receipt['files'])}")
