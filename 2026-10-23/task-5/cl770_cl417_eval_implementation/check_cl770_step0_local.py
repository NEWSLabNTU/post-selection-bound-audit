"""Recheck CL770's bound local files before any evaluation launch."""

import hashlib
import json
from pathlib import Path
import re
import runpy

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DISPATCH = HERE / "DISPATCH_CL770_CL417_EVAL_IMPLEMENTATION.md"
CLAIMS = HERE / "CLAIMS_DISPATCH_CL770_CL417_EVAL_IMPLEMENTATION_2.txt"
DISPATCH_SHA = "e399490e1ffe884b16f50d84cb9357eb0cdd7f8105c796a8391d1665acc82427"
TOOLS_SHA = "914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26"


def verify(label, observed, expected):
    print(f"{label} observed={observed!r} expected={expected!r}", flush=True)
    if observed != expected:
        raise ValueError(label)


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest() if hasattr(hashlib, "file_digest") else hash_chunks(stream)


def hash_chunks(stream):
    sha = hashlib.sha256()
    for block in iter(lambda: stream.read(1 << 20), b""):
        sha.update(block)
    return sha.hexdigest()


def given(path):
    return ROOT / path.removeprefix("T5\\").replace("\\", "/")


def run():
    receipt = CLAIMS.read_text(encoding="utf-8").splitlines()
    verify("dispatch bytes", digest(DISPATCH), DISPATCH_SHA)
    verify("receipt last line", receipt[-1], "RESULT: PASS")
    verify("receipt binds current dispatch", receipt[1], f"draft sha256 after fill: {DISPATCH_SHA}")
    text = DISPATCH.read_text(encoding="utf-8")
    claims = text.split("```claims\n", 1)[1].split("```", 1)[0]
    count = 0
    for line in claims.splitlines():
        if not line.strip():
            continue
        name, kind, path, *parameters = [entry.strip() for entry in line.split("|")]
        target = given(path)
        if kind in ("sha", "exec"):
            verify(name + " " + path, digest(target), parameters[0])
        else:
            at, clause = parameters
            needle = re.fullmatch(r'contains "(.*)"', clause).group(1)
            actual = target.read_text(encoding="utf-8").splitlines()[int(at) - 1]
            verify(f"{name} {path}:{at} contains {needle!r}", needle in actual, True)
        count += 1
    verify("dispatch claims count", count, 38)
    package = ROOT / "cl131_post_seed2_tools/tools/cl131"
    verify("CL131 aggregate via common.tools_sha256", runpy.run_path(str(package / "common.py"))["tools_sha256"](), TOOLS_SHA)
    archive = ROOT / "cl237_checkpoint_backup/staging"
    inventory = archive / "SHA256SUMS.txt"
    verify("CL237 local manifest bytes", inventory.stat().st_size, 685)
    verify("CL237 local manifest SHA", digest(inventory),
           "9321b734a1670f9a879ae1ced8cd4cfaeefa8367e45d4b148f53a0b4050b886f")
    for line in inventory.read_text(encoding="utf-8").splitlines():
        sha, file = line.split(maxsplit=1)
        verify(f"CL237 local {file}", digest(archive / file), sha)
    historical = ROOT / "cl135_seed2_formal_labelfree/results/s7"
    cache = historical / "cache_v2/HEADER.json"
    verify("CL135 local cache header bytes", digest(cache),
           "b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002")
    ledger = historical / "ledger/HEADER.json"
    verify("CL135 local ledger header bytes", digest(ledger),
           "26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e")
    actual = json.loads(ledger.read_bytes())
    verify("CL135 formal ledger split and batch", [actual["split"], actual["batch_size"]], ["dev", 128])
    print("RESULT: PASS LOCAL STEP 0")


if __name__ == "__main__":
    run()
