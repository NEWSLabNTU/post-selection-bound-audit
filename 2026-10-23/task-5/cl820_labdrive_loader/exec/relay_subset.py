import argparse
import base64
import hashlib
import json
import shutil
import subprocess
import tempfile
from contextlib import ExitStack

from transport import HERE, RECORDS, script_body, sha, ssh, time_now


FILES = ("0.h5", "file_list.pkl")


def endpoint(host, name, digest, binding):
    raw = base64.b64encode(script_body(name, digest)).decode("ascii")
    program = f"import base64; exec(compile(base64.b64decode({raw!r}), {name!r}, 'exec'))"
    return ssh(host, ["python3", "-I", "-B", "-S", "-c", program, json.dumps(binding, separators=(",", ":"))])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-sha", required=True)
    parser.add_argument("--receive-sha", required=True)
    parser.add_argument("--binding-sha", required=True)
    args = parser.parse_args()
    raw = (RECORDS / "sample1024_bindings.json").read_bytes()
    if sha(raw) != args.binding_sha:
        raise ValueError("Stored CL722 binding digest differs")
    binding = json.loads(raw)
    read_cmd = endpoint("142", "read_subset_142.py", args.source_sha, binding)
    receive_cmd = endpoint("118", "receive_subset_118.py", args.receive_sha, binding)
    with ExitStack() as stack:
        log = stack.enter_context((RECORDS / "transfer_142_to_118.txt").open("x", encoding="utf-8", buffering=1))
        source_errors = stack.enter_context((RECORDS / "transfer_142_stderr.txt").open("xb"))
        remote_out = stack.enter_context((RECORDS / "transfer_118_stdout.jsonl").open("xb"))
        remote_err = stack.enter_context((RECORDS / "transfer_118_stderr.txt").open("xb"))
        spool = [stack.enter_context(tempfile.TemporaryFile(mode="w+b", dir=HERE)) for _ in FILES]
        print(f"START_TAIPEI={time_now()}\nBINDING_SHA256={args.binding_sha}", file=log)
        print(f"SOURCE_SCRIPT_SHA256={args.source_sha}\nRECEIVER_SCRIPT_SHA256={args.receive_sha}", file=log)
        print("READ_CMD=" + json.dumps(read_cmd), file=log)
        print("RECEIVE_CMD=" + json.dumps(receive_cmd), file=log)
        with subprocess.Popen(read_cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=source_errors) as proc:
            try:
                for name, stream in zip(FILES, spool):
                    expected = binding[name]
                    digest = hashlib.sha256()
                    count = 0
                    while count < expected["bytes"]:
                        chunk = proc.stdout.read(min(2**20, expected["bytes"] - count))
                        if not chunk:
                            raise EOFError(f"142 stream stopped at {name} byte {count}")
                        digest.update(chunk)
                        stream.write(chunk)
                        count += len(chunk)
                    stream.seek(0)
                    observed = {"bytes": count, "sha256": digest.hexdigest()}
                    print(json.dumps({"relay_readback": name, "observed": observed, "expected": expected}), file=log)
                    if observed != expected:
                        raise ValueError(f"Windows transfer digest differs: {name}")
                if proc.stdout.read(1):
                    raise ValueError("Unexpected trailing bytes from 142")
                exit_code = proc.wait()
                print(f"SOURCE_EXIT={exit_code}", file=log)
                if exit_code != 0:
                    raise RuntimeError("142 read stopped")
            finally:
                if proc.poll() is None:
                    proc.terminate()
                    print(f"SOURCE_EXIT={proc.wait()}", file=log)
        print("142 read and both transit hashes verified", flush=True)
        with subprocess.Popen(receive_cmd, stdin=subprocess.PIPE, stdout=remote_out, stderr=remote_err) as proc:
            try:
                for stream in spool:
                    shutil.copyfileobj(stream, proc.stdin, length=2**20)
                proc.stdin.close()
            except BrokenPipeError:
                pass  # Preserve the remote receiver's original diagnostics and exit status.
            exit_code = proc.wait()
            print(f"RECEIVER_EXIT={exit_code}\nEND_TAIPEI={time_now()}", file=log)
            if exit_code != 0:
                raise RuntimeError("118 receive stopped")
    receipt = (RECORDS / "transfer_118_stdout.jsonl").read_text(encoding="utf-8").splitlines()
    if json.loads(receipt[-1])["event"] != "transfer_complete":
        raise RuntimeError("118 receiver completion receipt missing")
    print("Both 118 copies passed both readback hashes", flush=True)


if __name__ == "__main__":
    main()
