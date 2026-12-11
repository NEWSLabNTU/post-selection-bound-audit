import hashlib
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / "SYNTHETIC_TEST_EVIDENCE_V2"
OUTPUTS = {
    "stdout": EVIDENCE / "stdout.bin",
    "stderr": EVIDENCE / "stderr.bin",
    "exit_code": EVIDENCE / "exit_code.txt",
    "metadata": EVIDENCE / "capture_metadata.json",
}


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 16), b""):
            digest.update(block)
    return digest.hexdigest()


def write_text_lf(path, text, encoding):
    with path.open("w", encoding=encoding, newline="\n") as handle:
        handle.write(text)


def main():
    EVIDENCE.mkdir(parents=False, exist_ok=False)
    command = [sys.executable, "-B", str(ROOT / "run_synthetic_tests_v1.py")]
    with OUTPUTS["stdout"].open("wb") as stdout_handle, OUTPUTS["stderr"].open("wb") as stderr_handle:
        completed = subprocess.run(
            command,
            cwd=str(ROOT),
            stdin=subprocess.DEVNULL,
            stdout=stdout_handle,
            stderr=stderr_handle,
            shell=False,
            check=False,
        )
    write_text_lf(OUTPUTS["exit_code"], str(completed.returncode) + "\n", "ascii")
    metadata = {
        "schema": "skillformer_rchar_formula_v2_synthetic_capture_v2",
        "argv": command,
        "cwd": str(ROOT),
        "shell": False,
        "exit_code": completed.returncode,
        "stdout_sha256": sha256(OUTPUTS["stdout"]),
        "stderr_sha256": sha256(OUTPUTS["stderr"]),
        "exit_code_sha256": sha256(OUTPUTS["exit_code"]),
    }
    write_text_lf(
        OUTPUTS["metadata"],
        json.dumps(metadata, indent=2, sort_keys=True) + "\n",
        "utf-8",
    )
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main())
